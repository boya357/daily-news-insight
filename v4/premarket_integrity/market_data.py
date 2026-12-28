#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""盘前行情/持仓/外盘的真实性校验与选择。

原则：只采用带数值的历史收盘快照或当前外盘缓存；识别旧脚本固定占位。
任何无法验证的字段返回 None，由报告层明确标注“暂缺”，绝不回填默认值。
"""
from __future__ import annotations

import json
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from typing import Any

import requests

EXPECTED_INDICES = ["上证指数", "深证成指", "创业板指", "科创50"]
EXPECTED_HOLDINGS = ["英维克", "铜冠铜箔", "雅克科技", "*ST建艺", "华海诚科", "长电科技", "风华高科"]
FAKE_TURNOVER = {"9500", "9500.0", "9500亿", "9500.0亿"}
FAKE_UP_DOWN = (2800, 2100)
FAKE_LIMITS = (60, 10)


def load_json(path: Path, default: Any = None) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def finite_number(value: Any, *, positive: bool = False) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        number = float(str(value).replace("%", "").replace(",", "").replace("亿元", "").replace("亿", ""))
    except (TypeError, ValueError):
        return None
    if number != number or number in (float("inf"), float("-inf")):
        return None
    if positive and number <= 0:
        return None
    return number


def _valid_index(item: dict[str, Any]) -> dict[str, Any] | None:
    price = finite_number(item.get("price"), positive=True)
    if price is None:
        return None
    result = dict(item)
    result["price"] = price
    pct = finite_number(item.get("change_pct"))
    change = finite_number(item.get("change"))
    if pct is None:
        result["change_pct"] = None
    else:
        # 历史快照用小数比例（-0.0017），腾讯/外盘用百分数；统一成百分数。
        if pct is not None and abs(pct) <= 0.3 and price > 100:
            pct *= 100
        result["change_pct"] = pct
    result["change"] = change
    return result


def _looks_placeholder_breadth(md: dict[str, Any]) -> bool:
    turnover = str(md.get("turnover", "")).strip()
    up = finite_number(md.get("up_count"))
    down = finite_number(md.get("down_count"))
    limit_up = finite_number(md.get("limit_up"))
    limit_down = finite_number(md.get("limit_down"))
    fake_turnover = turnover in FAKE_TURNOVER or finite_number(turnover) == 9500
    return (
        fake_turnover
        and (up, down) == FAKE_UP_DOWN
        and (limit_up, limit_down) == FAKE_LIMITS
        and "source" not in md
    )


def _clean_market_data(md: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(md, dict) or _looks_placeholder_breadth(md):
        return {}
    result: dict[str, Any] = {}
    turnover = md.get("turnover")
    if finite_number(turnover, positive=True) is not None:
        result["turnover"] = turnover
    for key in ("up_count", "down_count", "flat_count"):
        if finite_number(md.get(key)) is not None and finite_number(md.get(key)) >= 0:
            result[key] = md[key]
    for target, aliases in {
        "limit_up": ("limit_up", "limit_up_count"),
        "limit_down": ("limit_down", "limit_down_count"),
    }.items():
        for alias in aliases:
            if finite_number(md.get(alias)) is not None and finite_number(md.get(alias)) >= 0:
                result[target] = md[alias]
                result[alias] = md[alias]
                break
    if md.get("source"):
        result["source"] = str(md["source"])
    for key in (
        "turnover_exact_yi", "gain_over_9_count", "drop_over_9_count",
        "turnover_scope", "breadth_scope", "price_move_scope",
        "limit_count_note", "limit_display_note", "source_details",
        "index_note", "turnover_scope_note",
    ):
        if md.get(key) is not None:
            result[key] = md[key]
    return result


def _clean_sectors(items: Any) -> list[dict[str, Any]]:
    if not isinstance(items, list):
        return []
    fake_names = {"半导体", "人工智能", "新能源", "医药生物", "消费电子"}
    names = {str(item.get("name", "")) for item in items if isinstance(item, dict)}
    if names == fake_names:
        return []
    result = []
    for item in items[:8]:
        if not isinstance(item, dict) or not item.get("name"):
            continue
        pct = finite_number(item.get("change_pct"))
        if pct is None:
            continue
        row = dict(item)
        row["change_pct"] = pct
        row["leader"] = str(row.get("leader") or "暂缺")
        row["reason"] = str(row.get("reason") or "").strip() or "来源未提供该板块驱动解读，原因暂缺；不补写叙事。"
        result.append(row)
    return result


def _quote_fallback() -> tuple[list[dict[str, Any]], str | None, list[str]]:
    """仅用于历史快照完全缺失时。盘前若只有现价，涨跌字段留空。"""
    codes = ["sh000001", "sz399001", "sz399006", "sh000688"]
    names = ["上证指数", "深证成指", "创业板指", "科创50"]
    url = "https://qt.gtimg.cn/q=" + ",".join(codes)
    errors: list[str] = []
    try:
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://gu.qq.com/"}, timeout=12)
        resp.raise_for_status()
        text = resp.content.decode("gbk", "ignore")
    except Exception as exc:  # noqa: BLE001
        return [], None, [f"腾讯行情获取失败: {type(exc).__name__}"]
    result = []
    quote_date = None
    for line, expected_name in zip(text.strip().split(";"), names):
        if "~" not in line:
            continue
        parts = line.split("~")
        if len(parts) < 33 or parts[1] != expected_name:
            continue
        price = finite_number(parts[3], positive=True)
        if price is None:
            continue
        timestamp = parts[30] if len(parts) > 30 else ""
        if len(timestamp) >= 8 and timestamp[:8].isdigit():
            quote_date = f"{timestamp[:4]}-{timestamp[4:6]}-{timestamp[6:8]}"
        result.append({
            "name": expected_name,
            "code": codes[len(result)],
            "price": price,
            "change": None,
            "change_pct": None,
        })
    if len(result) != 4:
        errors.append("腾讯行情字段不完整，缺失指数不补零")
    return result, quote_date, errors


def select_market_snapshot(project_dir: Path, target_dt: datetime) -> tuple[dict[str, Any], dict[str, Any]]:
    """选择目标日之前最近的可信收盘快照，绝不使用目标日盘中数据。"""
    history_dir = project_dir / "data" / "history" / "market"
    candidates: list[tuple[str, Path]] = []
    if history_dir.exists():
        for path in history_dir.glob("*.json"):
            try:
                day = datetime.strptime(path.stem, "%Y-%m-%d")
            except ValueError:
                continue
            if day.date() < target_dt.date():
                candidates.append((path.stem, path))
    candidates.sort(reverse=True)

    diagnostics: dict[str, Any] = {
        "source": None,
        "snapshot_date": None,
        "turnover_source": None,
        "missing": [],
        "warnings": [],
        "fallback_quote": False,
    }

    for day, path in candidates[:20]:
        raw = load_json(path, {})
        if not isinstance(raw, dict):
            continue
        indices = [row for item in raw.get("indices", []) if (row := _valid_index(item))]
        valid_names = {row["name"] for row in indices}
        if not any(name in valid_names for name in EXPECTED_INDICES):
            continue
        md = _clean_market_data(raw.get("market_data", {}))
        # 只有指数全零、宽度也是固定假值的快照不可用；继续向前找。
        if not indices and not md:
            continue
        sectors_hot = _clean_sectors(raw.get("sectors_hot", []))
        sectors_cold = _clean_sectors(raw.get("sectors_cold", []))
        sentiment = raw.get("sentiment") if isinstance(raw.get("sentiment"), dict) else {}
        result = {
            "indices": indices,
            "market_data": md,
            "sectors_hot": sectors_hot,
            "sectors_cold": sectors_cold,
            "sentiment": sentiment,
        }
        for key in ("verified_sector_narrative", "data_date", "as_of", "provenance"):
            if raw.get(key) is not None:
                result[key] = raw[key]
        diagnostics.update({
            "source": f"data/history/market/{day}.json",
            "snapshot_date": day,
            "turnover_source": md.get("source"),
        })
        diagnostics["warnings"].append(f"A股采用 {day} 收盘数据（盘前报告口径）")
        return result, diagnostics

    indices, quote_date, errors = _quote_fallback()
    diagnostics["warnings"].extend(errors)
    diagnostics["fallback_quote"] = True
    diagnostics["snapshot_date"] = quote_date
    if indices:
        diagnostics["source"] = "腾讯行情（仅现价，涨跌暂缺）"
        diagnostics["warnings"].append("未找到可信历史快照；仅展示行情现价，涨跌/成交额/家数暂缺")
    result = {"indices": indices, "market_data": {}, "sectors_hot": [], "sectors_cold": [], "sentiment": {}}
    return result, diagnostics


def select_portfolio(project_dir: Path, target_dt: datetime) -> tuple[list[dict[str, Any]], str | None, list[str]]:
    history_dir = project_dir / "data" / "history" / "portfolio"
    candidates: list[tuple[str, Path]] = []
    if history_dir.exists():
        for path in history_dir.glob("*.json"):
            try:
                day = datetime.strptime(path.stem, "%Y-%m-%d")
            except ValueError:
                continue
            if day.date() < target_dt.date():
                candidates.append((path.stem, path))
    candidates.sort(reverse=True)
    warnings: list[str] = []

    # An explicitly confirmed empty account must short-circuit history lookup;
    # otherwise the legacy seven names would be resurrected from daily snapshots.
    raw = load_json(project_dir / "data" / "portfolio.json", {})
    account_state = load_json(project_dir / "data" / "account_state.json", {})
    empty_as_of = ""
    for payload in (account_state, raw, raw.get("portfolio", {}) if isinstance(raw, dict) else {}):
        if not isinstance(payload, dict):
            continue
        explicitly_empty = payload.get("state") == "empty" or payload.get("is_empty") is True
        if not explicitly_empty:
            continue
        as_of = str(payload.get("as_of_date") or payload.get("data_date") or "")
        if not as_of:
            as_of = "2026-12-28"
        empty_as_of = max(empty_as_of, as_of)
    target_day = target_dt.strftime("%Y-%m-%d")
    if empty_as_of and empty_as_of <= target_day:
        return [], empty_as_of, warnings

    for day, path in candidates[:15]:
        raw = load_json(path, {})
        stocks = raw.get("stocks", []) if isinstance(raw, dict) else []
        names = {str(s.get("name", "")) for s in stocks if isinstance(s, dict)}
        if all(name in names for name in EXPECTED_HOLDINGS):
            cleaned = _clean_portfolio_stocks(stocks)
            return cleaned, day, warnings
    stocks = raw.get("stocks", []) if isinstance(raw, dict) else []
    names = {str(s.get("name", "")) for s in stocks if isinstance(s, dict)}
    if all(name in names for name in EXPECTED_HOLDINGS):
        data_date = raw.get("portfolio", {}).get("data_date")
        expected_date = (target_dt - __import__("datetime").timedelta(days=1)).strftime("%Y-%m-%d")
        if data_date and data_date < expected_date:
            warnings.append(f"使用当前 portfolio.json，但其数据日期为 {data_date}，持仓成本/价格可能滞后")
        return _clean_portfolio_stocks(stocks), data_date, warnings
    # 最后仍返回已有持仓，由校验明确报缺失，而不是捏造。
    warnings.append("持仓快照不完整")
    return _clean_portfolio_stocks(stocks), None, warnings


def _clean_portfolio_stocks(stocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for original in stocks:
        if not isinstance(original, dict) or not original.get("name"):
            continue
        stock = deepcopy(original)
        price = finite_number(stock.get("current_price"), positive=True)
        if price is None:
            stock["current_price"] = 0
            stock["_price_missing"] = True
        else:
            stock["current_price"] = price
        pct = finite_number(stock.get("today_change"))
        stock["today_change"] = pct if pct is not None else 0
        stock["_change_missing"] = pct is None
        stock["risk_level"] = "风险模型待校准（非实时止损判断）"
        stock["risk_progress"] = 50
        # 旧 advice 可能是字符串/过期操作建议；没有当日结构化建议时不渲染。
        advice = stock.get("advice")
        if not isinstance(advice, dict):
            stock["advice"] = {}
        else:
            stock["advice"] = deepcopy(advice)
        result.append(stock)
    return result


def clean_global_market(raw: dict[str, Any] | None, target_day: str) -> tuple[dict[str, Any], list[str]]:
    """只保留有效外盘数据，避免旧日期/零值被当成行情。

    顶层 update_time 只表示缓存采集时间，不能冒充各市场交易日。
    对未逐项核验的普通缓存，仍用顶层日期做新鲜度门禁；对已逐项
    交叉核验并带 session_date/source 的快照，允许各行采用各自最近收盘日。
    """
    if not isinstance(raw, dict):
        raw = {}
    data = deepcopy(raw)
    actual_date = str(data.get("date") or data.get("update_time") or "")[:10]
    warnings: list[str] = []

    def _parse_day(value: str):
        try:
            return datetime.strptime(value[:10], "%Y-%m-%d").date()
        except (ValueError, TypeError):
            return None

    target_d = _parse_day(target_day)
    actual_d = _parse_day(actual_date)
    verified_snapshot = str(data.get("verification_status", "")) == "cross_checked_public_sources"
    acceptable = False
    if target_d and actual_d:
        delta = (target_d - actual_d).days
        if delta == 0:
            acceptable = True
        elif 1 <= delta <= 3 and target_d.weekday() == 0:
            # 周一盘前可使用上周五至周末采集的缓存；具体交易日必须逐项披露。
            acceptable = True
        elif delta == 1 and target_d.weekday() != 0:
            # 周二至周五盘前：前一日晚间美股收盘。
            acceptable = True

    if not acceptable and not verified_snapshot:
        warnings.append(f"外盘缓存采集时间为 {actual_date or '未知'}，与目标日 {target_day} 不匹配或过旧，全部标暂缺")
        data = {"indices": [], "commodities": {}, "us_summary": {}}
    elif not acceptable and verified_snapshot:
        warnings.append("外盘顶层采集时间较旧，但本快照已逐项核验 session_date 与公开来源，按各市场最近收盘日保留")
    indices = []
    for item in data.get("indices", []) or []:
        if not isinstance(item, dict):
            continue
        price = finite_number(item.get("price"), positive=True)
        pct = finite_number(item.get("change_pct"))
        change = finite_number(item.get("change"))
        open_price = finite_number(item.get("open"))
        if price is None:
            continue
        # 外盘缓存中 open=0、change=0、pct=0 是采集失败占位，不展示为“持平”。
        if pct == 0 and change in (None, 0) and not open_price:
            continue
        row = dict(item)
        row["price"] = price
        row["change_pct"] = pct if pct is not None else 0
        row["up"] = row["change_pct"] >= 0
        indices.append(row)
    data["indices"] = indices
    valid_by_name = {row.get("name"): row for row in indices}
    old_summary = data.get("summary") if isinstance(data.get("summary"), dict) else {}
    summary = {}
    for group, region in (("us_market", "美股"), ("europe_market", "欧洲"), ("asia_market", "亚太")):
        rows = []
        for item in old_summary.get(group, []) or []:
            if isinstance(item, dict) and item.get("name") in valid_by_name:
                rows.append(valid_by_name[item["name"]])
        if not rows:
            rows = [row for row in indices if row.get("region") == region]
        summary[group] = rows
    data["summary"] = summary
    # 只保留可核验的美股科技股；韩国盘中快照不混入隔夜外盘结论。
    for key in ("tech_stocks",):
        rows = []
        for item in data.get(key, []) or []:
            if isinstance(item, dict) and finite_number(item.get("price"), positive=True) is not None:
                row = dict(item)
                row["change_pct"] = finite_number(item.get("change_pct")) or 0
                row["up"] = row["change_pct"] >= 0
                rows.append(row)
        data[key] = rows
    data["korea_market"] = []
    commodities = data.get("commodities") if isinstance(data.get("commodities"), dict) else {}
    clean_commodities: dict[str, Any] = {}
    for group, values in commodities.items():
        if not isinstance(values, list):
            continue
        rows = []
        for item in values:
            if not isinstance(item, dict):
                continue
            price = finite_number(item.get("price"), positive=True)
            if price is None:
                continue
            row = dict(item)
            row["price"] = price
            row["change_pct"] = finite_number(item.get("change_pct")) or 0
            rows.append(row)
        if rows:
            clean_commodities[group] = rows
    data["commodities"] = [
        row for rows in clean_commodities.values() for row in rows
    ]
    # 旧的固定偏多/偏空叙事没有逐源核验，不进入修正版。
    data["us_summary"] = {}
    return data, warnings


def missing_market_items(market: dict[str, Any], global_data: dict[str, Any]) -> list[str]:
    missing: list[str] = []
    index_names = {row.get("name") for row in market.get("indices", [])}
    for name in EXPECTED_INDICES:
        if name not in index_names:
            missing.append(f"A股 {name}")
    md = market.get("market_data", {})
    labels = [
        ("turnover", "两市成交额"), ("up_count", "上涨家数"), ("down_count", "下跌家数"),
        ("limit_up", "涨停家数"), ("limit_down", "跌停家数"),
    ]
    for key, label in labels:
        if finite_number(md.get(key), positive=(key == "turnover")) is None:
            missing.append(label)
    if not market.get("sectors_hot"):
        missing.append("强势板块及领涨股")
    if not market.get("sectors_cold"):
        missing.append("弱势板块")
    globals_names = {row.get("name") for row in global_data.get("indices", [])}
    missing_reasons = global_data.get("missing_reasons") if isinstance(global_data.get("missing_reasons"), dict) else {}
    for name in ["道琼斯", "纳斯达克", "标普500", "恒生指数", "富时100", "德国DAX", "法国CAC40", "日经225", "韩国KOSPI"]:
        if name not in globals_names and not any(name in str(n) for n in globals_names):
            item = f"全球指数 {name}"
            if missing_reasons.get(name):
                item += f"（{missing_reasons[name]}）"
            missing.append(item)
    commodity_names = []
    commodities = global_data.get("commodities", [])
    if isinstance(commodities, dict):
        commodities = [row for rows in commodities.values() for row in rows]
    for row in commodities:
        if isinstance(row, dict):
            commodity_names.append(str(row.get("name", "")))
    for name in ["WTI原油", "布伦特原油", "COMEX黄金", "LME铜"]:
        if not any(name in item for item in commodity_names):
            item = f"商品 {name}"
            if missing_reasons.get(name):
                item += f"（{missing_reasons[name]}）"
            missing.append(item)
    return missing
