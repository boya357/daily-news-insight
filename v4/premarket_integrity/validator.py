#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""盘前日报内容级校验：日期、账户状态、行情缺口、模板假新闻/假催化、新闻溯源。

空仓生效日之后不再要求旧7只持仓出现，改为校验空仓声明与禁用持仓诊断。
"""
from __future__ import annotations

import hashlib
import html
import re
from datetime import datetime
from typing import Any

from .market_data import EXPECTED_HOLDINGS, finite_number
from v4.empty_account import is_empty_account
from .news_collector import BANNED_NEWS

BANNED_PHRASES = sorted(BANNED_NEWS | {
    "美联储公布利率决议",
    "联邦公开市场委员会(FOMC)利率决议",
    "美国10月CPI数据公布",
    "中国11月CPI/PPI数据",
    "12月LPR报价公布",
    "12月政治局会议",
    "模拟韭研公社热门话题",
    "12.5万",
    "10.2万",
})

# 命令式交易指令短语：成本/仓位未与券商核对，不得生成自动买卖或调仓指令。
BANNED_TRADING_COMMANDS = [
    "高开3%以上不追",
    "仓位不超7成",
    "先核对券商真实成本与最新公告；高开不追",
    "严格执行个股止损纪律",
]


def strip_tags(value: str) -> str:
    value = re.sub(r"<script.*?</script>", " ", value, flags=re.S | re.I)
    value = re.sub(r"<style.*?</style>", " ", value, flags=re.S | re.I)
    value = re.sub(r"<[^>]+>", "\n", value)
    value = html.unescape(value)
    return re.sub(r"\s+", " ", value)


def section_map(generator) -> dict[str, str]:
    return {section["title"]: section["content"] for section in generator._sections}


def validate_sections(generator, audit: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    target = audit["target_date"]
    if generator.date_str != target:
        errors.append(f"生成器日期错误: {generator.date_str} != {target}")
    revision_markers = ("核验修正版", "09:15盘前信息＋09:30开盘验证修订版")
    if target not in generator.subtitle or not any(marker in generator.subtitle for marker in revision_markers):
        errors.append("报告副标题缺少目标日期或核验/双时点修订标识")
    if getattr(generator, "topic_review_post_cutoff", False):
        if "09:15盘前信息＋09:30开盘验证修订版" not in generator.subtitle:
            errors.append("含09:15后信息的报告未在副标题标明双时点属性")

    sections = section_map(generator)
    account_empty = bool(getattr(generator, "account_empty", False))
    holdings_title = "空仓状态与今日观察" if account_empty else "持仓跟踪"
    required_sections = ["隔夜全球市场", "市场总览", "重要新闻汇总", "今日重大催化剂", holdings_title]
    if not account_empty:
        required_sections.append("🎯 今日作战计划")
    for title in required_sections:
        if title not in sections:
            errors.append(f"缺少必要章节: {title}")
    if "韭研公社热门话题" in sections:
        errors.append("仍包含无真实来源的韭研模拟热门榜")
    if "近期催化：" in sections.get("核心题材动态", ""):
        errors.append("题材动态仍含无逐条来源的近期催化事实句")

    holdings_text = strip_tags(sections.get(holdings_title, "") + sections.get("🎯 今日作战计划", ""))
    if account_empty:
        # 空仓：不得出现旧持仓诊断/健康分/止损/个性化仓位指令；必须有空仓与待对账声明。
        if "空仓" not in holdings_text:
            errors.append("空仓报告缺少明确空仓声明")
        if "待对账" not in holdings_text and "券商" not in holdings_text:
            errors.append("空仓报告未说明实际卖出/盈亏待券商对账")
        for banned in ["健康分", "止损位", "建议仓位", "持仓盈亏"]:
            if banned in holdings_text:
                errors.append(f"空仓报告仍含持仓诊断内容: {banned}")
        for name in EXPECTED_HOLDINGS:
            variants = {name, name.replace("*", "")}
            if any(variant in holdings_text for variant in variants):
                errors.append(f"空仓报告的账户/作战章节不应出现旧持仓个股: {name}")
    else:
        for name in EXPECTED_HOLDINGS:
            variants = {name, name.replace("*", ""), name.replace("ST", "*ST")}
            if not any(variant in holdings_text for variant in variants):
                errors.append(f"持仓章节缺少: {name}")

    overview = sections.get("市场总览", "")
    overview_text = strip_tags(overview)
    market = audit.get("market", {})
    snapshot_date = market.get("snapshot_date")
    if snapshot_date and snapshot_date not in overview_text:
        errors.append("市场总览未标注实际行情快照日期")
    if "9500亿" in overview_text or "2800" in overview_text or "2100" in overview_text:
        errors.append("市场总览仍含固定成交额/涨跌家数占位")
    for name in ["上证指数", "深证成指", "创业板指", "科创50"]:
        if name not in overview_text:
            errors.append(f"市场总览缺少指数卡片: {name}")
    indices = {row.get("name"): row for row in generator.market_data.get("indices", [])}
    for name in ["上证指数", "深证成指", "创业板指", "科创50"]:
        row = indices.get(name)
        if row and finite_number(row.get("price"), positive=True) is None:
            errors.append(f"{name} 存在但价格无效")
        if not row and "暂缺" not in overview_text:
            errors.append(f"{name} 无有效行情且未明确标暂缺")

    news_html = sections.get("重要新闻汇总", "")
    news_text = strip_tags(news_html)
    selected = audit.get("news_items", [])
    for item in selected:
        if item["title"] not in news_text:
            errors.append(f"新闻未实际渲染: {item['title'][:30]}")
        if item["source"] not in news_html:
            errors.append(f"新闻缺少来源: {item['title'][:30]}")
        if item["published_at"] not in news_html:
            errors.append(f"新闻缺少发布时间: {item['title'][:30]}")
        if item["url"] not in news_html.replace("&amp;", "&"):
            errors.append(f"新闻缺少原文链接: {item['title'][:30]}")
        try:
            published = datetime.strptime(item["published_at"], "%Y-%m-%d %H:%M:%S")
            start = datetime.strptime(audit["news"]["window_start"], "%Y-%m-%d %H:%M:%S")
            end = datetime.strptime(audit["news"]["window_end"], "%Y-%m-%d %H:%M:%S")
            if not start <= published <= end:
                errors.append(f"新闻超出采集窗口: {item['title'][:30]}")
        except Exception:
            errors.append(f"新闻发布时间无法解析: {item['title'][:30]}")
    if not selected and "暂无符合筛选条件的真实新闻" not in news_text:
        errors.append("无新闻时未显示明确暂缺说明")
    if any(item.get("has_original_link") is False for item in selected):
        if "直播首页（无独立原文）" not in news_text:
            errors.append("聚合首页链接未明确标注为无独立原文")
    event_keys = [item.get("event_key") for item in selected if item.get("event_key")]
    duplicated_events = sorted({key for key in event_keys if event_keys.count(key) > 1})
    if duplicated_events:
        errors.append(f"同事件新闻重复占位: {duplicated_events[:5]}")
    for item in selected:
        note = str(item.get("editorial_note") or "")
        if note and note[:36] not in news_text:
            errors.append(f"新闻口径/反证说明未实际渲染: {item.get('id', '')}")
        context_url = str(item.get("context_url") or "")
        if context_url and context_url not in news_html.replace("&amp;", "&"):
            errors.append(f"新闻补充来源链接未实际渲染: {item.get('id', '')}")
    if target == "2026-12-28":
        ids = {str(item.get("id")) for item in selected}
        for bad_id in ("5302509", "5304555", "5302102", "5304328", "5302795", "5302099", "5303453"):
            if bad_id in ids:
                errors.append(f"12/28禁用低价值/错误新闻仍入选: {bad_id}")
        for required_id in ("5304990", "5304892", "5304838", "5305247", "5304808"):
            if required_id not in ids:
                errors.append(f"12/28重要漏选新闻未补入: {required_id}")
        if len([item for item in selected if "HBM4E" in str(item.get("title", "")) + str(item.get("summary", ""))]) > 1:
            errors.append("HBM4E同事件新闻重复")

    catalyst_text = strip_tags(sections.get("今日重大催化剂", ""))
    if "美联储公布利率决议" in catalyst_text:
        errors.append("催化剂仍含固定美联储利率决议示例")
    if not re.search(r"催化剂暂缺|来源：|媒体日程线索", catalyst_text):
        errors.append("催化剂既无真实来源也无暂缺说明")
    if "未获得可核验的未来48小时财经日历" in catalyst_text:
        errors.append("把未建立完整核验表误写成没有可核验日历/重大催化剂")
    if "尚未建立可逐条回溯官方日历" not in catalyst_text and "尚未逐条回到" not in catalyst_text:
        errors.append("财经日历未说明官方逐条核验缺口，或表述过强")
    if target == "2026-12-28":
        if "今日重大催化剂暂缺" in catalyst_text:
            errors.append("把官方日历未逐条核验误写成今日重大催化剂暂缺")
        calendar_news = next(
            (item for item in generator.news_selected if "重要财经信息提醒" in str(item.get("title", ""))),
            None,
        )
        if calendar_news:
            if "媒体日程线索" not in catalyst_text:
                errors.append("已选入媒体财经日程，但催化剂章节未展示日程线索")
            calendar_url = str(calendar_news.get("url") or "")
            if calendar_url.startswith(("https://", "http://")) and calendar_url not in sections.get("今日重大催化剂", ""):
                errors.append("财经日程线索缺少可追溯快讯链接")
        if any("外盘顶层时间" in str(item) for item in audit.get("missing", [])):
            errors.append("把外盘缓存日期说明误列为缺失数据项")

    # 外盘映射缺失时，父类会把空样本均值算成 0 并给 B 级，必须拦截。
    tech_rows = [
        row for row in (generator.global_data.get("tech_stocks") or [])
        if finite_number(row.get("change_pct")) is not None
        and finite_number(row.get("price"), positive=True) is not None
    ]
    battle_html = sections.get("🎯 今日作战计划", "")
    battle_text = strip_tags(battle_html)
    if not tech_rows:
        for phrase in ["美股映射+0.0%", "美股映射-0.0%", "美股映射板块均涨+0.0%", "美股映射板块均涨-0.0%"]:
            if phrase in battle_text:
                errors.append(f"无有效美股样本却以0%生成映射评级: {phrase}")
        if "美股映射暂缺" not in battle_text:
            errors.append("无有效美股样本时核心主线映射未标暂缺")
        if "外盘传导判断暂缺" not in battle_text:
            errors.append("无有效外盘样本时传导结论未标暂缺")
    if re.search(r"半日成交<\d", battle_html):
        errors.append("作战计划触发条件含未转义的“<数字”，浏览器会吞掉后续文字")

    topic_review = getattr(generator, "topic_review", None)
    if topic_review:
        topic_text = strip_tags(sections.get("核心题材动态", ""))
        if "不是收盘定量评级" not in topic_text:
            errors.append("题材复核缺少“不是收盘定量评级”的边界声明")
        for topic in topic_review.get("topics", []):
            name = str(topic.get("name", ""))
            if name and name not in topic_text:
                errors.append(f"题材复核条目未实际渲染: {name}")
        if re.search(r"S级\s*\d{2,3}(?:\.\d+)?", topic_text):
            errors.append("题材复核仍展示旧S级精确分数")
        if getattr(generator, "topic_review_post_cutoff", False) and "09:15后竞价/开盘补充" not in topic_text:
            errors.append("含09:15后信息的题材复核未标明事后补充属性")
    elif target >= "2026-12-28":
        topic_text = strip_tags(sections.get("核心题材动态", ""))
        if "不沿用旧 topics.json" not in topic_text:
            errors.append("无合格题材复核时回退或未明确停用旧题材评分")

    global_html = sections.get("隔夜全球市场", "")
    global_text = strip_tags(global_html)
    if "外盘缓存日期" in global_text or "上周五收盘即最新可用" in global_text:
        errors.append("仍把外盘缓存采集时间误写成交易日")
    if getattr(generator, "topic_review_post_cutoff", False):
        for token in ("双时点修订", "09:25集合竞价", "09:30开盘事实", "不属于08:00自动盘前任务当时已知内容"):
            if token not in global_text:
                errors.append(f"页首/全球市场顶部缺少双时点警示: {token}")
    if target == "2026-12-28":
        numeric_global = global_text.replace(",", "")
        for token in ("2026-12-24", "2026-12-25", "2026-12-23", "60245.04", "10946.32", "8382.20", "80.93", "3646.70", "1.41"):
            if token not in numeric_global:
                errors.append(f"12/28外盘核验快照缺少交易日或已核验数值: {token}")
        for token in ("2027年2月", "2027年3月"):
            # 合约月份在JSON来源名中，若模板未逐行展示则至少保留在审计数据，不强制正文堆叠。
            if token not in str(generator.global_data):
                errors.append(f"12/28商品核验快照缺少合约月份: {token}")

    md = audit.get("market_data", {})
    if md.get("turnover") and str(md["turnover"]) not in overview_text:
        errors.append(f"市场总览未展示已核验成交额: {md['turnover']}")
    for key, label in (("up_count", "上涨"), ("down_count", "下跌"), ("flat_count", "平盘")):
        if md.get(key) is not None and str(md[key]) not in overview_text:
            errors.append(f"市场总览未展示已核验{label}家数: {md[key]}")
    if md.get("gain_over_9_count") is not None:
        expected = f"{md['gain_over_9_count']}只涨幅9%以上"
        if expected not in overview_text:
            errors.append(f"市场总览未展示9%以上涨幅口径: {expected}")
        if "不是涨停/跌停家数" not in overview_text:
            errors.append("9%以上涨跌幅未明确区别于涨跌停家数")
    if target == "2026-12-28":
        compact_overview = re.sub(r"\s+", "", overview_text)
        for wrong in ("12900亿", "1821家上涨", "3679家下跌", "46家涨停", "40家跌停"):
            if wrong in compact_overview:
                errors.append(f"12/28盘前仍含已证伪的旧市场数据: {wrong}")
    if not md.get("turnover"):
        if re.search(
            r'<div class="text-lg font-bold text-white">—</div>\s*'
            r'<div class="text-xs text-white/50 mt-1">成交额',
            overview,
        ):
            errors.append("成交额缺失仍显示为“—”，应明确标暂缺")

    all_text = strip_tags(" ".join(sections.values()))
    for phrase in BANNED_PHRASES:
        if phrase in all_text:
            errors.append(f"发现已禁用模板内容: {phrase}")
    visible_sections = strip_tags(" ".join(sections.values()))
    if re.search(r"\{\{\s*[A-Za-z_][^}]*\}\}", "".join(sections.values())):
        errors.append("发现未渲染的模板变量")
    for marker in ["None", "NaN"]:
        if marker in visible_sections:
            errors.append(f"发现异常空值文本: {marker}")
    # 命令式交易指令检查
    for phrase in BANNED_TRADING_COMMANDS:
        if phrase in all_text:
            errors.append(f"发现命令式交易指令（成本/仓位未与券商核对）: {phrase}")
    return errors


def finalize_html(html_text: str, target_date: str) -> tuple[str, str, list[str]]:
    errors: list[str] = []
    if is_empty_account(target_date):
        old_codes = {
            "002837", "301217", "002409", "002789",
            "688535", "600584", "000636",
        }
        for name in EXPECTED_HOLDINGS:
            for variant in {name, name.replace("*", "")}:
                if variant and variant in html_text:
                    errors.append(f"最终HTML仍含旧持仓名称: {variant}")
        for code in old_codes:
            if code in html_text:
                errors.append(f"最终HTML仍含旧持仓代码: {code}")
        if "var HS" in html_text:
            errors.append("最终HTML仍含旧持仓高亮脚本 var HS")
    id_values = re.findall(r'\bid="([^"]+)"', html_text)
    duplicate_ids = sorted({value for value in id_values if id_values.count(value) > 1})
    if duplicate_ids:
        errors.append(f"最终HTML含重复元素ID: {duplicate_ids[:8]}")
    for phrase in BANNED_PHRASES:
        if phrase in html_text:
            errors.append(f"最终HTML仍含禁用内容: {phrase}")
    if re.search(r"\{\{\s*[A-Za-z_][^}]*\}\}", html_text):
        errors.append("最终HTML含未渲染模板变量")
    visible_html = strip_tags(html_text)
    for marker in ["None", "NaN"]:
        if marker in visible_html:
            errors.append(f"最终HTML含异常空值文本: {marker}")
    if target_date not in html_text:
        errors.append("最终HTML缺少目标日期")
    # 命令式交易指令最终检查
    for phrase in BANNED_TRADING_COMMANDS:
        if phrase in strip_tags(html_text):
            errors.append(f"最终HTML仍含命令式交易指令: {phrase}")
    # 外链 rel 属性检查：target="_blank" 必须同时有 noopener 和 noreferrer
    for match in re.finditer(r'<a\s[^>]*target="_blank"[^>]*>', html_text):
        tag = match.group(0)
        rel_match = re.search(r'rel="([^"]*)"', tag)
        rel_value = rel_match.group(1) if rel_match else ""
        if "noopener" not in rel_value or "noreferrer" not in rel_value:
            errors.append(f"外链缺少noopener/noreferrer: {tag[:80]}...")
    # 全局修复：所有 target="_blank" 外链必须同时有 noopener 和 noreferrer
    def fix_rel(match):
        tag = match.group(0)
        if 'target="_blank"' not in tag:
            return tag
        rel_match = re.search(r'rel="([^"]*)"', tag)
        if rel_match:
            rel_value = rel_match.group(1)
            attrs = set(rel_value.split())
            attrs.add("noopener")
            attrs.add("noreferrer")
            new_rel = " ".join(sorted(attrs))
            tag = tag[:rel_match.start()] + f'rel="{new_rel}"' + tag[rel_match.end():]
        else:
            # 没有 rel 属性，在 target="_blank" 后添加
            tag = tag.replace('target="_blank"', 'target="_blank" rel="noopener noreferrer"')
        return tag
    html_text = re.sub(r'<a\s[^>]*>', fix_rel, html_text)
    # 先写入完整性指纹（使用内容摘要，不含最终哈希）
    content_fingerprint = hashlib.sha256(html_text.encode("utf-8")).hexdigest()[:24]
    marker_comment = f"<!-- integrity-verified:{target_date}:{content_fingerprint} -->"
    if "</head>" in html_text:
        html_text = html_text.replace("</head>", marker_comment + "</head>", 1)
    else:
        errors.append("HTML缺少</head>，无法写入完整性指纹")
    # 最终摘要：计算包含指纹标记后的完整文件哈希，确保审计记录与实际发布字节一致
    digest = hashlib.sha256(html_text.encode("utf-8")).hexdigest()
    return html_text, digest, errors


def verify_online(html_text: str, target_date: str, digest: str) -> list[str]:
    errors: list[str] = []
    # 指纹标记只含内容摘要（24位），不依赖最终哈希（避免鸡生蛋问题）
    if not re.search(rf"integrity-verified:{re.escape(target_date)}:[a-f0-9]{{24}}", html_text):
        errors.append("线上HTML未找到本次修正版完整性指纹（可能尚未部署或命中旧缓存）")
    # 验证线上文件的实际SHA256与审计记录一致
    online_digest = hashlib.sha256(html_text.encode("utf-8")).hexdigest()
    if online_digest != digest:
        errors.append(f"线上文件SHA256不匹配：预期{digest[:12]}，实际{online_digest[:12]}")
    text = strip_tags(html_text)
    if target_date not in text:
        errors.append("线上页面缺少目标日期")
    from v4.empty_account import is_empty_account
    if is_empty_account(target_date):
        if "空仓" not in text:
            errors.append("线上页面缺少空仓状态声明")
        for name in EXPECTED_HOLDINGS:
            variants = {name, name.replace("*", "")}
            if any(v in text for v in variants):
                errors.append(f"空仓报告线上页面不应出现旧持仓个股: {name}")
    else:
        for name in EXPECTED_HOLDINGS:
            variants = {name, name.replace("*", "")}
            if not any(v in text for v in variants):
                errors.append(f"线上页面缺少持仓: {name}")
    for phrase in BANNED_PHRASES:
        if phrase in text:
            errors.append(f"线上页面仍含模板假内容: {phrase}")
    for phrase in BANNED_TRADING_COMMANDS:
        if phrase in text:
            errors.append(f"线上页面仍含命令式交易指令: {phrase}")
    if "盘前数据核验修正版" not in text and "09:15盘前信息＋09:30开盘验证修订版" not in text:
        errors.append("线上页面缺少修正版或双时点修订标识")
    return errors
