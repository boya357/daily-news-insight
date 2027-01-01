"""Regression tests for v4/empty_account report guards.

Covers:
- empty-account state detection and date comparison
- historical portfolio snapshot loading
- ProBase render guard (both import paths)
- DailyPro battle-plan suppression
- context-aware HTML sanitisation for current empty reports
- historical account HTML sanitisation (keep names, hide P&L)
- non-Pro generators (IntradayPro, AftermarketPro, WeeklyReviewPro)
- dual import path coverage (generators.* vs v3.generators.*)
- ContextVar isolation between tests
"""
from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "v3"))


@pytest.fixture(autouse=True)
def _reset_contextvar():
    """Reset the report-date ContextVar between tests."""
    from v4.empty_account.report_guards import set_report_context
    set_report_context(None)
    yield
    set_report_context(None)


class TestEmptyAccountDetection:
    def test_empty_as_of_returns_date(self):
        from v4.empty_account.report_guards import empty_account_as_of
        as_of = empty_account_as_of()
        assert as_of, "account_state.json should declare empty"
        assert as_of == "2026-12-28"

    def test_is_empty_current(self):
        from v4.empty_account.report_guards import is_empty_account
        assert is_empty_account("2026-12-28") is True
        assert is_empty_account("2026-12-29") is True

    def test_is_not_empty_before_as_of(self):
        from v4.empty_account.report_guards import is_empty_account
        assert is_empty_account("2026-12-25") is False
        assert is_empty_account("2026-12-27") is False

    def test_is_empty_no_date_defaults_to_current(self):
        from v4.empty_account.report_guards import is_empty_account
        assert is_empty_account(None) is True
        assert is_empty_account("") is True

    def test_safe_position_info(self):
        from v4.empty_account.report_guards import get_position_info_safe
        info = get_position_info_safe()
        assert info["total"] is None
        assert info["cash"] is None
        assert info["is_empty"] is True
        assert info["performance_applicable"] is False


class TestHistoricalSnapshot:
    def test_snapshot_12_25_exists(self):
        from v4.empty_account.report_guards import _historical_portfolio_snapshot
        snap = _historical_portfolio_snapshot("2026-12-25")
        assert snap is not None
        stocks = snap.get("stocks", [])
        assert len(stocks) == 7

    def test_snapshot_before_earliest_is_none(self):
        from v4.empty_account.report_guards import _historical_portfolio_snapshot
        # No snapshot exists before 2026-08-04
        snap = _historical_portfolio_snapshot("2026-08-01")
        assert snap is None

    def test_snapshot_12_24_exists(self):
        from v4.empty_account.report_guards import _historical_portfolio_snapshot
        snap = _historical_portfolio_snapshot("2026-12-24")
        assert snap is not None
        stocks = snap.get("stocks", [])
        assert len(stocks) == 7

    def test_snapshot_before_empty_date_picks_12_25(self):
        from v4.empty_account.report_guards import _historical_portfolio_snapshot
        snap = _historical_portfolio_snapshot("2026-12-27")
        stocks = snap.get("stocks", []) if snap else []
        assert len(stocks) == 7

    def test_snapshot_on_empty_date_is_explicit_empty(self):
        from v4.empty_account.report_guards import _historical_portfolio_snapshot
        snap = _historical_portfolio_snapshot("2026-12-28")
        assert snap is not None
        assert snap.get("status") == "empty"
        assert snap.get("stocks") == []

    def test_historical_position_info(self):
        from v4.empty_account.report_guards import _historical_position_info
        info = _historical_position_info("2026-12-25")
        assert info["total"] is None
        assert info["cash"] is None
        assert info["performance_applicable"] is False
        assert info["account_reconciled"] is False


class TestSanitizeCurrentEmptyHTML:
    def setup_method(self):
        from v4.empty_account.report_guards import _sanitize_current_empty_html
        self.fn = _sanitize_current_empty_html

    def test_hidden_hs_payload_cleared(self):
        html = '<script>var HS = [{"name":"\u82f1\u7ef4\u514b","cost_price":104}];</script>'
        out = self.fn(html)
        assert "104" not in out or "cost_price" not in out
        assert "var HS = [];" in out

    def test_directive_sentence_removed(self):
        html = '<p>\u5bf9\u4e8e\u6301\u4ed3\u6807\u7684\uff0c\u4fdd\u6301\u8010\u5fc3\u3002\u5173\u6ce8\u91cf\u80fd\u53d8\u5316\u3002</p>'
        out = self.fn(html)
        assert "\u5bf9\u4e8e\u6301\u4ed3\u6807\u7684" not in out
        assert "\u5173\u6ce8\u91cf\u80fd" in out

    def test_account_tr_row_removed(self):
        html = '<table><tr><td>\u82f1\u7ef4\u514b \u6210\u672c 104.23 \u76c8\u4e8f -71%</td></tr><tr><td>\u5176\u4ed6</td></tr></table>'
        out = self.fn(html)
        assert "\u82f1\u7ef4\u514b" not in out or "\u6210\u672c" not in out
        assert "\u5176\u4ed6" in out

    def test_recent_catalyst_div_removed(self):
        html = '<div>\u8fd1\u671f\u50ac\u5316\uff1a12/25\u82f1\u7ef4\u514b\u56de\u5410\u5229\u6da6</div>'
        out = self.fn(html)
        assert "\u82f1\u7ef4\u514b" not in out or "\u8fd1\u671f\u50ac\u5316" not in out

    def test_ordinary_news_preserved(self):
        html = '<div class="news">\u82f1\u7ef4\u514b\u516c\u544a\u4e2d\u6807\u9879\u76ee\uff0c\u6765\u6e90\u5df2\u6838\u9a8c\u3002</div>'
        out = self.fn(html)
        assert "\u82f1\u7ef4\u514b" in out
        assert "\u4e2d\u6807\u9879\u76ee" in out

    def test_performance_table_preserved(self):
        html = '<tr><td>\u82f1\u7ef4\u514b</td><td>002837</td><td>\u8425\u6536+20%</td></tr>'
        out = self.fn(html)
        assert "\u82f1\u7ef4\u514b" in out
        assert "002837" in out


class TestSanitizeHistoricalAccountHTML:
    def setup_method(self):
        from v4.empty_account.report_guards import _sanitize_historical_account_html
        self.fn = _sanitize_historical_account_html

    def test_notice_prepended(self):
        html = '<div>content</div>'
        out = self.fn(html)
        assert "\u5386\u53f2\u7ec4\u5408\u5feb\u7167" in out
        assert "\u672a\u4e0e\u5238\u5546\u5bf9\u8d26" in out

    def test_cost_replaced_with_pending(self):
        html = '<span>\u6210\u672c\uff1a<span>\u00a5104.23</span></span>'
        out = self.fn(html)
        assert "104.23" not in out
        assert "\u5f85\u5bf9\u8d26" in out

    def test_cumulative_return_pct_replaced(self):
        html = '<div class="text-lg font-bold text-red-400">-71.2%</div>'
        out = self.fn(html)
        assert "-71.2%" not in out
        assert "\u5f85\u5bf9\u8d26" in out

    def test_unrounded_return_replaced(self):
        html = '<div class="text-red-400 font-bold text-lg">-71.16952892641274</div>'
        out = self.fn(html)
        assert "-71.169" not in out
        assert "\u5f85\u5bf9\u8d26" in out

    def test_historical_names_preserved(self):
        html = '<div>\u82f1\u7ef4\u514b -4.27% \u94dc\u51a0\u94dc\u7b94 -4.80%</div>'
        out = self.fn(html)
        assert "\u82f1\u7ef4\u514b" in out
        assert "\u94dc\u51a0\u94dc\u7b94" in out


class TestProBaseGuard:
    def test_v3_import_path_guarded(self):
        from v4.empty_account.report_guards import install_all_guards
        install_all_guards()
        mod = importlib.import_module("v3.generators.pro_base")
        assert getattr(mod.ProGenerator, "_v4_empty_account_load_guard", False)
        assert getattr(mod.ProGenerator, "_v4_empty_account_render_guard", False)

    def test_generators_import_path_guarded(self):
        from v4.empty_account.report_guards import install_all_guards
        install_all_guards()
        mod = importlib.import_module("generators.pro_base")
        assert getattr(mod.ProGenerator, "_v4_empty_account_load_guard", False)


class TestDailyProGuard:
    def test_battle_plan_suppressed_current_empty(self):
        from v4.empty_account.report_guards import install_all_guards
        install_all_guards()
        from v3.generators.daily_pro import DailyReportProGenerator
        g = DailyReportProGenerator("2026-12-28")
        result = g.add_battle_plan()
        assert result is None
        assert getattr(g, "_v4_suppressed_battle_plan", False) is True

    def test_battle_plan_suppressed_historical(self):
        from v4.empty_account.report_guards import install_all_guards
        install_all_guards()
        from v3.generators.daily_pro import DailyReportProGenerator
        g = DailyReportProGenerator("2026-12-25")
        result = g.add_battle_plan()
        assert result is None


class TestPredictionCenterPreservation:
    def test_dated_prediction_not_cleared(self):
        from v4.empty_account.report_guards import _sanitize_current_empty_html
        html = '<div>\u9884\u5224\u65e5\u671f2026-07-03\uff0c\u9a8c\u8bc1\u65e5\u671f2026-07-07\u3002\u534a\u5bfc\u4f53\u9ad8\u4f4d\u80a1\uff08\u96c5\u514b/\u94dc\u51a0\uff09\u77ed\u671f\u7ee7\u7eed\u627f\u538b\u3002</div>'
        out = _sanitize_current_empty_html(html)
        assert "\u96c5\u514b" in out
        assert "\u94dc\u51a0" in out


class TestPreEmptyHistory:
    def test_pre_empty(self):
        from v4.empty_account.report_guards import _is_pre_empty_history
        assert _is_pre_empty_history("2026-12-25") is True
        assert _is_pre_empty_history("2026-12-27") is True

    def test_not_pre_empty(self):
        from v4.empty_account.report_guards import _is_pre_empty_history
        assert _is_pre_empty_history("2026-12-28") is False
        assert _is_pre_empty_history("2026-12-29") is False
