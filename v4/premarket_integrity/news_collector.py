#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""盘前真实快讯采集与筛选（独立于 v3 生产代码）。

来源：新浪财经 7x24 直播公开接口。只保留时间窗口内、可回溯到直播条目的内容；
不生成、不补写任何新闻。原始条目按目标日期归档，便于复核与重跑。
"""
from __future__ import annotations

import html
import json
import re
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

FEED_URL = "https://zhibo.sina.com.cn/api/zhibo/feed"
FEED_PAGE = "https://finance.sina.com.cn/7x24/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://finance.sina.com.cn/7x24/",
}
BANNED_NEWS = {
    "国务院发布新一批稳经济政策组合拳",
    "证监会发布上市公司监管新规",
    "央行宣布下调存款准备金率0.25个百分点",
    "财政部：加大财政政策逆周期调节力度",
    "5月CPI同比上涨0.3%，PPI降幅收窄",
    "制造业PMI回升至扩张区间",
    "社会融资规模增量超预期",
    "房地产市场销售边际改善",
    "沪指放量上涨，成交额突破1.5万亿",
    "北向资金单日净买入超100亿",
    "市场情绪指数大幅回升",
    "两融余额创近3个月新高",
    "新能源汽车销量再创历史新高",
    "半导体设备国产化进程加速",
    "医药板块集采政策边际缓和",
    "消费电子行业需求复苏迹象明显",
    "贵州茅台发布年度报告，业绩稳健增长",
    "宁德时代发布新一代电池技术",
    "字节跳动拟赴港上市，估值超万亿",
    "华为发布全新旗舰手机系列",
}

CATEGORY_RULES = [
    ("政策", ["国务院", "中央政治局", "政治局会议", "央行", "中国人民银行", "证监会", "银保监", "金融监管总局",
             "财政部", "发改委", "工信部", "商务部", "科技部", "住建部", "能源局", "政策", "条例", "规划",
             "专项方案", "行动计划", "减税", "降准", "降息", "LPR", "监管", "补贴", "关税"]),
    ("宏观", ["CPI", "PPI", "PMI", "GDP", "社融", "信贷", "M2", "出口", "进口", "外贸", "固定资产投资",
             "社会消费品零售", "房地产销售", "失业率", "美联储", "非农", "通胀", "加息", "降息", "汇率",
             "人民币", "美债", "国债收益率"]),
    ("科技", ["AI", "人工智能", "大模型", "算力", "液冷", "芯片", "半导体", "光刻", "存储", "HBM", "先进封装",
             "机器人", "量子", "6G", "操作系统", "数据中心", "云计算", "CPO", "光模块", "碳化硅", "PCB",
             "MLCC", "消费电子", "华为", "英伟达", "台积电"]),
    ("行业", ["行业", "产业", "销量", "产量", "装机", "招标", "中标", "订单", "价格", "产能", "开工率",
             "库存", "新能源", "光伏", "储能", "锂电", "汽车", "医药", "白酒", "旅游", "航运", "军工",
             "低空", "商业航天", "有色", "钢铁", "煤炭", "银行", "券商", "保险", "地产"]),
    ("公司", ["公告", "业绩", "净利", "营收", "年报", "季报", "回购", "增持", "减持", "重组", "收购",
             "中标", "签约", "上市", "IPO", "停牌", "复牌", "涨停", "跌停", "股价", "公司", "集团"]),
    ("金融", ["银行", "券商", "保险", "基金", "公募", "私募", "融资", "并购", "IPO", "资本市场", "A股",
             "沪指", "深成指", "创业板", "科创50", "北向资金", "两融", "成交额"]),
    ("周期", ["原油", "WTI", "布伦特", "黄金", "白银", "铜", "铝", "锂", "稀土", "煤炭", "铁矿石",
             "螺纹钢", "天然气", "化工", "水泥", "航运", "波罗的海"]),
    ("市场", ["A股", "沪指", "深成指", "创业板", "科创50", "成交额", "上涨家数", "下跌家数", "涨停",
             "跌停", "板块", "北向资金", "两融", "两市", "收评", "午评", "早盘", "尾盘", "指数"]),
]

PRICE_ONLY_RE = re.compile(
    r"(早盘|盘中|午后|尾盘|今日|沪指|深成指|创业板指|科创50).{0,28}"
    r"(拉升|走高|走强|上涨|下跌|跳水|翻绿|涨超|跌超|涨停|跌停|飘红|震荡)"
)
SUBSTANCE_RE = re.compile(
    r"公告|业绩|净利|营收|政策|国务院|央行|证监会|财政部|发改委|工信部|商务部|规划|方案|"
    r"数据显示|公布|发布|同比|环比|中标|订单|合同|收购|重组|回购|增持|减持|技术|突破|"
    r"产能|投产|涨价|降价|关税|利率|CPI|PPI|PMI|社融|会议|协议|批准|获批"
)


def _clean_text(value: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", value or ""))
    return re.sub(r"\s+", " ", text).strip()


def _parse_time(value: str) -> datetime | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return None


def _title_and_summary(text: str) -> tuple[str, str]:
    """只拆分原文，不生成新标题或摘要。"""
    text = _clean_text(text)
    match = re.match(r"^【([^】]{4,90})】(.*)$", text)
    if match:
        title = match.group(1).strip()
        summary = match.group(2).strip()
        return title, summary
    parts = re.split(r"(?<=[。！？；])", text, maxsplit=1)
    title = parts[0].strip()
    summary = parts[1].strip() if len(parts) > 1 else ""
    if len(title) > 80:
        title = title[:77] + "…"
        summary = text
    return title, summary


def _load_archive(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return list(data.get("items", []))
        return list(data) if isinstance(data, list) else []
    except Exception:
        return []


def _save_archive(path: Path, target_date: str, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        old = _load_archive(path)
        if old == items:
            return
    payload = {
        "target_date": target_date,
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": "新浪财经7x24",
        "items": items,
    }
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def _fetch_page(page: int, page_size: int = 100) -> list[dict[str, Any]]:
    params = {
        "page": page,
        "page_size": page_size,
        "zhibo_id": 152,
        "tag_id": 0,
        "dire": "f",
        "dpc": 1,
    }
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            resp = requests.get(FEED_URL, params=params, headers=HEADERS, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            feed = data.get("result", {}).get("data", {}).get("feed", {})
            return list(feed.get("list", []) or [])
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            time.sleep(0.6 * (attempt + 1))
    raise RuntimeError(f"新浪快讯第{page}页采集失败: {type(last_error).__name__}")


def _category_for(text: str, tags: list[str], holding_names: list[str]) -> tuple[str, int]:
    scores: dict[str, int] = {}
    for category, words in CATEGORY_RULES:
        score = sum(3 for word in words if word.lower() in text.lower())
        if score:
            scores[category] = score
    holding_hit = any(name and name in text for name in holding_names)
    if holding_hit:
        scores["公司"] = scores.get("公司", 0) + 12
        scores["行业"] = scores.get("行业", 0) + 3
    tag_names = " ".join(tags)
    if "国际" in tag_names:
        scores["宏观"] = scores.get("宏观", 0) + 1
    if "公司" in tag_names:
        scores["公司"] = scores.get("公司", 0) + 2
    if "市场" in tag_names:
        scores["市场"] = scores.get("市场", 0) + 2
    if not scores:
        return "", 0
    category = max(scores, key=lambda key: scores[key])
    return category, scores[category] + (4 if holding_hit else 0)


def _dedupe_key(title: str) -> str:
    value = re.sub(r"[\s【】（）()，,。.：:；;！!？?“”\"'‘’\-—…]", "", title)
    return value[:56]


def select_news(
    raw_items: list[dict[str, Any]],
    *,
    start: datetime,
    end: datetime,
    holding_names: list[str],
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]], dict[str, int]]:
    candidates: list[dict[str, Any]] = []
    seen: set[str] = set()
    stats = {"raw": len(raw_items), "in_window": 0, "selected": 0, "duplicate": 0, "filtered": 0}

    for item in raw_items:
        created = _parse_time(item.get("create_time", ""))
        if not created or not (start <= created <= end):
            continue
        stats["in_window"] += 1
        text = _clean_text(item.get("rich_text", ""))
        if len(text) < 12:
            stats["filtered"] += 1
            continue
        title, summary = _title_and_summary(text)
        if title in BANNED_NEWS:
            stats["filtered"] += 1
            continue
        dedupe = _dedupe_key(title)
        if not dedupe or dedupe in seen:
            stats["duplicate"] += 1
            continue
        tags = [str(tag.get("name", "")) for tag in item.get("tag", []) if isinstance(tag, dict)]
        category, relevance = _category_for(text, tags, holding_names)
        holding_hit = any(name and name in text for name in holding_names)
        if not category:
            stats["filtered"] += 1
            continue
        if PRICE_ONLY_RE.search(text) and not SUBSTANCE_RE.search(text) and not holding_hit:
            stats["filtered"] += 1
            continue
        if relevance < 3 and not holding_hit:
            stats["filtered"] += 1
            continue
        url = str(item.get("docurl") or "").strip()
        if url:
            parsed = urlparse(url)
            if parsed.scheme not in ("http", "https") or not parsed.netloc:
                url = ""
        if not url:
            url = FEED_PAGE
        seen.add(dedupe)
        candidates.append({
            "id": str(item.get("id", "")),
            "title": title,
            "summary": summary,
            "source": "新浪财经7x24",
            "published_at": created.strftime("%Y-%m-%d %H:%M:%S"),
            "url": url,
            "category": category,
            "tags": tags,
            "holding_hit": holding_hit,
            "score": relevance,
        })

    candidates.sort(key=lambda n: (
        1 if n["holding_hit"] else 0,
        n["score"],
        n["published_at"],
    ), reverse=True)

    category_order = ["政策", "宏观", "市场", "行业", "公司", "科技", "金融", "周期"]
    grouped: dict[str, list[dict[str, Any]]] = {name: [] for name in category_order}
    used: set[str] = set()
    for per_category in (3, 6):
        for item in candidates:
            category = item["category"]
            if category not in grouped or item["id"] in used:
                continue
            if len(grouped[category]) >= per_category:
                continue
            if sum(len(v) for v in grouped.values()) >= 28:
                continue
            grouped[category].append(item)
            used.add(item["id"])

    for values in grouped.values():
        values.sort(key=lambda n: n["published_at"], reverse=True)
    selected = [item for name in category_order for item in grouped[name]]
    stats["selected"] = len(selected)
    return grouped, selected, stats


def collect_news(
    *,
    project_dir: Path,
    target_dt: datetime,
    snapshot_date: str | None,
    holding_names: list[str],
    allow_network: bool,
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]], dict[str, Any]]:
    """返回分类新闻、选中明细和采集元数据。失败不补造新闻。"""
    archive_path = project_dir / "data" / "premarket_news" / f"{target_dt:%Y-%m-%d}.json"
    archived = _load_archive(archive_path)
    errors: list[str] = []
    fetched_pages = 0

    if allow_network:
        monday_offset = 3 if target_dt.weekday() == 0 else 1
        fallback_start = target_dt - timedelta(days=monday_offset)
        try:
            start_hint = datetime.strptime(snapshot_date, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        except (TypeError, ValueError):
            start_hint = fallback_start.replace(hour=15, minute=0, second=0)
        merged = {str(item.get("id")): item for item in archived if item.get("id") is not None}
        for page in range(1, 26):
            try:
                batch = _fetch_page(page)
                fetched_pages += 1
            except Exception as exc:  # noqa: BLE001
                errors.append(str(exc))
                break
            if not batch:
                break
            oldest: datetime | None = None
            for item in batch:
                created = _parse_time(item.get("create_time", ""))
                if created and (oldest is None or created < oldest):
                    oldest = created
                if item.get("id") is not None:
                    merged[str(item["id"])] = item
            if oldest and oldest < start_hint:
                break
            if len(batch) < 20:
                break
        raw_items = list(merged.values())
        if raw_items:
            _save_archive(archive_path, target_dt.strftime("%Y-%m-%d"), raw_items)
    else:
        raw_items = archived

    try:
        start = datetime.strptime(snapshot_date, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
    except (TypeError, ValueError):
        days = 3 if target_dt.weekday() == 0 else 1
        start = (target_dt - timedelta(days=days)).replace(hour=15, minute=0, second=0)
    end = target_dt.replace(hour=9, minute=15, second=0)

    grouped, selected, stats = select_news(
        raw_items, start=start, end=end, holding_names=holding_names
    )
    meta = {
        "source": "新浪财经7x24",
        "archive": str(archive_path.relative_to(project_dir)),
        "window_start": start.strftime("%Y-%m-%d %H:%M:%S"),
        "window_end": end.strftime("%Y-%m-%d %H:%M:%S"),
        "fetched_pages": fetched_pages,
        "network_allowed": allow_network,
        "errors": errors,
        **stats,
    }
    return grouped, selected, meta
