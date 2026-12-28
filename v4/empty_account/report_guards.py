"""空仓账户的只读判定与 V3 报告生成器运行时保护。

不修改 v3/ 生产文件：新报告可显式使用本模块提供的子类或安装运行时守卫。
历史报告日期早于空仓生效日时，不抑制传入的历史持仓。
"""
from __future__ import annotations

import contextvars
import importlib
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EMPTY_AS_OF_FALLBACK = "2026-12-28"
_EMPTY_REPORT_DATE: contextvars.ContextVar[str] = contextvars.ContextVar(
    "v4_empty_account_report_date", default=""
)
_ACCOUNT_SECTION_RE = re.compile(
    r"持仓|账户|组合|健康分|仓位|盈亏|止损|止盈|"
    r"操作策略|操作建议|交易计划|作战计划|仓位管理"
)
_ACCOUNT_DIRECTIVE_RE = re.compile(
    r"对于持仓标的|适当加仓|可加仓|建议加仓|逢高减仓|减仓防守|"
    r"底仓|建议仓位|仓位建议|仓位控制|整体仓位|保持合理仓位|"
    r"注意控制仓位|仓位维持|仓位不超|仓位降至|止损线|止盈线|"
    r"严格执行止损纪律|最大回撤|逢低布局|低吸机会"
)
_ACCOUNT_ADVICE_RE = re.compile(
    r"持仓|加仓|减仓|止损|止盈|买入|卖出|建议仓位|健康分|"
    r"英维克|铜冠铜箔|雅克科技|建艺|华海诚科|长电科技|风华高科"
)
_LEGACY_STOCK_TERMS = (
    "英维克", "铜冠铜箔", "铜冠", "雅克科技", "雅克", "*ST建艺", "ST建艺", "建艺",
    "华海诚科", "华海", "长电科技", "长电", "风华高科", "风华",
    "002837", "301217", "002409", "002789", "688535", "600584", "000636",
)


def _legacy_stock_pattern() -> re.Pattern[str]:
    terms: set[str] = set()
    for term in _LEGACY_STOCK_TERMS:
        terms.add(re.escape(term))
        escaped = term.encode("unicode_escape").decode("ascii")
        if escaped != term:
            terms.add(re.escape(escaped))
    return re.compile("|".join(sorted(terms, key=len, reverse=True)), re.IGNORECASE)


def _sanitize_current_empty_html(html: str) -> str:
    """Remove account-centric legacy holdings without banning company news.

    Ordinary dated announcements about the same companies may remain.  The
    filter targets hidden holdings payloads, account table rows/cards, and
    stale "recent catalyst" cells that mention the former holdings.
    """
    if not html:
        return html
    pattern = _legacy_stock_pattern()

    # ProBase's hidden holdings payload is not a current-position data source.
    html = re.sub(
        r"\b(?:var|let|const)\s+HS\s*=\s*\[.*?\]\s*;",
        "var HS = [];",
        html,
        flags=re.DOTALL,
    )

    # Remove directive sentences left inside otherwise generic summary/risk
    # sections.  Only the sentence in the affected text node is removed.
    def clean_text_node(match: re.Match[str]) -> str:
        prefix, text, suffix = match.group(1), match.group(2), match.group(3)
        if not _ACCOUNT_DIRECTIVE_RE.search(text):
            return match.group(0)
        cleaned = re.sub(
            r"[^。！？；;]*(?:" + _ACCOUNT_DIRECTIVE_RE.pattern + r")[^。！？；;]*[。！？；;]?",
            "",
            text,
        )
        return prefix + cleaned + suffix

    html = re.sub(r"(>)([^<>]+)(<)", clean_text_node, html)

    if not pattern.search(html):
        return html

    holdings_payload_re = re.compile(
        r"holding_stocks|cost_price|profit_pct|buy_price|stop_loss|"
        r"quantity|shares|current_price",
        re.IGNORECASE,
    )
    account_context_re = re.compile(
        r"成本|盈亏|持仓|底仓|止损|止盈|支撑|压力|今日操作|昨收|"
        r"近期催化|健康分|仓位|profit|cost|shares|holding",
        re.IGNORECASE,
    )

    def clean_script(match: re.Match[str]) -> str:
        block = match.group(0)
        if not (pattern.search(block) and holdings_payload_re.search(block)):
            return block
        cleaned = re.sub(
            r"\b(?:var|let|const)\s+[A-Za-z_$][\w$]*\s*=\s*\[.*?\]\s*;",
            "",
            block,
            flags=re.DOTALL,
        )
        if pattern.search(cleaned) and holdings_payload_re.search(cleaned):
            return ""
        return cleaned

    html = re.sub(
        r"<script\b[^>]*>.*?</script>", clean_script, html,
        flags=re.DOTALL | re.IGNORECASE,
    )

    def drop_containing(match: re.Match[str]) -> str:
        block = match.group(0)
        if pattern.search(block) and account_context_re.search(block):
            return ""
        return block

    # Account tables: remove the whole row, including cost/P&L/action cells.
    html = re.sub(
        r"<tr\b[^>]*>.*?</tr>", drop_containing, html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    # Innermost cards/cells containing a former holding in account context.
    inner_div = re.compile(
        r"<div\b[^>]*>(?:(?!<div\b|</div>).)*</div>",
        re.DOTALL | re.IGNORECASE,
    )
    for _ in range(4):
        updated = inner_div.sub(drop_containing, html)
        if updated == html:
            break
        html = updated

    return html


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


def set_report_context(report_date: Any = None) -> str:
    """设置当前生成上下文，供无日期参数的 get_position_info 使用。"""
    normalized = _normalize_day(report_date)
    _EMPTY_REPORT_DATE.set(normalized)
    return normalized


def _object_report_date(obj: Any = None) -> Any:
    if obj is not None:
        for attr in ("date_str", "report_date", "target_date", "data_date"):
            value = getattr(obj, attr, None)
            if value:
                return value
    return _EMPTY_REPORT_DATE.get()


def _activate_report_context(obj: Any = None) -> str:
    # 没有报告日期的当前态页面不得沿用上一份历史报告的上下文。
    if obj is not None and not any(
        getattr(obj, attr, None)
        for attr in ("date_str", "report_date", "target_date", "data_date")
    ):
        return set_report_context(None)
    return set_report_context(_object_report_date(obj))


def _is_account_title(title: Any) -> bool:
    return bool(_ACCOUNT_SECTION_RE.search(str(title or "")))


def _component_title(component: Any) -> str:
    if isinstance(component, dict):
        return str(component.get("title", ""))
    return str(getattr(component, "title", "") or "")


def _historical_portfolio_snapshot(report_date: Any) -> dict[str, Any] | None:
    """读取不晚于报告日的最近组合快照，禁止用当前组合冒充历史。"""
    target = _normalize_day(report_date)
    if not target:
        return None
    folder = PROJECT_ROOT / "data" / "history" / "portfolio"
    candidates: list[tuple[str, Path]] = []
    for path in folder.glob("????-??-??.json"):
        day = _normalize_day(path.stem)
        if day and day <= target:
            candidates.append((day, path))
    if not candidates:
        return None
    day, path = max(candidates, key=lambda item: item[0])
    payload = _read_json(path)
    if not payload:
        return None
    payload["_v4_historical_snapshot"] = {
        "data_date": day,
        "source": str(path.relative_to(PROJECT_ROOT)),
        "account_reconciled": False,
    }
    return payload


def _is_pre_empty_history(report_date: Any) -> bool:
    target = _normalize_day(report_date)
    as_of = empty_account_as_of()
    return bool(target and as_of and target < as_of)


_HISTORICAL_ACCOUNT_NOTICE = (
    '<div class="mb-3 rounded-lg border border-yellow-500/25 bg-yellow-500/10 '
    'px-3 py-2 text-xs leading-relaxed text-yellow-100/80">'
    '历史组合快照仅用于当时持仓与行情复盘；成本、股数、仓位、现金及累计盈亏均未与券商对账，'
    '不构成当前持仓或交易指令。</div>'
)


def _sanitize_historical_account_html(html: str) -> str:
    """Keep historical holdings/market moves, but hide unverified account P&L."""
    if not html:
        return html
    # DailyPro cost field.
    html = re.sub(
        r'(<span\b[^>]*>\s*成本\s*[:：]\s*<span\b[^>]*>)[^<]*(</span>\s*</span>)',
        r'\1待对账\2',
        html,
        flags=re.DOTALL,
    )
    # DailyPro cumulative return in the card header.
    html = re.sub(
        r'(<div class="text-lg font-bold text-(?:red|green)-400">)\s*[+-]?[\d.]+%\s*(</div>)',
        r'\1待对账\2',
        html,
    )
    # WeeklyReviewPro prints an unrounded numeric cumulative return (without %).
    html = re.sub(
        r'(<div class="text-(?:red|green)-400 font-bold text-lg">)\s*[+-]?[\d.]+\s*(</div>)',
        r'\1待对账\2',
        html,
    )
    return _HISTORICAL_ACCOUNT_NOTICE + html


def _historical_position_info(report_date: Any) -> dict[str, Any]:
    snapshot = _historical_portfolio_snapshot(report_date)
    summary = (snapshot or {}).get("portfolio", {})
    if not isinstance(summary, dict):
        summary = {}
    score = summary.get("health_score")
    try:
        numeric_score = float(score)
    except (TypeError, ValueError):
        numeric_score = None
    if numeric_score is None:
        risk_level = "历史风险等级待复核"
    elif numeric_score >= 80:
        risk_level = "低"
    elif numeric_score >= 60:
        risk_level = "中"
    elif numeric_score >= 40:
        risk_level = "中高"
    else:
        risk_level = "高"
    source = ((snapshot or {}).get("_v4_historical_snapshot") or {}).get("source", "")
    return {
        "total": None,
        "cash": None,
        "risk_level": risk_level,
        "is_empty": False if snapshot else None,
        "health_score": numeric_score,
        "performance_applicable": False,
        "account_reconciled": False,
        "snapshot_source": source,
        "note": (
            "历史组合快照仅用于当时持仓复盘；仓位比例、现金、当日及已实现盈亏均需与成交记录对账。"
            if snapshot
            else "未找到不晚于报告日的组合快照；历史账户数值未知，不以当前空仓或旧版满仓假设替代。"
        ),
    }


def install_data_loader_guard() -> None:
    """运行时修正 get_position_info，不写入 v3 文件。

    仅在显式空仓且报告日期不早于生效日时替换；历史日期调用原函数。
    """
    v3_root = str(PROJECT_ROOT / "v3")
    if v3_root not in sys.path:
        sys.path.insert(0, v3_root)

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

        def guarded_get_position_info(*args, _original=original, **kwargs):
            report_date = kwargs.pop("report_date", None)
            if report_date is None:
                report_date = _EMPTY_REPORT_DATE.get()
            if is_empty_account(report_date):
                return get_position_info_safe()
            if empty_account_as_of() and _normalize_day(report_date):
                return _historical_position_info(report_date)
            return _original(*args, **kwargs)

        data_loader.get_position_info = guarded_get_position_info
        data_loader._v4_original_get_position_info = original  # type: ignore[attr-defined]
        data_loader._v4_empty_account_guard_installed = True  # type: ignore[attr-defined]

        if not getattr(data_loader, "_v4_historical_portfolio_guard_installed", False):
            original_load_portfolio = data_loader.load_portfolio

            def guarded_load_portfolio(*args, _original=original_load_portfolio, **kwargs):
                report_date = _EMPTY_REPORT_DATE.get()
                as_of = empty_account_as_of()
                target = _normalize_day(report_date)
                if as_of and target and target < as_of:
                    snapshot = _historical_portfolio_snapshot(target)
                    if snapshot is not None:
                        return snapshot
                    return {
                        "stocks": [],
                        "portfolio": {
                            "data_date": target,
                            "history_snapshot_missing": True,
                        },
                    }
                return _original(*args, **kwargs)

            data_loader.load_portfolio = guarded_load_portfolio
            data_loader._v4_original_load_portfolio = original_load_portfolio  # type: ignore[attr-defined]
            data_loader._v4_historical_portfolio_guard_installed = True  # type: ignore[attr-defined]


def _apply_pro_empty_account_guard(generator: Any) -> None:
    generator.holding_stocks = []
    generator.suggested_position = ""
    anchors = getattr(generator, "quick_anchors", None)
    if isinstance(anchors, list):
        generator.quick_anchors = [
            anchor
            for anchor in anchors
            if not (
                isinstance(anchor, dict)
                and (
                    anchor.get("id") == "portfolio"
                    or _is_account_title(anchor.get("title"))
                )
            )
        ]
    advice = getattr(generator, "operation_advice", "")
    if advice and _ACCOUNT_ADVICE_RE.search(str(advice)):
        generator.operation_advice = ""
    portfolio = getattr(generator, "portfolio", None)
    if isinstance(portfolio, dict):
        portfolio["stocks"] = []
        if isinstance(portfolio.get("portfolio"), dict):
            portfolio["portfolio"]["stocks"] = []
    if hasattr(generator, "position_info"):
        generator.position_info = get_position_info_safe()


def _install_pro_base_guard_module(pro_base_module: str, report_base_module: str) -> None:
    v3_root = str(PROJECT_ROOT / "v3")
    if v3_root not in sys.path:
        sys.path.insert(0, v3_root)

    pro_base = importlib.import_module(pro_base_module)
    pro_generator = pro_base.ProGenerator

    if not getattr(pro_generator, "_v4_empty_account_load_guard", False):
        original_load_data = pro_generator.load_data

        def guarded_load_data(self, *args, **kwargs):
            _activate_report_context(self)
            had_holdings = bool(getattr(self, "holding_stocks", None))
            result = original_load_data(self, *args, **kwargs)
            if is_empty_account(_object_report_date(self)):
                _apply_pro_empty_account_guard(self)
            elif not had_holdings:
                # 未显式提供持仓时，不把 2026-07 的四只默认股注入任意历史日期。
                self.holding_stocks = []
                anchors = getattr(self, "quick_anchors", None)
                if isinstance(anchors, list):
                    self.quick_anchors = [
                        anchor for anchor in anchors
                        if not (
                            isinstance(anchor, dict)
                            and (
                                anchor.get("id") == "portfolio"
                                or _is_account_title(anchor.get("title"))
                            )
                        )
                    ]
            return result

        pro_generator.load_data = guarded_load_data
        pro_generator._v4_original_load_data = original_load_data  # type: ignore[attr-defined]
        pro_generator._v4_empty_account_load_guard = True  # type: ignore[attr-defined]

    if not getattr(pro_generator, "_v4_empty_account_render_guard", False):
        original_render = pro_generator.render

        def guarded_render(self, *args, **kwargs):
            _activate_report_context(self)
            if is_empty_account(_object_report_date(self)):
                _apply_pro_empty_account_guard(self)
                sections = getattr(self, "_sections", None)
                if isinstance(sections, list):
                    sections[:] = [
                        section
                        for section in sections
                        if not _is_account_title(
                            section.get("title", "")
                            if isinstance(section, dict)
                            else getattr(section, "title", "")
                        )
                    ]
            html = original_render(self, *args, **kwargs)
            if is_empty_account(_object_report_date(self)) and isinstance(html, str):
                html = _sanitize_current_empty_html(html)
            return html

        pro_generator.render = guarded_render
        pro_generator._v4_original_render = original_render  # type: ignore[attr-defined]
        pro_generator._v4_empty_account_render_guard = True  # type: ignore[attr-defined]

    try:
        report_base = importlib.import_module(report_base_module)
    except ModuleNotFoundError:
        return

    report_generator = report_base.ReportProGenerator
    if not getattr(report_generator, "_v4_report_context_init_guard", False):
        original_init = report_generator.__init__

        def guarded_init(self, *args, **kwargs):
            result = original_init(self, *args, **kwargs)
            _activate_report_context(self)
            return result

        report_generator.__init__ = guarded_init
        report_generator._v4_original_init = original_init  # type: ignore[attr-defined]
        report_generator._v4_report_context_init_guard = True  # type: ignore[attr-defined]

    if getattr(report_generator, "_v4_empty_account_section_guard", False):
        return
    original_add_section = report_generator.add_section

    def guarded_add_section(self, title, *args, **kwargs):
        _activate_report_context(self)
        report_date = _object_report_date(self)
        if is_empty_account(report_date):
            if _is_account_title(title):
                return None
            if args and isinstance(args[0], str):
                args = (_sanitize_current_empty_html(args[0]), *args[1:])
            elif isinstance(kwargs.get("content"), str):
                kwargs["content"] = _sanitize_current_empty_html(kwargs["content"])
        elif _is_pre_empty_history(report_date) and _is_account_title(title):
            if args and isinstance(args[0], str):
                args = (_sanitize_historical_account_html(args[0]), *args[1:])
            elif isinstance(kwargs.get("content"), str):
                kwargs["content"] = _sanitize_historical_account_html(kwargs["content"])
        return original_add_section(self, title, *args, **kwargs)

    report_generator.add_section = guarded_add_section
    report_generator._v4_original_add_section = original_add_section  # type: ignore[attr-defined]
    report_generator._v4_empty_account_section_guard = True  # type: ignore[attr-defined]


def install_pro_base_guard() -> None:
    """覆盖 generators.* 与 v3.generators.* 两条独立导入路径。"""
    pairs = [
        ("generators.pro_base", "generators.report_pro_base"),
        ("v3.generators.pro_base", "v3.generators.report_pro_base"),
    ]
    for pro_module, report_module in pairs:
        try:
            _install_pro_base_guard_module(pro_module, report_module)
        except ModuleNotFoundError:
            continue


def _install_daily_pro_guard_module(module_name: str) -> None:
    try:
        daily_pro = importlib.import_module(module_name)
    except ModuleNotFoundError:
        return
    generator_cls = daily_pro.DailyReportProGenerator
    if getattr(generator_cls, "_v4_daily_battle_plan_guard", False):
        return
    original_add_battle_plan = generator_cls.add_battle_plan

    def guarded_add_battle_plan(self, *args, **kwargs):
        _activate_report_context(self)
        target = _normalize_day(_object_report_date(self))
        as_of = empty_account_as_of()
        # This legacy method combines fixed HBM/CPO rankings, stale events and
        # hard-coded position commands with estimated costs.  Until it is
        # replaced by the independent evidence pipeline, do not emit it under
        # the empty-account regime, including historical snapshot rebuilds.
        if as_of and target:
            self._v4_suppressed_battle_plan = True
            return None
        return original_add_battle_plan(self, *args, **kwargs)

    generator_cls.add_battle_plan = guarded_add_battle_plan
    generator_cls._v4_original_add_battle_plan = original_add_battle_plan  # type: ignore[attr-defined]
    generator_cls._v4_daily_battle_plan_guard = True  # type: ignore[attr-defined]


def install_daily_pro_guard() -> None:
    for module_name in ("generators.daily_pro", "v3.generators.daily_pro"):
        _install_daily_pro_guard_module(module_name)


def install_all_guards() -> None:
    """安装统一数据层与 Pro/非 Pro 报告运行时守卫。"""
    install_data_loader_guard()
    install_pro_base_guard()
    install_daily_pro_guard()


class _AccountAwareMixin:
    def _v4_should_hide_holdings(self) -> bool:
        _activate_report_context(self)
        return is_empty_account(_object_report_date(self))

    def _v4_filter_account_components(self) -> None:
        components = getattr(self, "_components", None)
        if not isinstance(components, list) or not self._v4_should_hide_holdings():
            return
        components[:] = [
            component
            for component in components
            if not _is_account_title(_component_title(component))
        ]

    def add_holdings_tracking(self, holdings: list) -> None:
        if self._v4_should_hide_holdings():
            return None
        return super().add_holdings_tracking(holdings)  # type: ignore[misc]

    def add_holdings_from_data_layer(self) -> None:
        if self._v4_should_hide_holdings():
            return None
        return super().add_holdings_from_data_layer()  # type: ignore[misc]

    def generate(self, *args, **kwargs) -> str:
        self._v4_filter_account_components()
        html = super().generate(*args, **kwargs)  # type: ignore[misc]
        if self._v4_should_hide_holdings() and isinstance(html, str):
            html = _sanitize_current_empty_html(html)
        return html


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
        install_all_guards()
        super().__init__(*args, **kwargs)
        _activate_report_context(self)


class AccountAwareAftermarketGenerator(_AccountAwareMixin, _AftermarketGenerator):
    """空仓时不创建持仓卡片；历史日期保留原生成器行为。"""

    def __init__(self, *args, **kwargs):
        install_all_guards()
        super().__init__(*args, **kwargs)
        _activate_report_context(self)
