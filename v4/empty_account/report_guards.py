"""空仓账户的只读判定与 V3 报告生成器运行时保护。

不修改 v3/ 生产文件：新报告可显式使用本模块提供的子类。
历史报告日期早于空仓生效日时，不抑制传入的历史持仓。
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EMPTY_AS_OF_FALLBACK = "2026-12-28"


def _read_json(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _normalize_day(value: Any) -> str:
    if value is None:
        return ""
    text = str(value).strip()
    if not text:
        return ""
    match = re.search(r"(20\d{2})\D{0,3}(\d{1,2})\D{0,3}(\d{1,2})", text)
    if not match:
        return ""
    year, month, day = (int(part) for part in match.groups())
    try:
        return date(year, month, day).isoformat()
    except ValueError:
        return ""


def empty_account_as_of(project_root: Path | str | None = None) -> str:
    """返回显式空仓的最早生效日；未声明空仓时返回空字符串。"""
    root = Path(project_root) if project_root else PROJECT_ROOT
    account_state = _read_json(root / "data" / "account_state.json")
    portfolio = _read_json(root / "data" / "portfolio.json")
    candidates: list[str] = []
    for payload in (
        account_state,
        portfolio,
        portfolio.get("portfolio") if isinstance(portfolio.get("portfolio"), dict) else {},
        portfolio.get("summary") if isinstance(portfolio.get("summary"), dict) else {},
    ):
        if not isinstance(payload, dict):
            continue
        explicitly_empty = (
            payload.get("state") == "empty"
            or payload.get("status") == "empty"
            or payload.get("is_empty") is True
        )
        if not explicitly_empty:
            continue
        as_of = _normalize_day(
            payload.get("as_of_date")
            or payload.get("empty_as_of")
            or payload.get("confirmed_at")
            or payload.get("data_date")
            or payload.get("update_time")
        )
        candidates.append(as_of or EMPTY_AS_OF_FALLBACK)
    return min(candidates) if candidates else ""


def is_empty_account(
    report_date: Any = None,
    project_root: Path | str | None = None,
) -> bool:
    """报告日期处于空仓生效日及以后时返回 True。

    report_date 无法解析时按当前显式状态处理，避免误输出旧持仓。
    """
    as_of = empty_account_as_of(project_root)
    if not as_of:
        return False
    target_day = _normalize_day(report_date)
    if not target_day:
        return True
    return as_of <= target_day


def get_position_info_safe() -> dict[str, Any]:
    """替代 V3 的满仓/现金0假设；未知账户值保持 None。"""
    return {
        "total": None,
        "cash": None,
        "risk_level": "不适用（当前空仓）",
        "is_empty": True,
        "health_score": None,
        "performance_applicable": False,
        "note": "当前无未平仓证券；现金、总资产和已实现盈亏待券商对账。",
    }


def install_data_loader_guard() -> None:
    """运行时修正 get_position_info，不写入 v3 文件。

    仅在显式空仓时替换；非空仓仍调用原函数，保持既有行为。
    """
    v3_root = str(PROJECT_ROOT / "v3")
    if v3_root not in sys.path:
        sys.path.insert(0, v3_root)
    import importlib

    module_names = ["utils.data_loader"]
    if (PROJECT_ROOT / "v3" / "__init__.py").exists():
        module_names.append("v3.utils.data_loader")

    for module_name in module_names:
        try:
            data_loader = importlib.import_module(module_name)
        except ModuleNotFoundError:
            continue
        if getattr(data_loader, "_v4_empty_account_guard_installed", False):
            continue
        original = data_loader.get_position_info

        def guarded_get_position_info(_original=original):
            if is_empty_account():
                return get_position_info_safe()
            return _original()

        data_loader.get_position_info = guarded_get_position_info
        data_loader._v4_original_get_position_info = original  # type: ignore[attr-defined]
        data_loader._v4_empty_account_guard_installed = True  # type: ignore[attr-defined]


class _AccountAwareMixin:
    def _v4_should_hide_holdings(self) -> bool:
        return is_empty_account(getattr(self, "date_str", None))

    def add_holdings_tracking(self, holdings: list) -> None:
        if self._v4_should_hide_holdings():
            return None
        return super().add_holdings_tracking(holdings)  # type: ignore[misc]

    def add_holdings_from_data_layer(self) -> None:
        if self._v4_should_hide_holdings():
            return None
        return super().add_holdings_from_data_layer()  # type: ignore[misc]


def _load_v3_generators() -> tuple[type, type]:
    v3_root = str(PROJECT_ROOT / "v3")
    if v3_root not in sys.path:
        sys.path.insert(0, v3_root)
    from generators.intraday import IntradayGenerator  # type: ignore
    from generators.aftermarket import AftermarketGenerator  # type: ignore
    return IntradayGenerator, AftermarketGenerator


_IntradayGenerator, _AftermarketGenerator = _load_v3_generators()


class AccountAwareIntradayGenerator(_AccountAwareMixin, _IntradayGenerator):
    """空仓时不创建持仓卡片；历史日期保留原生成器行为。"""

    def __init__(self, *args, **kwargs):
        install_data_loader_guard()
        super().__init__(*args, **kwargs)


class AccountAwareAftermarketGenerator(_AccountAwareMixin, _AftermarketGenerator):
    """空仓时不创建持仓卡片；历史日期保留原生成器行为。"""

    def __init__(self, *args, **kwargs):
        install_data_loader_guard()
        super().__init__(*args, **kwargs)
