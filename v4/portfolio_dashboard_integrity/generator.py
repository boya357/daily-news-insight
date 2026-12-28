'''Evidence-bounded portfolio dashboard renderer.

The V3 Pro renderer contains static diagnosis templates and legacy risk copy.
This subclass keeps its page shell while replacing data normalization and
every content module that can assert unsupported facts.
'''
from __future__ import annotations

import copy
import html
import json
import sys
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parents[2]
V3_DIR = BASE_DIR / "v3"
if str(V3_DIR) not in sys.path:
    sys.path.insert(0, str(V3_DIR))

from generators.portfolio_dashboard_pro import PortfolioDashboardProGenerator  # noqa: E402


REVIEW_NOTE = "原始参数待复核，不构成交易指令"
COST_NOTE = "股数与成本沿用 portfolio.json，未与近期成交/送转对账；市值、浮盈亏和权重均为机械计算。"
HEALTH_NOTE = "基于未复核旧止损参数，仅为内部风险排序，不是可靠评级。"
NEWS_SCAN_NOTE = "本次未做全量公告/舆情扫描，不据此判断有无重大事件。"
NO_NORTHBOUND_NOTE = "无机构持仓变化、北向加减仓及多日连续性数据，不作相关推断。"


def _number(value: Any, default: float | None = None) -> float | None:
    if value is None or value == "" or value == "N/A":
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _esc(value: Any) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def _pct(value: float, digits: int = 2, signed: bool = True) -> str:
    sign = "+" if signed and value > 0 else ""
    return f"{sign}{value:.{digits}f}%"


def _amount(value: float, digits: int = 2) -> str:
    return f"{value:+,.{digits}f}"


def _fund(value: float | None) -> str:
    if value is None:
        return "未提供"
    if abs(value) >= 100_000_000:
        return f"{value / 100_000_000:+.2f}亿"
    if abs(value) >= 10_000:
        return f"{value / 10_000:+.2f}万"
    return f"{value:+.0f}元"


class SafePortfolioDashboardGenerator(PortfolioDashboardProGenerator):
    '''Normalize canonical quote fields and render only supported statements.'''

    def __init__(
        self,
        data_path: str = "data/portfolio.json",
        independent_checks: dict[str, dict[str, Any]] | None = None,
        event_facts: dict[str, dict[str, str]] | None = None,
    ):
        self.independent_checks = independent_checks or {}
        self.event_facts = event_facts or {}
        self.verification_errors: list[str] = []
        super().__init__(data_path=data_path)
        if self.verification_errors:
            raise ValueError("独立核验不一致: " + "; ".join(self.verification_errors))

    def _load_data(self):
        path = Path(self.data_path)
        if not path.is_absolute() and not path.exists():
            path = BASE_DIR / path
        with path.open("r", encoding="utf-8") as f:
            self.data = copy.deepcopy(json.load(f))
        self.portfolio = self.data.get("portfolio", {})
        self.stocks = self.data.get("stocks", [])
        self.longhubang = {}
        self._raw_health_score = self.portfolio.get("health_score")
        self._normalize()

    def _technical_snapshot(self, code: str, data_date: str) -> dict[str, Any]:
        path = BASE_DIR / "data" / "stock_analysis" / f"{code}.json"
        if not path.exists():
            return {}
        try:
            with path.open("r", encoding="utf-8") as f:
                payload = json.load(f)
        except (OSError, json.JSONDecodeError):
            return {}
        analyze_time = str(payload.get("analyze_time") or payload.get("update_time") or "")
        if data_date and not analyze_time.startswith(data_date):
            return {}
        technical = payload.get("technical") or {}
        return {
            "analyze_time": analyze_time,
            "macd": (technical.get("macd") or {}).get("signal") or "",
            "trend": (technical.get("trend") or {}).get("direction") or "",
            "support": (technical.get("support_resistance") or {}).get("support"),
            "sector": payload.get("sector") or "",
        }

    def _normalize(self):
        p = self.portfolio
        data_date = str(p.get("data_date") or (self.stocks[0].get("data_date") if self.stocks else ""))
        total_value = total_cost = total_pnl = total_day = 0.0
        profit_count = loss_count = flat_count = 0

        for s in self.stocks:
            code = str(s.get("code", ""))
            name = str(s.get("name", code))
            shares = _number(s.get("shares"))
            cost = _number(s.get("cost_price"))
            current = _number(s.get("current_price"))
            pre_close = _number(s.get("pre_close", s.get("prev_close")))
            if shares is None or cost is None or current is None or pre_close is None:
                raise ValueError(f"{name} 缺少股数、成本、current_price 或 pre_close")
            if min(shares, cost, current, pre_close) <= 0:
                raise ValueError(f"{name} 的股数、成本、收盘价和前收必须为正数")

            # These are the only quote/PnL inputs used by this renderer.
            s["shares"] = shares
            s["cost_price"] = cost
            s["current_price"] = current
            s["pre_close"] = pre_close
            s["today_change"] = current / pre_close - 1
            s["today_high"] = _number(s.get("today_high"))
            s["today_low"] = _number(s.get("today_low"))
            s["today_open"] = _number(s.get("today_open"))
            s["market_value"] = shares * current
            s["cost_value"] = shares * cost
            pnl = shares * (current - cost)
            day_pnl = shares * (current - pre_close)
            s["profit_loss"] = pnl
            s["profit_loss_amount"] = pnl
            s["profit_amount"] = pnl
            s["daily_profit_amount"] = day_pnl
            s["profit_pct"] = (current - cost) / cost * 100
            s["profit_ratio"] = (current - cost) / cost
            s["_day_pnl"] = day_pnl

            stop = _number(s.get("stop_loss_price"))
            s["stop_loss_price"] = stop
            status = str(s.get("stop_loss_status") or "")
            note = str(s.get("stop_loss_note") or "")
            needs_review = "待复核" in status or "待复核" in note
            s["_stop_needs_review"] = needs_review
            if stop and stop > 0:
                distance = current / stop - 1
                s["distance_to_stop_loss"] = distance
                s["distance_to_stop_loss_ratio"] = distance
                s["distance_to_stop_loss_pct"] = distance * 100
            else:
                s["distance_to_stop_loss"] = None
                s["distance_to_stop_loss_pct"] = None

            main_net = _number(s.get("main_fund_net_yuan"))
            s["main_fund_net_yuan"] = main_net
            s["main_fund"] = _fund(main_net)
            s["_main_fund_inflow"] = bool(main_net is not None and main_net > 0)

            tech = self._technical_snapshot(code, data_date)
            s["_tech"] = tech
            support = _number(tech.get("support"))
            s["_observation_support"] = support
            macd = str(tech.get("macd") or "")
            trend = str(tech.get("trend") or "")
            sector = str(tech.get("sector") or s.get("sector") or "")
            s["_sector"] = sector
            s["_quote_verified"] = False
            s["_fund_verified"] = False

            checks = self.independent_checks.get(code, {})
            for field in ("current_price", "pre_close", "today_high", "today_low", "today_open"):
                if field not in checks or checks[field] is None:
                    continue
                expected = _number(checks[field])
                actual = s.get(field)
                if expected is None or actual is None or abs(expected - actual) > 0.005:
                    self.verification_errors.append(
                        f"{name} {field}: 页面数据 {actual!r} != 独立核验 {expected!r}"
                    )
                else:
                    s["_quote_verified"] = True
            if "main_fund_net_yuan" in checks and main_net is not None:
                expected = _number(checks["main_fund_net_yuan"])
                if expected is None or abs(expected - main_net) > 1:
                    self.verification_errors.append(f"{name} 主力净额不一致")
                else:
                    s["_fund_verified"] = True

            diagnosis = s.setdefault("diagnosis", {})
            technical_desc = []
            if macd:
                technical_desc.append(f"MACD：{macd}")
            if trend:
                technical_desc.append(f"趋势字段：{trend}")
            if not technical_desc:
                technical_desc.append("本次未取得同日期可核验的 MACD/趋势快照。")
            if support is not None:
                technical_desc.append(f"技术快照 support（近20日低点口径）{support:.2f} 元，仅作观察位")
            diagnosis["technical"] = {
                "title": "技术面",
                "status": "neutral",
                "value": "指标快照" if macd or trend else "数据缺失",
                "desc": "；".join(technical_desc) + "。不同周期指标可能不一致，不合并成单一交易结论。",
            }

            if main_net is None:
                fund_desc = f"{data_date} 当日主力净额缺失。"
                fund_value = "未提供"
            else:
                fund_desc = f"{data_date} 单日主力净额 {_fund(main_net)}（{'净流入' if main_net > 0 else '净流出' if main_net < 0 else '持平'}）"
                if s["_fund_verified"]:
                    fund_desc += "，已经资金接口复核"
                fund_desc += "；不代表连续流入/流出。"
                fund_value = _fund(main_net)
            diagnosis["fund"] = {
                "title": "资金面",
                "status": "good" if main_net is not None and main_net > 0 else "bad",
                "value": fund_value,
                "desc": fund_desc + "无机构持仓或北向加减仓数据。",
            }

            event = self.event_facts.get(code, {})
            if event.get("desc"):
                news_desc = str(event["desc"])
                s["_news_source_url"] = str(event.get("url", ""))
                s["_news_source_name"] = str(event.get("source", "已有公开来源"))
                news_value = "已有公开事件"
            else:
                news_desc = NEWS_SCAN_NOTE
                s["_news_source_url"] = ""
                s["_news_source_name"] = ""
                news_value = "未做全量扫描"
            diagnosis["news"] = {
                "title": "消息面",
                "status": "warning" if event else "neutral",
                "value": news_value,
                "desc": news_desc,
            }
            raw_industry = str(s.get("industry") or "未提供")
            diagnosis["industry"] = {
                "title": "产业面",
                "status": "neutral",
                "value": sector or "未统一分类",
                "desc": f"个股标签：{raw_industry}。未更新产业景气评级，不据此推断需求、政策或行业持续性。",
            }

            total_value += s["market_value"]
            total_cost += s["cost_value"]
            total_pnl += pnl
            total_day += day_pnl
            if pnl > 0:
                profit_count += 1
            elif pnl < 0:
                loss_count += 1
            else:
                flat_count += 1

        p["data_date"] = data_date
        p["total_value"] = total_value
        p["total_cost"] = total_cost
        p["total_pnl"] = total_pnl
        p["total_return"] = total_pnl / total_cost if total_cost else 0
        p["total_return_pct"] = p["total_return"] * 100
        p["daily_profit_amount"] = total_day
        p["profit_count"] = profit_count
        p["loss_count"] = loss_count
        p["flat_count"] = flat_count
        p["stock_count"] = len(self.stocks)
        p["cost_note"] = COST_NOTE
        p["health_score_note"] = HEALTH_NOTE

    # Never use the V3 static diagnosis mapping.
    def _get_diagnosis_details(self, dim_key, status, stock):
        return []

    def _metric(self, label: str, value: str, color: str = "white", sub: str = "") -> str:
        sub_html = f'<div style="font-size:10px;opacity:.58;margin-top:3px;">{_esc(sub)}</div>' if sub else ""
        return f'''
        <div style="background:rgba(255,255,255,.07);border-radius:12px;padding:12px 8px;text-align:center;min-width:0;">
          <div style="font-size:11px;opacity:.68;margin-bottom:5px;">{_esc(label)}</div>
          <div style="font-size:15px;font-weight:800;color:{color};overflow-wrap:anywhere;">{_esc(value)}</div>
          {sub_html}
        </div>'''

    def _empty_hero(self) -> str:
        p = self.portfolio
        date = p.get("data_date", "")
        compact = date.replace("-", "")
        return f'''
        <section class="card-glass p-6 mb-6" data-snapshot-date="{_esc(compact)}" data-account-state="empty">
          <div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start;margin-bottom:20px;">
            <div>
              <h1 style="font-size:28px;font-weight:900;margin:0;">持仓智能预警仪表盘 · 当前空仓</h1>
              <p style="opacity:.72;font-size:13px;margin:7px 0 0;">2026-12-28 主人确认旧7只已全部卖出 / 历史组合仅归档，不再作为当前持仓</p>
              <p style="opacity:.68;font-size:12px;margin:7px 0 0;">状态日期：{_esc(date)} · 确认时间 {_esc(p.get("update_time", ""))}</p>
            </div>
            <div style="font-size:11px;line-height:1.7;opacity:.72;max-width:420px;">
              空仓期间停止旧持仓盈亏、健康分、止损和个性化仓位分析。<br>新的实际持仓以主人提供的成交与持仓清单为准。
            </div>
          </div>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:12px;align-items:stretch;">
            {self._metric("当前持仓", "0只", "white", "无未平仓证券")}
            {self._metric("当前持仓市值", "¥0", "white", "不代表现金或总资产")}
            {self._metric("可用现金", "暂缺", "#f59e0b", "需券商账户数据")}
            {self._metric("已实现盈亏", "暂缺", "#f59e0b", "需与成交记录对账")}
            {self._metric("当日账户收益", "暂缺", "#f59e0b", "不用旧持仓涨跌代算")}
          </div>
          <div style="margin-top:14px;padding:12px 14px;border:1px solid rgba(59,130,246,.28);background:rgba(59,130,246,.1);border-radius:12px;font-size:12px;line-height:1.75;color:rgba(255,255,255,.86);">
            卖出价格、数量、费用、现金余额和已实现盈亏均未提供，本页不臆造。旧组合的股数、成本、浮盈亏和止损参数仅保留在历史备份中，不构成当前交易指令。
          </div>
        </section>'''

    def add_stock_cards(self) -> str:
        if self.stocks:
            return super().add_stock_cards()
        return '''
        <section class="card-glass p-6 mb-6" data-empty-portfolio="true">
          <h2 class="section-title"><span>📭</span>当前无持仓诊断</h2>
          <p style="font-size:13px;line-height:1.8;color:rgba(255,255,255,.75);margin:0;">
            旧7只已全部卖出，因此不再展示个股技术面、资金面、健康分、止损位、压力支撑或仓位建议。
            市场与题材复盘继续独立进行，不因历史持仓或个人偏好调整评级。
          </p>
        </section>'''

    def add_hero_dashboard(self) -> str:
        p = self.portfolio
        if not self.stocks:
            return self._empty_hero()
        date = p.get("data_date", "")
        compact = date.replace("-", "")
        total_return = p["total_return"] * 100
        color = "#10b981" if total_return >= 0 else "#ef4444"
        day_color = "#10b981" if p["daily_profit_amount"] >= 0 else "#ef4444"
        return f'''
        <section class="card-glass p-6 mb-6" data-snapshot-date="{_esc(compact)}">
          <div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start;margin-bottom:20px;">
            <div>
              <h1 style="font-size:28px;font-weight:900;margin:0;">持仓智能预警仪表盘 · 数据完整性修复版</h1>
              <p style="opacity:.72;font-size:13px;margin:7px 0 0;">Pro 页面体系 / V4 证据边界适配 / 仅作数据跟踪与风险复核</p>
              <p style="opacity:.68;font-size:12px;margin:7px 0 0;">数据日期：{_esc(date)}（{_esc(compact)}）· 收盘快照 · 源数据更新 {_esc(p.get("update_time", ""))}</p>
            </div>
            <div style="font-size:11px;line-height:1.7;opacity:.72;max-width:390px;">
              行情统一使用收盘价、前收、当日高低；今日涨跌幅按收盘价/前收重算。<br>本页不生成自动交易指令。
            </div>
          </div>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:12px;align-items:stretch;">
            {self._metric("组合累计收益率", _pct(total_return), color, "按机械成本口径")}
            {self._metric("健康分", str(self._raw_health_score if self._raw_health_score is not None else "未提供"), "#f59e0b", "含旧止损扣分")}
            {self._metric("持仓", f'{p["stock_count"]}只', "white", f'{p["profit_count"]}盈 / {p["loss_count"]}亏 / {p["flat_count"]}平')}
            {self._metric("总市值", f'¥{p["total_value"]:,.0f}', "white", "未与成交/送转对账")}
            {self._metric("累计浮动盈亏", f'{_amount(p["total_pnl"], 0)}元', color, f'成本 ¥{p["total_cost"]:,.0f}')}
            {self._metric("当日机械盈亏", f'{_amount(p["daily_profit_amount"], 0)}元', day_color, "按股数×收盘价变动")}
          </div>
          <div style="margin-top:14px;padding:12px 14px;border:1px solid rgba(245,158,11,.28);background:rgba(245,158,11,.1);border-radius:12px;font-size:12px;line-height:1.75;color:rgba(255,255,255,.86);">
            <strong>健康分限制：</strong>{HEALTH_NOTE}<br>
            <strong>持仓口径限制：</strong>{COST_NOTE}
          </div>
        </section>'''

    def _generate_stock_card(self, stock) -> str:
        name = stock["name"]
        code = stock["code"]
        current = stock["current_price"]
        cost = stock["cost_price"]
        today = stock["today_change"] * 100
        pnl = stock["profit_loss"]
        pnl_pct = stock["profit_pct"]
        color = "#10b981" if pnl >= 0 else "#ef4444"
        today_color = "#10b981" if today >= 0 else "#ef4444"
        main_net = stock["main_fund_net_yuan"]
        fund_color = "#10b981" if main_net is not None and main_net > 0 else "#ef4444"
        high = stock.get("today_high")
        low = stock.get("today_low")
        high_text = f"{high:.2f}" if high is not None else "未提供"
        low_text = f"{low:.2f}" if low is not None else "未提供"
        tech = stock.get("_tech", {})
        verification = []
        if stock.get("_quote_verified"):
            verification.append("日K已复核")
        if stock.get("_fund_verified"):
            verification.append("资金已复核")
        sub = " / ".join(verification) if verification else "沿用组合快照"

        diag_cards = []
        for key, icon, title in (
            ("technical", "📈", "技术面"),
            ("fund", "💰", "资金面"),
            ("news", "📰", "消息面"),
            ("industry", "🏭", "产业面"),
        ):
            d = stock["diagnosis"][key]
            source_link = ""
            if key == "news" and stock.get("_news_source_url"):
                source_link = (
                    f'<a href="{_esc(stock["_news_source_url"])}" target="_blank" rel="noopener noreferrer" '
                    f'style="display:inline-block;margin-top:7px;color:#93c5fd;font-size:11px;">'
                    f'{_esc(stock.get("_news_source_name", "公开来源"))}原文 ↗</a>'
                )
            diag_cards.append(f'''
            <div style="flex:1 1 220px;min-width:0;background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:14px;">
              <div style="font-weight:800;font-size:13px;margin-bottom:7px;">{icon} {_esc(title)}</div>
              <div style="font-size:13px;font-weight:800;color:#fcd34d;margin-bottom:6px;overflow-wrap:anywhere;">{_esc(d.get("value", ""))}</div>
              <p style="font-size:11px;line-height:1.65;color:rgba(255,255,255,.7);margin:0;">{_esc(d.get("desc", ""))}</p>
              {source_link}
            </div>''')

        return f'''
        <article class="stock-card card-glass p-6 mb-6" data-stock-code="{_esc(code)}">
          <div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start;margin-bottom:18px;">
            <div>
              <h2 style="font-size:22px;font-weight:800;margin:0;">{_esc(name)} <span style="font-size:13px;opacity:.62;">{_esc(code)}</span></h2>
              <div style="font-size:11px;opacity:.62;margin-top:7px;">{_esc(stock.get("_sector") or stock.get("industry") or "行业未分类")} · {_esc(sub)}</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:26px;font-weight:900;color:{color};">{_pct(pnl_pct)}</div>
              <div style="font-size:13px;color:{today_color};margin-top:3px;">今日 {_pct(today)}</div>
            </div>
          </div>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin-bottom:12px;">
            {self._metric("成本价", f'¥{cost:.2f}')}
            {self._metric("收盘价", f'¥{current:.2f}', today_color)}
            {self._metric("持仓市值", f'¥{stock["market_value"]:,.0f}')}
            {self._metric("浮动盈亏", f'{_amount(pnl, 0)}元', color)}
            {self._metric("今日涨跌", _pct(today), today_color)}
            {self._metric("当日主力净额", stock["main_fund"], fund_color, stock.get("main_fund_date") or str(self.portfolio.get("data_date", "")))}
          </div>
          <div style="font-size:11px;line-height:1.7;opacity:.62;margin-bottom:16px;">
            {stock["shares"]:g} 股（未对账） · 前收 {stock["pre_close"]:.2f} 元 · 今日高/低 {high_text} / {low_text} 元
          </div>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">{''.join(diag_cards)}</div>
        </article>'''

    def _stock_risk_block(self, s: dict) -> str:
        name = s["name"]
        stop = s.get("stop_loss_price")
        if stop:
            if s.get("_stop_needs_review"):
                stop_text = f"原始止损参数：{stop:.2f} 元，{REVIEW_NOTE}。"
            else:
                stop_text = f"原始风控参数：{stop:.2f} 元，沿用组合 JSON，未获主人本次确认，不构成交易指令。"
        else:
            stop_text = "未提供可核验的原始止损参数，不生成止损价。"
        support = s.get("_observation_support")
        if support is not None:
            support_text = f"技术观察位（近20日低点口径）：{support:.2f} 元，仅用于跟踪，不是主人确认的止损。"
        else:
            support_text = "本次未取得同日期技术支撑快照，不生成技术观察位。"
        return f'''
        <div class="card-glass p-4 mb-6" style="margin-top:-14px;border-left:3px solid #f59e0b;">
          <div style="font-size:13px;font-weight:800;color:#fcd34d;margin-bottom:8px;">{_esc(name)} · 参数复核 / 技术观察</div>
          <div style="font-size:12px;line-height:1.8;color:rgba(255,255,255,.82);">{_esc(stop_text)}<br>{_esc(support_text)}</div>
          <div style="font-size:11px;line-height:1.7;color:rgba(255,255,255,.58);margin-top:7px;">
            旧价格仅保留用于参数复核，不代表已触发任何卖出信号；不生成自动交易或条件单。后续按主人确认后的风控纪律执行。
          </div>
        </div>'''

    def add_stress_test(self) -> str:
        if not self.stocks:
            return ""
        return f'''
        <section class="card-glass p-6 mb-6">
          <h2 class="section-title"><span>🧪</span>压力测试：待统一假设</h2>
          <p style="font-size:13px;line-height:1.8;color:rgba(255,255,255,.75);margin:0;">
            旧模板中的固定大盘/板块冲击、个别股票情景价和组合最大回撤缺少统一假设、权重计算与来源，本快照不予展示。
            JSON 中未核验的个股压力百分比也不视为预测。若要恢复压力测试，需先明确冲击情景、相关性、流动性和对账后的持仓权重。
          </p>
        </section>'''

    def add_position_advice(self) -> str:
        if not self.stocks:
            return ""
        rows = []
        for s in self.stocks:
            stop = s.get("stop_loss_price")
            if s.get("_stop_needs_review") and stop:
                review = f"原始参数 {stop:.2f} 元待复核，不构成交易指令"
            elif stop:
                review = f"原始参数 {stop:.2f} 元未获本次确认"
            else:
                review = "无有效止损参数"
            support = s.get("_observation_support")
            support_text = f"；技术观察位（近20日低点）{support:.2f} 元" if support is not None else ""
            rows.append(f'''
            <div style="background:rgba(255,255,255,.05);border-radius:12px;padding:13px 15px;margin-bottom:10px;font-size:12px;line-height:1.75;">
              <strong>{_esc(s["name"])}</strong>：收盘 {s["current_price"]:.2f} 元，今日 {_pct(s["today_change"] * 100)}，
              机械浮盈亏 {_amount(s["profit_loss"], 0)} 元，当日主力净额 {_fund(s.get("main_fund_net_yuan"))}。
              {_esc(review)}{_esc(support_text)}。
            </div>''')
        p = self.portfolio
        summary = (
            f'{p["data_date"]} 七只持仓中，{p["profit_count"]} 只机械盈利、{p["loss_count"]} 只机械亏损；'
            f'按未对账股数和成本计算，当日盈亏约 {_amount(p["daily_profit_amount"], 0)} 元，'
            f'累计浮盈亏约 {_amount(p["total_pnl"], 0)} 元，组合收益率 {_pct(p["total_return_pct"])}。'
            "本次重点是复核行情、资金口径和旧止损参数，不据此给出自动买卖或调仓指令。"
        )
        return f'''
        <section class="card-glass p-6 mb-6">
          <h2 class="section-title"><span>📋</span>持仓事实与复核清单</h2>
          {''.join(rows)}
          <div style="background:rgba(59,130,246,.12);border-left:4px solid #60a5fa;border-radius:12px;padding:15px;margin-top:14px;font-size:13px;line-height:1.8;">
            <strong>组合口径总结：</strong>{_esc(summary)}<br>
            <span style="opacity:.72;">{_esc(COST_NOTE)} 以上仅供数据跟踪与研究参考，不构成投资建议。</span>
          </div>
        </section>'''

    def add_risk_alert_panel(self) -> str:
        if not self.stocks:
            return ""
        review = [s for s in self.stocks if s.get("_stop_needs_review")]
        review_html = "".join(
            f'<div style="margin-bottom:7px;"><strong>{_esc(s["name"])}</strong>：'
            f'{s["stop_loss_price"]:.2f} 元，{REVIEW_NOTE}。</div>'
            for s in review if s.get("stop_loss_price") is not None
        ) or "<div>本次没有标记为待复核的原始止损参数。</div>"
        return f'''
        <section class="card-glass p-6 mb-6">
          <h2 class="section-title"><span>🔔</span>风险预警与数据质量</h2>
          <div class="warning-section" style="margin-bottom:14px;">
            <div style="font-weight:800;color:#fcd34d;margin-bottom:10px;">原始止损参数复核（{len(review)}只）</div>
            <div style="font-size:13px;line-height:1.8;">{review_html}</div>
            <div style="font-size:12px;line-height:1.7;opacity:.72;margin-top:8px;">{_esc(HEALTH_NOTE)}</div>
          </div>
          <div style="background:rgba(255,255,255,.055);border-radius:14px;padding:16px;font-size:13px;line-height:1.85;">
            <strong>仍存在的数据缺口</strong><br>
            1. {_esc(COST_NOTE)}<br>
            2. {_esc(NEWS_SCAN_NOTE)}<br>
            3. {_esc(NO_NORTHBOUND_NOTE)}<br>
            4. 组合波动率、夏普比率、相关性和统一行业集中度需要历史序列及对账后权重，本页不展示未计算的数值。
          </div>
        </section>'''

    def add_industry_analysis(self) -> str:
        if not self.stocks:
            return ""
        rows = []
        for s in self.stocks:
            weight = s["market_value"] / self.portfolio["total_value"] * 100 if self.portfolio["total_value"] else 0
            rows.append(f'''
            <div style="display:grid;grid-template-columns:minmax(90px,.8fr) minmax(150px,1.5fr) minmax(150px,1.5fr) 80px;gap:12px;padding:11px 0;border-bottom:1px solid rgba(255,255,255,.08);font-size:12px;align-items:start;">
              <strong>{_esc(s["name"])}</strong>
              <span style="opacity:.8;">{_esc(s.get("_sector") or "未提供")}</span>
              <span style="opacity:.58;">{_esc(s.get("industry") or "未提供")}</span>
              <span style="text-align:right;font-weight:700;">{weight:.1f}%</span>
            </div>''')
        return f'''
        <section class="card-glass p-6 mb-6">
          <h2 class="section-title"><span>🏭</span>行业标签与机械权重</h2>
          <p style="font-size:12px;line-height:1.75;opacity:.68;margin:0 0 12px;">
            行业字段沿用个股分析快照与组合标签，尚未统一分类标准；权重按未对账市值计算，不代表经确认的实际仓位。
            不据此推断行业景气、需求、政策或集中度结论。
          </p>
          <div style="display:grid;grid-template-columns:minmax(90px,.8fr) minmax(150px,1.5fr) minmax(150px,1.5fr) 80px;gap:12px;font-size:11px;opacity:.55;padding-bottom:6px;">
            <span>标的</span><span>分析快照行业</span><span>组合原始标签</span><span style="text-align:right;">机械权重</span>
          </div>
          {''.join(rows)}
        </section>'''

    def add_fund_flow_monitor(self) -> str:
        if not self.stocks:
            return ""
        rows = []
        inflow = outflow = missing = 0
        total = 0.0
        for s in self.stocks:
            net = s.get("main_fund_net_yuan")
            if net is None:
                missing += 1
                direction = "缺失"
                color = "#f59e0b"
            else:
                total += net
                if net > 0:
                    inflow += 1
                    direction = "单日净流入"
                    color = "#10b981"
                elif net < 0:
                    outflow += 1
                    direction = "单日净流出"
                    color = "#ef4444"
                else:
                    direction = "持平"
                    color = "#f59e0b"
            rows.append(f'''
            <div class="fund-row" style="display:grid;grid-template-columns:1.2fr .8fr 1fr 1fr;gap:10px;align-items:center;">
              <div><strong>{_esc(s["name"])}</strong><div style="font-size:11px;opacity:.55;">{_esc(s["code"])}</div></div>
              <div style="text-align:center;">{_pct(s["today_change"] * 100)}</div>
              <div style="text-align:center;font-weight:700;color:{color};">{_fund(net)}</div>
              <div style="text-align:center;font-size:12px;color:{color};">{direction}</div>
            </div>''')
        return f'''
        <section class="card-glass p-6 mb-6">
          <h2 class="section-title"><span>💰</span>当日主力资金监控</h2>
          <div style="display:grid;grid-template-columns:1.2fr .8fr 1fr 1fr;gap:10px;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.16);font-size:12px;font-weight:700;opacity:.7;">
            <span>标的</span><span style="text-align:center;">今日涨跌</span><span style="text-align:center;">当日主力净额</span><span style="text-align:center;">口径</span>
          </div>
          {''.join(rows)}
          <div style="background:rgba(255,255,255,.06);border-radius:12px;padding:15px;margin-top:18px;font-size:13px;line-height:1.8;">
            <strong>单日汇总：</strong>7只中 {inflow} 只净流入、{outflow} 只净流出、{missing} 只缺失；当日主力净额机械合计约 {_fund(total)}。
            合计仅覆盖本页标的和当前资金口径，不代表整个板块。<br>
            <span style="opacity:.68;">{_esc(NO_NORTHBOUND_NOTE)} 来源：{_esc(self.stocks[0].get("main_fund_source") if self.stocks else "组合资金快照")}；日期：{_esc(self.portfolio.get("data_date", ""))}。</span>
          </div>
        </section>'''

    def _lessons_section(self) -> str:
        # Historical lessons can reintroduce stale stop prices and commands.
        return ""
