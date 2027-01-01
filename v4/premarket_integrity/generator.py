#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""基于现有 Pro 生成器的盘前完整性适配子类。

不重写整页模板：复用父类头部、导航、章节卡片、持仓与作战计划布局，
仅替换不可信数据入口、新闻/催化/热门榜和需要纠正的固定措辞。
"""
from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from .market_data import (
    EXPECTED_HOLDINGS,
    clean_global_market,
    finite_number,
    missing_market_items,
    select_market_snapshot,
    select_portfolio,
)
from .news_collector import BANNED_NEWS, collect_news

PROJECT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_DIR / "v3"))

from generators.daily_pro import DailyReportProGenerator  # noqa: E402
from v4.empty_account import is_empty_account  # noqa: E402


def esc(value: Any) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def _fmt_pct(value: Any, suffix: str = "%") -> str:
    number = finite_number(value)
    if number is None:
        return "暂缺"
    return f"{number:+.2f}{suffix}"


class IntegrityPremarketGenerator(DailyReportProGenerator):
    def __init__(
        self,
        *,
        target_dt: datetime,
        market: dict[str, Any],
        market_meta: dict[str, Any],
        portfolio: list[dict[str, Any]],
        portfolio_date: str | None,
        global_data: dict[str, Any],
        global_warnings: list[str],
        data_dir: str,
    ):
        self.target_dt = target_dt
        # 自2026-12-28起，题材结论必须来自独立复核；没有合格新复核时宁可留空，
        # 也不能回退到 topics.json 的旧 S/A/B 名单。
        self.independent_topics = target_dt >= datetime(2026, 12, 28)
        self.topic_review_note = ""
        self.topic_review_post_cutoff = False
        self.account_empty = is_empty_account(target_dt.strftime("%Y-%m-%d"))
        if self.account_empty:
            # 显式空仓优先于任何历史组合扫描结果，防止旧持仓从其他入口回流。
            portfolio = []
            portfolio_date = portfolio_date or "2026-12-28"
        self.topic_review = self._load_topic_review()
        self.integrity_market = market
        self.integrity_market_meta = market_meta
        self.integrity_portfolio_date = portfolio_date
        self.integrity_global_warnings = global_warnings
        self.integrity_gaps: list[str] = []
        self.news_grouped: dict[str, list[dict[str, Any]]] = {}
        self.news_selected: list[dict[str, Any]] = []
        self.news_meta: dict[str, Any] = {}
        weekday = "星期" + "一二三四五六日"[target_dt.weekday()]
        super().__init__(
            date_str=target_dt.strftime("%Y-%m-%d"),
            weekday=weekday,
            subtitle=(
                f"{target_dt:%Y-%m-%d} {weekday} · 09:15盘前信息＋09:30开盘验证修订版"
                if self.topic_review_post_cutoff else
                f"{target_dt:%Y-%m-%d} {weekday} · 盘前数据核验修正版"
            ),
            data_dir=data_dir,
        )
        # 父类 _load_data 完成后，立即用核验快照替换不可信数据。
        # 父类 add_market_overview 直接读 self.market_data["turnover"] 等扁平键，
        # 而 select_market_snapshot 返回 {"market_data": {...}} 嵌套结构；
        # 合并两层使两种访问方式都可用，同时保留 verified_sector_narrative 等顶层字段。
        _flat_md = market.get("market_data", {}) if isinstance(market.get("market_data"), dict) else {}
        self.market_data = {**market, **_flat_md}
        self.hot_sectors = market.get("sectors_hot", [])
        self.cold_sectors = market.get("sectors_cold", [])
        self.portfolio = {"stocks": portfolio, "portfolio": {"data_date": portfolio_date}}
        if self.account_empty:
            # ProBase 会为未传持仓的页面回填4只旧持仓并注入金色高亮JS，必须显式清空。
            self.holding_stocks = []
            self.quick_anchors = []
        self.global_market = global_data
        self.global_data = global_data
        self.indices = self._build_indices(market.get("indices", []))

    def load_data(self):
        # ProBase.render() 在首次渲染时仍会调用 load_data()，并回填旧4只持仓；
        # 因此必须在每次父类加载之后再次清除，不能只在 __init__ 中处理。
        super().load_data()
        if self.account_empty:
            self.holding_stocks = []
            self.quick_anchors = []

    def _load_topic_review(self) -> dict[str, Any] | None:
        path = (
            PROJECT_DIR / "data" / "topic_reviews"
            / f"{self.target_dt:%Y-%m-%d}_premarket.json"
        )
        if not path.exists():
            self.topic_review_note = "尚无通过时点校验的统一题材复核文件"
            return None
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            self.topic_review_note = "题材复核文件无法读取，已弃用"
            return None
        if not isinstance(payload, dict):
            self.topic_review_note = "题材复核结构无效，已弃用"
            return None

        raw_as_of = payload.get("as_of") or payload.get("generated_at")
        parsed_as_of = None
        try:
            parsed_as_of = datetime.fromisoformat(str(raw_as_of).replace("Z", "+00:00"))
            if parsed_as_of.tzinfo is not None:
                parsed_as_of = parsed_as_of.astimezone().replace(tzinfo=None)
        except (TypeError, ValueError):
            parsed_as_of = None
        if parsed_as_of is None:
            self.topic_review_note = "题材复核缺少可解析的 as_of，无法排除未来信息，已整篇弃用"
            return None

        regular_cutoff = self.target_dt.replace(hour=9, minute=15, second=0, microsecond=0)
        self.topic_review_post_cutoff = parsed_as_of > regular_cutoff
        # 当天事后修订可使用截至当前时刻的复核；08:00自动运行时，09:25/09:30
        # 文件尚未到可用时点，会被拒绝。历史重建固定只接受09:15前信息。
        if self.target_dt.date() == datetime.now().date():
            cutoff = datetime.now()
            cutoff_label = f"实际生成时刻 {cutoff:%Y-%m-%d %H:%M:%S}"
        else:
            cutoff = regular_cutoff
            cutoff_label = f"历史盘前截止 {cutoff:%Y-%m-%d %H:%M:%S}"
        if parsed_as_of > cutoff:
            self.topic_review_note = (
                f"复核时点 {parsed_as_of:%Y-%m-%d %H:%M:%S} 晚于{cutoff_label}，"
                "为避免盘前报告使用未来信息，已整篇弃用"
            )
            return None
        expected_date = self.target_dt.strftime("%Y-%m-%d")
        if payload.get("target_date") and str(payload.get("target_date")) != expected_date:
            self.topic_review_note = "题材复核目标日期与报告不一致，已弃用"
            return None
        return payload

    @staticmethod
    def _build_indices(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
        by_name = {row["name"]: row for row in rows}
        result = []
        for name in ["上证指数", "深证成指", "创业板指", "科创50"]:
            row = by_name.get(name)
            if row:
                result.append({
                    "name": name,
                    "price": row["price"],
                    "change_pct": row.get("change_pct"),
                    "change_pct_str": _fmt_pct(row.get("change_pct")),
                    "up": (finite_number(row.get("change_pct")) or 0) >= 0,
                })
            else:
                result.append({
                    "name": name,
                    "price": "暂缺",
                    "change_pct": None,
                    "change_pct_str": "数据暂缺",
                })
        return result

    def build_standard_report(self):
        self.add_global_market()
        self.add_market_overview()
        self.add_important_news()
        self.add_sector_analysis()
        self.add_today_catalysts()
        self.add_topic_dynamics()
        self.add_topic_deep_dive()
        self.add_skill_enhanced_section()
        # 无真实韭研接口，禁用模拟热门话题。
        self.add_holdings_tracking()
        self.add_battle_plan()
        self.add_risk_warning()
        self.add_integrity_notes()
        self._postprocess_sections()
        return self

    def render(self) -> str:
        html_text = super().render()
        # 父类页面与报告组件各输出一个 progressBar，保留顶部实际生效的一个。
        html_text, _ = re.subn(
            r'<div id="progressBar"></div>(?=\s*<div class="action-buttons">)',
            '', html_text, count=1,
        )
        return html_text

    def _replace_section(self, title: str, transform) -> None:
        for section in self._sections:
            if section["title"] == title:
                section["content"] = transform(section["content"])
                return

    @staticmethod
    def _info_box(text: str, *, tone: str = "blue") -> str:
        colors = {
            "blue": "bg-blue-500/10 border-blue-500/25 text-blue-200/80",
            "yellow": "bg-yellow-500/10 border-yellow-500/25 text-yellow-100/75",
        }
        return (
            f'<div class="{colors.get(tone, colors["blue"])} border rounded-xl p-4 '
            f'text-sm leading-relaxed">{esc(text)}</div>'
        )

    def add_global_market(self):
        """只使用 clean_global_market 清洗后的目标日数据，避免父类重读原始缓存。"""
        data = self.global_market if isinstance(self.global_market, dict) else {}
        indices = [x for x in data.get("indices", []) if x.get("region") != "大宗商品"]
        commodities = data.get("commodities", []) if isinstance(data.get("commodities"), list) else []
        tech = data.get("tech_stocks", []) if isinstance(data.get("tech_stocks"), list) else []

        def pct_text(item):
            value = finite_number(item.get("change_pct"))
            return "暂缺" if value is None else f"{value:+.2f}%"

        def color(item):
            value = finite_number(item.get("change_pct"))
            if value is None:
                return "text-white/55"
            return "text-red-400" if value >= 0 else "text-green-400"

        parts = []
        if self.topic_review_post_cutoff:
            parts.append(self._info_box(
                "双时点修订：新闻与常规盘前信息截至09:15；题材复核额外包含09:25集合竞价和09:30开盘事实，"
                "仅用于事后开盘验证，不属于08:00自动盘前任务当时已知内容。两个时点分开理解，竞价与开盘初表现不得外推全天。",
                tone="yellow",
            ))
        if indices:
            cards = []
            for item in indices:
                price = finite_number(item.get("price"), positive=True)
                price_text = f"{price:,.2f}" if price is not None else "暂缺"
                session_date = str(item.get("session_date") or "")
                session_label = f' · {esc(session_date[5:])}收盘' if len(session_date) >= 10 else ""
                cards.append(f'''<div class="bg-white/5 border border-white/10 rounded-lg p-3 text-center">
                  <div class="text-xs text-white/60 mb-1">{esc(item.get("name", "未知"))}{session_label}</div>
                  <div class="text-base font-bold {color(item)}">{pct_text(item)}</div>
                  <div class="text-xs text-white/40 mt-1">{price_text}</div></div>''')
            parts.append('<div class="grid grid-cols-2 md:grid-cols-4 gap-3">' + "".join(cards) + "</div>")
        else:
            parts.append(self._info_box("隔夜全球指数暂缺：未取得目标日可核验有效收盘数据，不以0或旧值补齐。", tone="yellow"))

        if commodities:
            rows = []
            for item in commodities:
                session_date = str(item.get("session_date") or "")
                session_label = f' · {session_date[5:]}收盘' if len(session_date) >= 10 else ""
                price = finite_number(item.get("price"), positive=True)
                unit = str(item.get("unit") or "")
                price_text = f"{price:,.3f}" if price is not None else "暂缺"
                rows.append(f'''<div class="flex items-center justify-between py-2 border-b border-white/5 last:border-0">
                  <span class="text-sm text-white/70">{esc(item.get("name", "商品"))}<span class="text-[10px] text-white/35">{esc(session_label)}</span></span>
                  <span class="text-xs text-white/45 mr-2">{price_text} {esc(unit)}</span>
                  <span class="text-sm font-semibold {color(item)}">{pct_text(item)}</span></div>''')
            parts.append('<div class="mt-4"><div class="text-white font-semibold mb-2">🛢️ 大宗商品</div>' + "".join(rows) + "</div>")

        if tech:
            cards = []
            for item in tech[:10]:
                price = finite_number(item.get("price"), positive=True)
                price_text = f"{price:,.2f}" if price is not None else "暂缺"
                session_date = str(item.get("session_date") or "")
                session_label = session_date[5:] if len(session_date) >= 10 else ""
                cards.append(f'''<div class="bg-white/5 rounded-lg p-3 border border-white/5">
                  <div class="flex items-center justify-between mb-1"><span class="text-sm font-medium text-white/90">{esc(item.get("name", ""))}</span>
                  <span class="text-xs {color(item)}">{pct_text(item)}</span></div>
                  <div class="text-xs text-white/40">{price_text}{f" · {esc(session_label)}收盘" if session_label else ""}</div></div>''')
            parts.append('<div class="mt-4"><div class="text-white font-semibold mb-2">💹 美股核心科技股</div><div class="grid grid-cols-2 md:grid-cols-5 gap-2">' + "".join(cards) + "</div></div>")

        if data.get("session_note"):
            parts.append(self._info_box(str(data["session_note"]), tone="yellow"))
        sources = data.get("sources") if isinstance(data.get("sources"), list) else []
        source_links = []
        for source in sources:
            if not isinstance(source, dict):
                continue
            url = str(source.get("url", ""))
            if not url.startswith(("https://", "http://")):
                continue
            source_links.append(
                f'<a class="text-blue-300/70 hover:text-blue-200 mr-3" href="{esc(url)}" '
                f'target="_blank" rel="noopener noreferrer">{esc(source.get("name", "来源"))} ↗</a>'
            )
        if source_links:
            parts.append('<div class="mt-3 text-[11px] leading-relaxed">' + "".join(source_links) + "</div>")
        actual_date = str(data.get("date") or data.get("update_time") or "")[:10]
        if actual_date:
            parts.append(f'<div class="mt-3 text-[11px] text-white/35">缓存采集时间：{esc(actual_date)}，不是统一交易日；仅展示已核验收盘价与涨跌幅，不延伸未经逐条核验的事件解释。</div>')
        self.add_section("隔夜全球市场", "".join(parts), "🌍")

    def add_market_overview(self):
        super().add_market_overview()
        md = self.market_data.get("market_data", {})
        if not isinstance(md, dict):
            md = {}
        snapshot = self.integrity_market_meta.get("snapshot_date") or "日期未知"
        source = md.get("source") or self.integrity_market_meta.get("source") or "未获得来源"
        has_turnover = bool(md.get("turnover") or self.market_data.get("turnover"))
        breadth_items = []
        for key, label, color in (
            ("up_count", "上涨", "text-red-300"),
            ("down_count", "下跌", "text-green-300"),
            ("flat_count", "平盘", "text-white/60"),
        ):
            value = md.get(key)
            if finite_number(value) is not None:
                breadth_items.append(
                    f'<span class="{color}">{esc(value)}只{label}</span>'
                )
        breadth_html = ""
        if breadth_items:
            breadth_html = (
                '<div class="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 '
                'text-xs text-white/60">'
                f'<span class="text-white/40">市场宽度（{esc(snapshot)}）</span>'
                + "".join(breadth_items)
                + "</div>"
            )
        breadth_label = "成交额、涨跌家数来源" if has_turnover else "涨跌家数、涨跌停来源（成交额暂缺）"
        note = (
            f'盘前口径：A股指数与个股为 {esc(snapshot)} 收盘/最近有效快照，不是目标日盘中实时行情。'
            f'{breadth_label}：{esc(source)}。'
        )
        if finite_number(md.get("limit_up_count")) is None or finite_number(md.get("limit_down_count")) is None:
            note += " 涨跌停家数因ST、北交所、盘中触及与收盘封单等口径差异暂缺，不显示为0。"
        if finite_number(md.get("gain_over_9_count")) is not None:
            note += (
                f' 另：{esc(md.get("gain_over_9_count"))}只涨幅9%以上、'
                f'{esc(md.get("drop_over_9_count"))}只跌幅9%以上（{esc(md.get("price_move_scope", "原始统计口径"))}），'
                "不是涨停/跌停家数。"
            )
        if md.get("index_note"):
            note += f' 指数口径差异：{esc(md["index_note"])}'
        if md.get("turnover_scope_note"):
            note += f' 成交额口径：{esc(md["turnover_scope_note"])}'
        sentiment = self.market_data.get("sentiment")
        if not sentiment:
            note += " 未获得可核验情绪模型数据，情绪温度标为暂缺。"
        elif isinstance(sentiment, dict) and sentiment.get("note"):
            note += f' 情绪口径：{esc(sentiment["note"])}'

        def transform(content: str) -> str:
            content = re.sub(
                r'(<div class="text-lg font-bold text-white">)\s*—\s*'
                r'(</div>\s*<div class="text-xs text-white/50 mt-1">成交额)',
                r"\1暂缺\2", content, count=1,
            )
            if finite_number(md.get("limit_up_count")) is None or finite_number(md.get("limit_down_count")) is None:
                content, limit_n = re.subn(
                    r'(<div class="text-lg font-bold text-yellow-400">)[^<]*'
                    r'(</div>\s*<div class="text-xs text-white/50 mt-1">涨停/跌停)',
                    r'\1—\2（口径不一）', content, count=1,
                )
                print(f"    [integrity] 涨跌停缺失值改暂缺：{limit_n} 项")
            if not sentiment:
                pattern = re.compile(
                    r'(<div class="text-3xl font-black [^"]*leading-none">\s*)'
                    r'[-+]?\d+(?:\.\d+)?(\s*</div>\s*'
                    r'<div class="text-sm font-semibold [^"]*mt-2">\s*)[^<]+(\s*</div>)',
                    re.S,
                )
                content, _ = pattern.subn(r"\1暂缺\2数据不足\3", content, count=1)
                content = content.replace("width: 50%", "width: 0%", 1)
            return content + breadth_html + f'<div class="mt-4 text-xs text-white/45 leading-relaxed">{note}</div>'

        self._replace_section("市场总览", transform)

    def add_important_news(self):
        categories = [
            ("政策", "📋"), ("宏观", "📊"), ("市场", "📈"), ("行业", "🏭"),
            ("公司", "🏢"), ("科技", "💻"), ("金融", "💹"), ("周期", "⛏️"),
        ]
        nonempty = [name for name, _ in categories if self.news_grouped.get(name)]
        first = nonempty[0] if nonempty else "政策"
        tabs = []
        panels = []
        for index, (name, icon) in enumerate(categories):
            active = name == first
            tabs.append(
                f'<button type="button" class="integrity-news-tab{" active" if active else ""}" '
                f'onclick="switchIntegrityNewsTab({index})">{icon} {esc(name)}</button>'
            )
            items = self.news_grouped.get(name, [])
            if items:
                rows = []
                for news in items:
                    summary = news.get("summary", "")
                    link_label = "原文/直播条目" if news.get("has_original_link") else "直播首页（无独立原文）"
                    link_title = "打开原文或对应直播条目" if news.get("has_original_link") else "该快讯未提供独立原文深链，链接指向新浪7x24直播首页"
                    if len(summary) > 240:
                        tail = "完整内容见链接" if news.get("has_original_link") else "完整内容见直播首页"
                        summary = summary[:237] + f"…（{tail}）"
                    summary_html = (
                        f'<div class="text-xs text-white/55 leading-relaxed mt-1">{esc(summary)}</div>'
                        if summary and summary != news.get("title") else ""
                    )
                    editorial_note = str(news.get("editorial_note") or "")
                    context_url = str(news.get("context_url") or "")
                    context_source = str(news.get("context_source") or "补充来源")
                    context_link = (
                        f' <a href="{esc(context_url)}" target="_blank" rel="noopener noreferrer" '
                        f'class="text-blue-300/75 hover:text-blue-200">{esc(context_source)} ↗</a>'
                        if context_url.startswith(("https://", "http://")) else ""
                    )
                    editorial_html = (
                        f'<div class="mt-1.5 rounded-lg bg-blue-500/[0.06] border border-blue-400/10 '
                        f'px-2.5 py-1.5 text-[11px] text-blue-100/65">口径/反证：{esc(editorial_note)}{context_link}</div>'
                        if editorial_note else ""
                    )
                    rows.append(f'''
                    <div class="py-3 border-b border-white/10 last:border-0">
                      <div class="text-sm text-white/90 leading-relaxed">
                        <a href="{esc(news['url'])}" target="_blank" rel="noopener noreferrer" class="hover:text-blue-300">
                          {esc(news['title'])}
                        </a>
                      </div>
                      {summary_html}
                      {editorial_html}
                      <div class="text-[11px] text-white/40 mt-1.5">
                        来源：{esc(news['source'])} · 发布时间：{esc(news['published_at'])} ·
                        <a href="{esc(news['url'])}" target="_blank" rel="noopener noreferrer" title="{esc(link_title)}" class="text-blue-300/70 hover:text-blue-300">{link_label}</a>
                      </div>
                    </div>''')
                body = "".join(rows)
            else:
                body = '<div class="py-6 text-center text-sm text-white/40">本分类在采集时间窗内暂无符合筛选条件的真实新闻，未使用示例补位。</div>'
            panels.append(
                f'<div class="integrity-news-panel" id="integrity-news-panel-{index}" '
                f'style="display:{"block" if active else "none"}">{body}</div>'
            )

        content = f'''
        <style>
        .integrity-news-tabs {{ display:flex; gap:6px; padding:4px; background:rgba(255,255,255,.05);
          border-radius:12px; overflow-x:auto; margin-bottom:14px; }}
        .integrity-news-tab {{ background:transparent; color:rgba(255,255,255,.52); border:0;
          padding:8px 15px; border-radius:10px; font-size:13px; font-weight:600; white-space:nowrap; cursor:pointer; }}
        .integrity-news-tab.active {{ background:linear-gradient(135deg,rgba(59,130,246,.3),rgba(147,51,234,.3));
          color:#93c5fd; }}
        </style>
        <div class="text-xs text-white/45 mb-3">
          采集窗口：{esc(self.news_meta.get('window_start'))} 至 {esc(self.news_meta.get('window_end'))}；
          共保留 {len(self.news_selected)} 条。每条均显示来源与原始发布时间；无独立原文深链的条目只链接直播首页并明确标注，不伪装成原文。
        </div>
        <div class="integrity-news-tabs">{''.join(tabs)}</div>
        {''.join(panels)}
        <script>
        function switchIntegrityNewsTab(index) {{
          document.querySelectorAll('.integrity-news-tab').forEach(function(btn, i) {{
            btn.classList.toggle('active', i === index);
          }});
          document.querySelectorAll('.integrity-news-panel').forEach(function(panel, i) {{
            panel.style.display = i === index ? 'block' : 'none';
          }});
        }}
        </script>
        '''
        self.add_section("重要新闻汇总", content, "📰")

    def add_sector_analysis(self):
        narrative = self.market_data.get("verified_sector_narrative")
        if isinstance(narrative, dict) and narrative.get("facts"):
            facts = "".join(f"<li>{esc(x)}</li>" for x in narrative["facts"])
            url = str(narrative.get("url", ""))
            source_html = (
                f'<a class="text-blue-300/70 hover:text-blue-200" href="{esc(url)}" '
                'target="_blank" rel="noopener noreferrer">证券时报·数据宝原文 ↗</a>'
                if url.startswith(("https://", "http://")) else esc(narrative.get("source", ""))
            )
            content = f'''
            <div class="rounded-xl border border-white/10 bg-white/[0.045] p-5">
              <div class="text-xs text-white/40 mb-3">{esc(self.market_data.get("data_date") or self.integrity_market_meta.get("snapshot_date") or "最近交易日")} 收盘行业与资金复核</div>
              <ul class="list-disc pl-5 space-y-2 text-sm text-white/65 leading-relaxed">{facts}</ul>
              <div class="mt-4 rounded-lg bg-yellow-500/[0.05] border border-yellow-500/15 p-3 text-xs text-yellow-100/60">
                {esc(narrative.get("note", ""))}
              </div>
              <div class="mt-3 text-[11px] text-white/40">来源：{source_html}</div>
            </div>'''
            self.add_section("板块深度分析", content, "🏢")
            return None
        return super().add_sector_analysis()

    def add_today_catalysts(self):
        path = PROJECT_DIR / "data" / "premarket_news" / f"catalysts_{self.target_dt:%Y-%m-%d}.json"
        raw = []
        if path.exists():
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
                raw = payload.get("events", payload if isinstance(payload, list) else [])
            except Exception:
                raw = []
        valid = []
        for event in raw:
            if not isinstance(event, dict):
                continue
            required = ["date", "event", "related", "source", "url", "published_at"]
            if any(not str(event.get(key, "")).strip() for key in required):
                continue
            if event["event"] in BANNED_NEWS:
                continue
            valid.append(event)
        if not valid:
            calendar_news = next(
                (item for item in self.news_selected if "重要财经信息提醒" in str(item.get("title", ""))),
                None,
            )
            intro = self._info_box(
                "官方财经日历尚未逐条核验：尚未建立可逐条回溯官方日历的完整未来48小时事件表。"
                "以下媒体汇总只作日程线索，具体公布时间、指标口径与是否变更以央行、统计局、交易所及公司公告为准；"
                "这不等于今日没有重大事件或催化剂。",
                tone="yellow",
            )
            if calendar_news:
                event_rows = self._generate_key_events()
                event = event_rows[0] if event_rows else {}
                url = str(calendar_news.get("url") or "")
                link = (
                    f'<a class="text-blue-300/75 hover:text-blue-200" href="{esc(url)}" '
                    f'target="_blank" rel="noopener noreferrer">查看媒体日程快讯 ↗</a>'
                    if url.startswith(("https://", "http://")) else ""
                )
                content = intro + f'''
                <div class="mt-3 rounded-xl border border-blue-400/10 bg-blue-500/[0.05] p-4">
                  <div class="text-xs text-white/45">{esc(event.get("time", "具体时刻待官方日历核对"))}</div>
                  <div class="mt-1 text-sm text-white/90 font-semibold">媒体日程线索（非已核验官方时间表）</div>
                  <div class="mt-1 text-sm text-white/65 leading-relaxed">{esc(event.get("event", ""))}</div>
                  <div class="mt-1 text-xs text-white/45 leading-relaxed">{esc(event.get("impact", ""))}</div>
                  <div class="mt-2 text-[11px]">{link}</div>
                </div>'''
            else:
                content = intro + (
                    '<div class="mt-3 text-sm text-white/55">暂无可逐条回溯的日程条目；'
                    '已移除无来源的固定利率决议等示例，不做日期猜测。</div>'
                )
        else:
            rows = []
            for event in valid[:12]:
                rows.append(f'''
                <div class="py-3 border-b border-white/10 last:border-0">
                  <div class="text-xs text-white/45">{esc(event['date'])} · {esc(event.get('impact', '待定'))}影响</div>
                  <div class="text-sm text-white/90 font-semibold mt-1">{esc(event['event'])}</div>
                  <div class="text-xs text-white/50 mt-1">相关题材：{esc(event['related'])}</div>
                  <div class="text-[11px] text-white/40 mt-1">来源：{esc(event['source'])} · {esc(event['published_at'])} ·
                    <a class="text-blue-300/70" href="{esc(event['url'])}" target="_blank" rel="noopener noreferrer">原文链接</a></div>
                </div>''')
            content = '<div class="space-y-1">' + "".join(rows) + "</div>"
        self.add_section("今日重大催化剂", content, "⚡")

    def add_skill_enhanced_section(self):
        if self.topic_review:
            # 复核卡片已说明评分缺口，不再生成“Skill未生成”的重复占位。
            return None
        """覆盖父类：无真实维度评分数据时，不生成三维热度/SWOT/情景推演的虚构数值。

        所有题材的 dimension_scores 均为空字典，父类默认填充50分并据此生成
        SWOT和情景推演（+27.0%/+15.0%/-22.5%、25%/50%/25%概率），
        这些没有可核验输入，不得展示。
        """
        s_topics = self.topics.get("s_level_topics", [])
        a_topics = self.topics.get("a_level_topics", [])
        top_topics = (s_topics + a_topics)[:2]

        has_real_dims = any(
            bool(topic.get("dimension_scores"))
            for topic in top_topics
        )

        if not has_real_dims:
            content = (
                '<div class="rounded-lg border border-yellow-500/20 bg-yellow-500/5 p-4 '
                'text-sm text-yellow-100/70 leading-relaxed">'
                '🧠 <span class="font-bold text-white/90">Skill深度分析未生成</span>：'
                '题材库中所有题材的维度评分（dimension_scores）均为空，'
                '三维热度、SWOT分析与情景推演均缺少可核验输入数据，'
                '不以默认50分或固定概率（25%/50%/25%）填充。'
                '待维度评分数据接入后自动启用。'
                '</div>'
            )
            self.add_section("🧠 Skill深度分析", content, "🧠")
            return

        # 若有真实维度数据，回退到父类渲染。
        super().add_skill_enhanced_section()

    def add_jiuyan_hot_topics(self):
        return None

    def add_topic_dynamics(self):
        if self.topic_review:
            self._add_current_topic_review()
            return None
        if self.independent_topics:
            note = self.topic_review_note or "截至本次报告时点尚无合格的独立题材复核"
            content = self._info_box(
                note + "。本版不沿用旧 topics.json 中的 HBM、CPO、先进封装等历史 S/A/B 评分，"
                "也不以旧持仓或关注偏好补位；待统一时点的行情、资金与催化证据齐备后再更新。",
                tone="yellow",
            )
            self.add_section("核心题材动态", content, "📊")
            return None
        super().add_topic_dynamics()

        def transform(content: str) -> str:
            # recent_catalyst 只有结论，没有逐条原文 URL/发布时间；严格隐藏而非伪装成可追溯新闻。
            content, removed = re.subn(
                r'<div class="text-xs text-white/50"><span class="text-yellow-400">📅 近期催化：</span>.*?</div>',
                '', content, flags=re.S,
            )
            note = (
                '<div class="mb-3 text-xs text-white/45">说明：以下为既有题材库的研究框架与规则评分，'
                '不是实时新闻或当日新增催化；缺少逐条来源链接与发布时间的“近期催化”句已隐藏'
                f'（本版移除 {removed} 条）。</div>'
            )
            return note + content

        self._replace_section("核心题材动态", transform)

    def add_topic_deep_dive(self):
        if self.topic_review or self.independent_topics:
            # 旧产业链详情仍带历史等级与持仓叙事，在新定量评级完成前不渲染为当前结论。
            return None
        return super().add_topic_deep_dive()

    def _add_current_topic_review(self) -> None:
        review = self.topic_review or {}
        cards = []
        for topic in review.get("topics", []):
            if not isinstance(topic, dict):
                continue
            facts = "".join(f"<li>{esc(x)}</li>" for x in topic.get("facts", [])[:4])
            catalysts = "".join(
                f'<span class="inline-block rounded-full bg-blue-500/10 border border-blue-400/20 '
                f'px-2.5 py-1 text-[11px] text-blue-100/75 mr-1.5 mb-1.5">{esc(x)}</span>'
                for x in topic.get("catalysts", [])[:5]
            )
            falsifiers = "".join(f"<li>{esc(x)}</li>" for x in topic.get("falsifiers", [])[:4])
            checks = "".join(f"<li>{esc(x)}</li>" for x in topic.get("next_checks", [])[:4])
            links = []
            for url in topic.get("evidence_urls", [])[:4]:
                url = str(url)
                if url.startswith(("https://", "http://")):
                    links.append(
                        f'<a class="text-blue-300/75 hover:text-blue-200 mr-3 text-[11px]" '
                        f'href="{esc(url)}" target="_blank" rel="noopener noreferrer">证据链接 ↗</a>'
                    )
            cards.append(f'''
            <article class="rounded-xl border border-white/10 bg-white/[0.045] p-4 mb-3">
              <div class="flex flex-wrap items-start justify-between gap-2 mb-2">
                <h3 class="text-white font-bold text-base m-0">{esc(topic.get("name", ""))}</h3>
                <span class="text-[11px] font-semibold text-yellow-200/85 bg-yellow-500/10 border border-yellow-500/20 rounded-full px-2.5 py-1">
                  {esc(topic.get("provisional_priority", "观察"))}
                </span>
              </div>
              <ul class="list-disc pl-5 space-y-1 text-xs text-white/65 leading-relaxed mb-3">{facts}</ul>
              <div>{catalysts}</div>
              <div class="grid md:grid-cols-2 gap-3 mt-2">
                <div class="rounded-lg bg-green-500/[0.04] border border-green-500/10 p-3">
                  <div class="text-xs font-semibold text-green-200/75 mb-1.5">证伪/风险信号</div>
                  <ul class="list-disc pl-4 space-y-1 text-[11px] text-white/55 leading-relaxed">{falsifiers}</ul>
                </div>
                <div class="rounded-lg bg-blue-500/[0.04] border border-blue-500/10 p-3">
                  <div class="text-xs font-semibold text-blue-200/75 mb-1.5">下一验证点</div>
                  <ul class="list-disc pl-4 space-y-1 text-[11px] text-white/55 leading-relaxed">{checks}</ul>
                </div>
              </div>
              <div class="mt-2">{''.join(links)}</div>
            </article>''')

        open_facts = review.get("market_open", {}).get("facts", [])
        heat_facts = review.get("heat_snapshot", {}).get("facts", [])
        context_items = [f"开盘：{x}" for x in open_facts] + [f"热度：{x}" for x in heat_facts]
        context = "".join(f"<li>{esc(x)}</li>" for x in context_items)
        context_html = (
            "<ul class='list-disc pl-5 mt-3 space-y-1 text-[11px] text-white/55 leading-relaxed'>"
            + context + "</ul>" if context else ""
        )
        supplement_html = (
            '<div class="mt-2 rounded-lg bg-yellow-500/10 border border-yellow-500/20 p-2.5 '
            'text-[11px] text-yellow-100/70">本复核含09:15后竞价/开盘补充，属于事后修订信息，'
            '不是08:00自动盘前任务当时已知内容；竞价与开盘表现不得外推全天。</div>'
            if self.topic_review_post_cutoff else ""
        )
        content = f'''
        <div class="rounded-xl border border-blue-400/20 bg-blue-500/[0.07] p-4 mb-4">
          <div class="text-sm font-bold text-white mb-1.5">当前为催化与关注度复核，不是收盘定量评级</div>
          <div class="text-xs text-white/55 leading-relaxed">
            时点：{esc(review.get("as_of", "暂缺"))} · {esc(review.get("market_phase", ""))}<br>
            {esc(review.get("score_note", ""))}
          </div>
          {context_html}
          {supplement_html}
          <div class="mt-2 text-[11px] text-yellow-100/55">热度排名只代表关注热度，不是涨幅、资金净流入或景气证据；开盘与竞价表现不能外推全天。</div>
        </div>
        {''.join(cards)}
        <div class="text-[11px] text-white/35">旧 topics.json 中 HBM、CPO、先进封装等 S/A/B 分数已标记为历史待复核，本版不按旧持仓、关注偏好或历史名单加权。</div>
        '''
        self.add_section("核心题材动态", content, "📊")

    def _generate_scenarios(self, us_analysis):
        # 不提供可核验概率模型和真实仓位输入，一律不给固定概率或命令式仓位/买卖建议。
        # 保留由真实指数计算的条件化观察位，明确标注"不是预测、不是收益承诺、不是账户操作指令"。
        sh_price = None
        for row in self.market_data.get("indices", []):
            if "上证" in str(row.get("name", "")) and finite_number(row.get("price"), positive=True):
                sh_price = row["price"]
                break

        if sh_price:
            r1 = int(sh_price * 1.01)
            s1 = int(sh_price * 0.985)
            lo = int(sh_price * 0.995)
            hi = int(sh_price * 1.01)
            return [
                {"name": "乐观观察:放量上攻", "prob": "—", "color": "red",
                 "desc": f"若高开后放量站稳，科创50领涨1%+，突破{r1}点附近压力位（观察位，非预测）",
                 "trigger": "以沪深两市同一时点成交额、上涨/下跌家数和强势题材扩散度确认，不预设旧科技主线，也不沿用未经验证的固定金额阈值",
                 "action": "⚠️ 以下非操作指令：若出现此情形，可观察强势方向承接力度"},
                {"name": "中性观察:高开震荡", "prob": "—", "color": "yellow",
                 "desc": f"若高开后冲高回落，在{lo}-{hi}区间震荡（观察位，非预测）",
                 "trigger": "指数与板块分化、轮动较快，成交额和市场宽度未形成同向改善；阈值以近期同口径数据校准",
                 "action": "⚠️ 以下非操作指令：若出现此情形，可观察板块轮动节奏"},
                {"name": "悲观观察:冲高回落", "prob": "—", "color": "green",
                 "desc": f"若高开后快速回落翻绿，考验{s1}附近支撑（观察位，非预测）",
                 "trigger": "量能收缩、市场宽度继续走弱，或开盘强势方向出现批量回落与炸板；不使用固定4500亿元阈值",
                 "action": "⚠️ 以下非操作指令：若出现此情形，注意观察回落幅度与量能变化"},
            ]
        return [
            {"name": "乐观观察:放量上攻", "prob": "—", "color": "red",
             "desc": "上证有效点位暂缺，不设置虚构压力位；需开盘后以真实量价确认承接。",
             "trigger": "缺少可信历史成交额与指数快照，不设固定金额阈值。",
             "action": "⚠️ 非预测、非收益承诺、非账户操作指令：待真实数据恢复后观察。"},
            {"name": "中性观察:震荡分化", "prob": "—", "color": "yellow",
             "desc": "指数点位暂缺，不设置虚构区间；板块轮动与量能以盘中真实数据为准。",
             "trigger": "暂缺。",
             "action": "⚠️ 非预测、非收益承诺、非账户操作指令：等待方向确认。"},
            {"name": "悲观观察:冲高回落", "prob": "—", "color": "green",
             "desc": "指数点位与支撑暂缺，不设置虚构跌破位。",
             "trigger": "以盘中真实回落幅度和量能判断，不沿用固定阈值。",
             "action": "⚠️ 非预测、非收益承诺、非账户操作指令：关注回落幅度与量能。"},
        ]

    def _generate_key_events(self):
        calendar_news = next(
            (item for item in self.news_selected if "重要财经信息提醒" in str(item.get("title", ""))),
            None,
        )
        if calendar_news:
            return [{
                "time": "2026-12-28（具体时刻待官方日历核对）",
                "event": "媒体日程线索：日本央行意见摘要、日本工业产出与零售销售，以及美国商品贸易帐、批发库存、达拉斯联储商业活动指数等",
                "direction": "观察",
                "impact": "尚未逐条回到日本央行、日本经产省及美国官方日历核验；只作日程线索，不把媒体汇总当作已确认时间表。",
            }]
        return [{
            "time": "暂缺",
            "event": "尚未建立可逐条回溯官方日历的完整未来48小时事件表",
            "direction": "观察",
            "impact": "这不等于今日没有财经事件；不使用固定事件示例，具体日期、时间与影响以官方发布为准。",
        }]

    def _generate_risks(self):
        risks = [{
            "level": "中",
            "color": "yellow",
            "title": "市场波动与数据缺口风险",
            "trigger": "指数/成交额/涨跌家数未全部取得可信收盘数据，或开盘后量能与承接明显弱于预期。",
            "action": (
                "不依据缺失数值做确定性判断；开盘后以真实量价更新。当前空仓，不生成旧持仓止损、仓位或买卖指令。"
                if self.account_empty else
                "不依据缺失数值做确定性判断；开盘后以真实量价更新，旧止损价为待复核参数，不作为自动执行依据。"
            ),
        }]
        names = {str(stock.get("name", "")) for stock in self.portfolio.get("stocks", [])}
        if "*ST建艺" in names or "ST建艺" in "".join(names):
            risks.append({
                "level": "高",
                "color": "red",
                "title": "*ST建艺特别风险",
                "trigger": "ST标的存在公告、退市风险警示、涨跌停与流动性约束；旧模板中的固定止损价未获当前数据验证。",
                "action": "先核对最新公告与交易状态，不沿用旧固定止损价；成本与仓位未与券商核对，不据此生成自动买卖或调仓指令。",
            })
        if any(row.get("change_pct") is None for row in self.market_data.get("indices", [])):
            risks.append({
                "level": "中",
                "color": "blue",
                "title": "指数涨跌暂缺",
                "trigger": "仅取得有效点位但未取得可信涨跌幅，不能据此推断市场强弱。",
                "action": "等待正式收盘数据或行情终端确认，禁止把暂缺当作0%。",
            })
        return risks

    def add_holdings_tracking(self, holdings=None):
        if self.account_empty:
            return None
        return super().add_holdings_tracking(holdings)

    def _build_holdings_strategy(self, us=None):
        if self.account_empty:
            return []
        strategies = super()._build_holdings_strategy(us)
        for row in strategies:
            name = str(row.get("name", ""))
            if finite_number(row.get("profit_pct")) is not None and row["profit_pct"] <= -40:
                row.update({
                    "priority": "成本待核对",
                    "priority_color": "yellow",
                    "action": "先核对成本口径",
                    "action_detail": "快照成本与现价差异超过40%，未排除除权/复权或历史成本口径问题；不按“大幅浮亏”自动生成减仓指令。请先核对券商真实成本、可用仓位与最新公告。",
                })
            elif "ST建艺" in name:
                row.update({
                    "priority": "ST风险优先",
                    "priority_color": "red",
                    "action": "ST风控优先",
                    "action_detail": "成本与仓位未与券商核对，不据此生成自动买卖或调仓指令；请核对最新公告与交易状态，不沿用旧固定止损价。",
                })
            else:
                # 所有持仓：移除命令式操作建议，改为中性观察
                s1 = row.get("support1", 0)
                r1 = row.get("resistance1", 0)
                if s1 and r1:
                    row.update({
                        "action": "持有观察",
                        "action_detail": f"成本/仓位未与券商核对，不据此生成自动买卖或调仓指令；技术观察位 S:{s1:.0f} / R:{r1:.0f}，仅供参考。",
                    })
        return strategies

    def _one_line_command(self, themes, holdings):
        if self.account_empty:
            return "当前空仓；只按统一时点的市场宽度、量能、题材扩散与证伪条件观察，不生成账户级买卖、止损或仓位指令。"
        return "成本/仓位未与券商核对，以下为条件化风险观察而非操作指令：关注开盘承接与量能变化，破位时注意风控纪律，旧止损价待复核。"

    def _add_empty_battle_plan(self):
        review_topics = (self.topic_review or {}).get("topics", [])
        checks = []
        for topic in review_topics[:3]:
            name = topic.get("name", "")
            for item in topic.get("next_checks", [])[:2]:
                checks.append(f"<li><span class='text-white/80'>{esc(name)}</span>：{esc(item)}</li>")
        if not checks:
            checks = [
                "<li>观察主要指数与市场宽度是否同向改善，不把竞价或开盘初强势外推全天。</li>",
                "<li>比较各题材的成交、资金、涨跌扩散、涨停溢价与连续性，使用同一时点和同一口径。</li>",
                "<li>保留证伪条件，不沿用旧 S 级名单，也不因历史关注方向额外加权。</li>",
            ]
        content = f'''
        <div class="rounded-xl border border-white/10 bg-white/[0.045] p-5">
          <div class="grid md:grid-cols-3 gap-3 mb-4">
            <div class="rounded-lg bg-blue-500/[0.07] border border-blue-400/15 p-3 text-center">
              <div class="text-xs text-white/45 mb-1">账户状态</div>
              <div class="text-xl font-black text-blue-200">空仓</div>
              <div class="text-[10px] text-white/35">2026-12-28 起生效</div>
            </div>
            <div class="rounded-lg bg-white/[0.04] border border-white/10 p-3 text-center">
              <div class="text-xs text-white/45 mb-1">现金 / 总资产</div>
              <div class="text-xl font-black text-white/55">待对账</div>
              <div class="text-[10px] text-white/35">未由成交记录推导</div>
            </div>
            <div class="rounded-lg bg-white/[0.04] border border-white/10 p-3 text-center">
              <div class="text-xs text-white/45 mb-1">持仓诊断 / 止损</div>
              <div class="text-xl font-black text-white/55">不适用</div>
              <div class="text-[10px] text-white/35">无未平仓证券</div>
            </div>
          </div>
          <div class="text-sm font-semibold text-white/90 mb-2">今日只看市场验证，不生成账户操作指令</div>
          <ul class="list-disc pl-5 space-y-1.5 text-xs text-white/60 leading-relaxed">{''.join(checks)}</ul>
          <div class="mt-4 text-[11px] text-white/35">实际卖出价格、数量、费用、已实现盈亏与现金余额未知；如需账户收益分析，须先与券商成交记录对账。</div>
        </div>'''
        self.add_section("空仓状态与今日观察", content, "🧭")

    def add_battle_plan(self):
        if self.account_empty:
            self._add_empty_battle_plan()
            return None
        super().add_battle_plan()

        def transform(content: str) -> str:
            # 移除固定仓位建议和命令式持仓动作统计
            content = re.sub(
                r'<div class="text-center"><div class="text-white/50 text-xs mb-1">仓位建议</div>'
                r'<div class="text-2xl font-black text-yellow-400">[^<]*</div>'
                r'<div class="text-\[10px\] text-white/40">[^<]*</div></div>',
                '<div class="text-center"><div class="text-white/50 text-xs mb-1">仓位建议</div>'
                '<div class="text-2xl font-black text-yellow-400">暂缺</div>'
                '<div class="text-[10px] text-white/40">成本/仓位未与券商核对，不生成自动建议</div></div>',
                content,
            )
            content = re.sub(
                r'<div class="text-center"><div class="text-white/50 text-xs mb-1">持仓动作</div>'
                r'<div class="text-2xl font-black text-orange-400">[^<]*</div>'
                r'<div class="text-\[10px\] text-white/40">[^<]*</div></div>',
                '<div class="text-center"><div class="text-white/50 text-xs mb-1">持仓动作</div>'
                '<div class="text-2xl font-black text-orange-400">待核对</div>'
                '<div class="text-[10px] text-white/40">不生成自动买卖或调仓指令</div></div>',
                content,
            )
            content = content.replace(
                "14:30防CPI避险；21:30 CPI公布",
                "14:30观察尾盘承接与涨跌家数；未核验的CPI/会议时间不写入",
            )
            # 移除父类硬编码的命令式纪律（成本/仓位未与券商核对，不得作为操作指令）
            content = content.replace(
                '高开3%以上不追、破位不硬扛、仓位不超7成',
                '关注开盘承接与量能变化，旧止损价为待复核参数，成本/仓位未与券商核对前不生成自动指令',
            )
            # 缺失价格导致的 0.00/-100/S:0 等仅是计算占位，不能展示。
            missing_names = {
                stock.get("name") for stock in self.portfolio.get("stocks", [])
                if stock.get("_price_missing")
            }
            if missing_names:
                content = content.replace("¥0.00", "¥暂缺")
                content = content.replace(">-100.0%<", ">暂缺<")
                content = re.sub(r"S:0/0", "S:暂缺", content)
                content = re.sub(r"R:0/0", "R:暂缺", content)
            if not self.global_market.get("indices"):
                content = re.sub(
                    r'(<div class="text-center"><div class="text-white/50 text-xs mb-1">外盘情绪</div>'
                    r'<div class="text-2xl font-black text-red-400">)[^<]+(</div>'
                    r'<div class="text-\[10px\] text-white/40">)[^<]*(</div></div>)',
                    r"\1数据暂缺\2未取得目标日有效外盘；不按0%计算\3",
                    content,
                )
            content += (
                '<div class="mt-3 text-[10px] text-white/40">'
                '作战计划中的支撑/压力、情景观察与评级均为规则模型输出，不是预测、不是收益承诺、不是账户操作指令；'
                '持仓盈亏仅按快照成本与昨收计算，未与券商核对；成本/仓位不据此生成自动买卖或调仓指令。'
                '</div>'
            )
            return content

        self._replace_section("🎯 今日作战计划", transform)

    def add_risk_warning(self):
        # 使用与风险提示章节一致的卡片样式，但内容只来自当前数据与已知持仓风险。
        risks = self._generate_risks()
        colors = {
            "高": ("bg-red-500/20", "text-red-400", "border-red-500/30"),
            "中": ("bg-yellow-500/20", "text-yellow-400", "border-yellow-500/30"),
            "低": ("bg-green-500/20", "text-green-400", "border-green-500/30"),
        }
        cards = []
        for risk in risks:
            level = risk.get("level", "中")
            bg, text, border = colors.get(level, colors["中"])
            cards.append(f'''
            <div class="{bg} {border} border rounded-xl p-4">
              <div class="flex items-center gap-2 mb-2">
                <span>⚠️</span><span class="text-white font-semibold">{esc(risk['title'])}</span>
                <span class="ml-auto text-xs font-bold {text} px-2 py-0.5 rounded-full bg-white/10">{esc(level)}风险</span>
              </div>
              <p class="text-sm text-white/60 m-0">{esc(risk.get('trigger'))} {esc(risk.get('action'))}</p>
            </div>''')
        self.add_section("风险提示", '<div class="grid md:grid-cols-2 gap-3">' + "".join(cards) + "</div>", "⚠️")

    def add_integrity_notes(self):
        gaps = list(dict.fromkeys(self.integrity_gaps))
        gap_html = "".join(f"<li>{esc(item)}</li>" for item in gaps) or "<li>核心行情与新闻字段均通过完整性检查。</li>"
        news_errors = self.news_meta.get("errors", [])
        empty_note = (
            "当前为显式空仓状态：不展示旧持仓盈亏、健康分、止损、个性化仓位或买卖指令；现金、总资产与已实现盈亏待券商对账。"
            if self.account_empty else
            f"持仓快照日期：{esc(self.integrity_portfolio_date or '暂缺')}；过期或非结构化操作建议不渲染。"
        )
        error_note = (
            f'<div class="mt-3 text-xs text-yellow-200/60">新闻采集告警：{esc("；".join(news_errors[:3]))}；'
            "已保留可用归档或标暂缺，未补造内容。</div>" if news_errors else ""
        )
        md = self.market_data.get("market_data", {})
        if not isinstance(md, dict):
            md = {}
        gain9 = finite_number(md.get("gain_over_9_count"))
        drop9 = finite_number(md.get("drop_over_9_count"))
        if gain9 is not None and drop9 is not None:
            snapshot = str(self.integrity_market_meta.get("snapshot_date") or "")
            try:
                day_label = f"{int(snapshot[5:7])}月{int(snapshot[8:10])}日" if len(snapshot) >= 10 else "最近交易日"
            except ValueError:
                day_label = "最近交易日"
            price_move_note = (
                f"{day_label}{gain9:g}只涨幅9%以上、{drop9:g}只跌幅9%以上是价格变动统计口径，"
                "不是涨停/跌停家数；涨跌停因ST、北交所、封单等口径差异不强行合并为单一数值。"
            )
        else:
            price_move_note = (
                "涨幅/跌幅9%以上属于价格变动统计口径，不是涨停/跌停家数；"
                "缺少经核验数值时显示暂缺，不以0代替。"
            )
        content = f'''
        <div class="text-sm text-white/65 leading-relaxed">
          <div class="text-white font-semibold mb-2">数据口径</div>
          <ul class="list-disc pl-5 space-y-1 text-xs">
            <li>A股盘前行情优先使用目标日前最近的可信收盘快照；0.00、固定成交额/涨跌家数等旧占位已剔除。</li>
            <li>重要新闻仅来自新浪财经7×24原文/直播条目，保留发布时间与链接；无合格条目时分类显示暂缺。</li>
            <li>未来48小时事件只有在可逐条回溯官方日历时才列为已核验；媒体日程仅作线索，缺失不等于当日没有事件。韭研模拟热度榜已移除。</li>
            <li>题材评分、情景推演与支撑压力属于规则模型参考，不是实时新闻、确定预测或真实账户仓位；当前有复核文件时不展示旧 S/A/B 分数。</li>
            <li>{empty_note}</li>
            <li>{esc(price_move_note)}</li>
          </ul>
          <div class="text-white font-semibold mt-4 mb-2">仍缺失/未验证的数据项</div>
          <ul class="list-disc pl-5 space-y-1 text-xs text-yellow-100/65">{gap_html}</ul>
          {error_note}
        </div>'''
        self.add_section("数据口径与缺失清单", content, "🧾")

    def _postprocess_sections(self):
        # 持仓卡片：旧风险条/空建议不能伪装成当日诊断。
        def holdings_transform(content: str) -> str:
            snapshot = self.integrity_market_meta.get("snapshot_date") or "最近有效收盘"
            if snapshot and snapshot != "最近有效收盘":
                short_date = snapshot[5:]
                content = re.sub(r"今日 (?=[+\-]?\d)", f"{short_date} ", content)
            content = content.replace(
                '<div class="text-sm text-white/80 leading-relaxed"></div>',
                '<div class="text-sm text-white/50 leading-relaxed">暂无经核验的当日个股操作建议；请结合最新公告、真实成本与作战计划风控纪律。</div>',
            )
            if any(stock.get("_price_missing") for stock in self.portfolio.get("stocks", [])):
                content = content.replace("¥0.00", "¥暂缺")
                content = content.replace("今日 +0.0%", "今日 暂缺")
                content = content.replace("今日 -0.0%", "今日 暂缺")
                content = re.sub(r">[-+]?100\.0%<", ">盈亏暂缺<", content, count=0)
            content += (
                '<div class="mt-3 text-xs text-white/40">成本、现价与盈亏来自最近可用持仓快照，'
                '未与券商账户实时核对；风险条已统一标为待校准，不代表实时止损结论。若成本与现价差异较大，先排除除权/复权因素，不按未核对盈亏自动生成减仓指令。</div>'
            )
            return content

        self._replace_section("持仓跟踪", holdings_transform)

        def battle_transform_extra(content: str) -> str:
# 清理旧"等CPI落地再决策"
            content = content.replace("等CPI落地再决策", "等待量能与市场承接确认后再决策")
            # 触发条件中的 "<4500亿" 未转义时会被浏览器当作标签起点，导致后半句不显示。
            content = content.replace("半日成交<4500亿", "半日成交&lt;4500亿")
            # 无有效美股科技股样本时，父类把空映射均值按 0 计算并给 B 级；
            # 这属于以 0 冒充缺失，必须改为暂缺且不按 0 评级。
            tech_rows = [
                row for row in (self.global_data.get("tech_stocks") or [])
                if finite_number(row.get("change_pct")) is not None
                and finite_number(row.get("price"), positive=True) is not None
            ]
            if not tech_rows:
                theme_start = content.find("核心主线评级")
                if theme_start >= 0:
                    theme_end = content.find("持仓操作策略总表", theme_start)
                    if theme_end < 0:
                        theme_end = len(content)
                    block = content[theme_start:theme_end]
                    block = re.sub(r"美股映射[+-]?\d+\.\d+%", "美股映射暂缺", block)
                    block = re.sub(
                        r"美股映射板块均涨[+-]?\d+\.\d+%",
                        "美股映射板块表现暂缺（无有效样本，不按0%评级）",
                        block,
                    )
                    block, grade_n = re.subn(
                        r'(<div class="bg-gradient-to-r from-blue-500 to-cyan-500 text-white '
                        r'font-black text-sm px-2\.5 py-1 rounded-md min-w-\[32px\] text-center">)B(</div>)',
                        r"\1待核\2", block,
                    )
                    print(f"    [integrity] 无美股样本：主线映射已标暂缺，等级待核 {grade_n} 项")
                    content = content[:theme_start] + block + content[theme_end:]
                content, impact_n = re.subn(
                    r'(<td class="py-2\.5 px-1 text-center"><span class="[^"]* font-medium">)'
                    r'[^<]*[+-]\d+\.\d+%(</span></td>)',
                    r"\1➖ 暂缺\2", content,
                )
                print(f"    [integrity] 持仓外盘列标暂缺 {impact_n} 行")
                content = content.replace(
                    '<div class="grid grid-cols-2 md:grid-cols-4 gap-2 mb-4"></div>',
                    '<div class="mb-4 rounded-lg border border-yellow-500/20 bg-yellow-500/5 p-3 '
                    'text-xs text-yellow-100/65">隔夜外盘有效数据暂缺：不按0%计算映射强弱，'
                    '不生成外盘利好/利空传导结论。</div>',
                    1,
                )
                content = content.replace(
                    '<ul class="text-sm space-y-1 text-white/80"></ul>',
                    '<ul class="text-sm space-y-1 text-white/60">'
                    '<li>外盘传导判断暂缺：无有效美股指数/科技股样本，不以中性或0%替代。</li></ul>',
                    1,
                )
            if not any(row.get("name") == "费城半导体" for row in self.global_data.get("indices", [])):
                content = content.replace(
                    '<div class="text-xs text-white/50 mb-1">费城半导体</div>'
                    '<div class="text-lg font-bold text-white/60">+0.00%</div>',
                    '<div class="text-xs text-white/50 mb-1">费城半导体</div>'
                    '<div class="text-lg font-bold text-white/60">暂缺</div>',
                )
                content = re.sub(r"费半[+-]?\d+(?:\.\d+)?%", "费半暂缺", content)
            content = content.replace("width:暂缺%", "width:0%")
            content = content.replace(">暂缺%<", ">暂缺<")
            return content

        self._replace_section("🎯 今日作战计划", battle_transform_extra)

        # 重要新闻：修复新浪财经7x24首页链接，标为直播条目，不伪装成原文深链
        def news_transform(html_text: str) -> str:
            html_text = html_text.replace(
                'href="https://finance.sina.com.cn/7x24/" target="_blank" rel="noopener" class="hover:text-blue-300"',
                'href="https://finance.sina.com.cn/7x24/" target="_blank" rel="noopener noreferrer" class="hover:text-blue-300" title="新浪财经7x24直播首页（无独立原文链接）"'
            )
            html_text = html_text.replace(
                'href="https://finance.sina.com.cn/7x24/" target="_blank" rel="noopener" class="text-blue-300/70 hover:text-blue-300">查看原文/直播条目',
                'href="https://finance.sina.com.cn/7x24/" target="_blank" rel="noopener noreferrer" class="text-blue-300/70 hover:text-blue-300" title="新浪财经7x24直播首页（无独立原文链接）">直播条目（无独立原文链接）'
            )
            return html_text
        self._replace_section("重要新闻汇总", news_transform)

        # 全球市场：在章节末尾明确缺失项；无有效数据时不显示“数据升级中”等无关文案。
        missing_global = [x for x in self.integrity_gaps if x.startswith(("全球指数", "商品"))]
        if missing_global:
            note = (
                '<div class="mt-4 rounded-lg border border-yellow-500/20 bg-yellow-500/5 p-3 '
                'text-xs text-yellow-100/65">以下为未取得有效数值、采集失败或尚未覆盖的项目；未以0或旧值补齐：'
                + esc("、".join(missing_global)) + "</div>"
            )
            self._replace_section("隔夜全球市场", lambda content: content + note)


def build_generator(
    *,
    target_date: str,
    project_dir: Path,
) -> tuple[IntegrityPremarketGenerator, dict[str, Any]]:
    target_dt = datetime.strptime(target_date, "%Y-%m-%d")
    market, market_meta = select_market_snapshot(project_dir, target_dt)
    portfolio, portfolio_date, portfolio_warnings = select_portfolio(project_dir, target_dt)

    global_raw = None
    global_path = project_dir / "data" / "global_market.json"
    if global_path.exists():
        try:
            global_raw = json.loads(global_path.read_text(encoding="utf-8"))
        except Exception:
            global_raw = {}
    global_data, global_warnings = clean_global_market(global_raw, target_date)

    holding_names = [str(stock.get("name", "")) for stock in portfolio]
    if is_empty_account(target_date):
        # 空仓后连新闻分类也不再按旧7只名称加权检索。
        holding_names = []
    # 历史重生成不抓“当前最新新闻”，防止把目标日之后的信息写入旧报告。
    allow_network = target_date == datetime.now().strftime("%Y-%m-%d")
    news_grouped, news_selected, news_meta = collect_news(
        project_dir=project_dir,
        target_dt=target_dt,
        snapshot_date=market_meta.get("snapshot_date"),
        holding_names=holding_names,
        allow_network=allow_network,
    )

    generator = IntegrityPremarketGenerator(
        target_dt=target_dt,
        market=market,
        market_meta=market_meta,
        portfolio=portfolio,
        portfolio_date=portfolio_date,
        global_data=global_data,
        global_warnings=global_warnings + portfolio_warnings,
        data_dir=str(project_dir / "data"),
    )
    generator.news_grouped = news_grouped
    generator.news_selected = news_selected
    generator.news_meta = news_meta
    generator.integrity_gaps = missing_market_items(market, global_data)
    if not news_selected:
        generator.integrity_gaps.append("重要新闻：时间窗内无已归档/已采集的合格真实条目")
    generator.integrity_gaps.extend(global_warnings)
    generator.integrity_gaps.extend(portfolio_warnings)
    if news_meta.get("errors"):
        generator.integrity_gaps.append("部分新闻分页采集失败，已使用可用页与归档，未补造")
    _empty = is_empty_account(target_date)
    audit = {
        "target_date": target_date,
        "market": market_meta,
        "indices": market.get("indices", []),
        "market_data": market.get("market_data", {}),
        "portfolio_date": portfolio_date,
        "portfolio_count": 0 if _empty else len(portfolio),
        "account_empty": _empty,
        "news": news_meta,
        "news_items": news_selected,
        "missing": list(dict.fromkeys(generator.integrity_gaps)),
        "global_indices": len(global_data.get("indices", [])),
        "topic_review_as_of": (generator.topic_review or {}).get("as_of"),
        "topic_review_accepted": bool(generator.topic_review),
        "topic_review_note": generator.topic_review_note,
        "topic_review_post_cutoff": generator.topic_review_post_cutoff,
    }
    return generator, audit
