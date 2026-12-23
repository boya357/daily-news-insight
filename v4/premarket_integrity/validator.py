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
    # 命令式交易指令检查
    for phrase in BANNED_TRADING_COMMANDS:
        if phrase in all_text:
            errors.append(f"发现命令式交易指令（成本/仓位未与券商核对）: {phrase}")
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
    if "盘前数据核验修正版" not in text:
        errors.append("线上页面缺少修正版标识")
    return errors
