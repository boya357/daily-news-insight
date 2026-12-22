#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""盘前日报内容级校验：日期、7只持仓、行情缺口、模板假新闻/假催化、新闻溯源。"""
from __future__ import annotations

import hashlib
import html
import re
from datetime import datetime
from typing import Any

from .market_data import EXPECTED_HOLDINGS, finite_number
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
    if target not in generator.subtitle or "核验修正版" not in generator.subtitle:
        errors.append("报告副标题缺少目标日期或核验修正版标识")

    sections = section_map(generator)
    required_sections = ["隔夜全球市场", "市场总览", "重要新闻汇总", "今日重大催化剂", "持仓跟踪", "🎯 今日作战计划"]
    for title in required_sections:
        if title not in sections:
            errors.append(f"缺少必要章节: {title}")
    if "韭研公社热门话题" in sections:
        errors.append("仍包含无真实来源的韭研模拟热门榜")
    if "近期催化：" in sections.get("核心题材动态", ""):
        errors.append("题材动态仍含无逐条来源的近期催化事实句")

    holdings_text = strip_tags(sections.get("持仓跟踪", "") + sections.get("🎯 今日作战计划", ""))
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

    catalyst_text = strip_tags(sections.get("今日重大催化剂", ""))
    if "美联储公布利率决议" in catalyst_text:
        errors.append("催化剂仍含固定美联储利率决议示例")
    if not re.search(r"催化剂暂缺|来源：", catalyst_text):
        errors.append("催化剂既无真实来源也无暂缺说明")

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

    md = audit.get("market_data", {})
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
    return errors


def finalize_html(html_text: str, target_date: str) -> tuple[str, str, list[str]]:
    errors: list[str] = []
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
    digest = hashlib.sha256(html_text.encode("utf-8")).hexdigest()
    marker = f"<!-- integrity-verified:{target_date}:{digest} -->"
    if "</head>" in html_text:
        html_text = html_text.replace("</head>", marker + "</head>", 1)
    else:
        errors.append("HTML缺少</head>，无法写入完整性指纹")
    return html_text, digest, errors


def verify_online(html_text: str, target_date: str, digest: str) -> list[str]:
    errors: list[str] = []
    marker = f"integrity-verified:{target_date}:{digest}"
    if marker not in html_text:
        errors.append("线上HTML未找到本次修正版完整性指纹（可能尚未部署或命中旧缓存）")
    text = strip_tags(html_text)
    if target_date not in text:
        errors.append("线上页面缺少目标日期")
    for name in EXPECTED_HOLDINGS:
        variants = {name, name.replace("*", "")}
        if not any(v in text for v in variants):
            errors.append(f"线上页面缺少持仓: {name}")
    for phrase in BANNED_PHRASES:
        if phrase in text:
            errors.append(f"线上页面仍含模板假内容: {phrase}")
    if "盘前数据核验修正版" not in text:
        errors.append("线上页面缺少修正版标识")
    return errors
