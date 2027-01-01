"""盘前完整性管线的市场总览回归测试。"""
from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "v3"))

from generators.daily_pro import DailyReportProGenerator  # noqa: E402
from v4.premarket_integrity.generator import IntegrityPremarketGenerator
from v4.premarket_integrity.validator import strip_tags


def _render_overview(monkeypatch, market_data):
    def fake_base_overview(self):
        self._sections = [{"title": "市场总览", "content": "<div>指数卡片</div>"}]

    monkeypatch.setattr(
        DailyReportProGenerator, "add_market_overview", fake_base_overview
    )
    generator = object.__new__(IntegrityPremarketGenerator)
    generator.market_data = {"market_data": market_data}
    generator.integrity_market_meta = {"snapshot_date": "2026-12-28"}
    generator.add_market_overview()
    return generator._sections[0]["content"]


def test_overview_renders_verified_flat_count(monkeypatch):
    html = _render_overview(
        monkeypatch,
        {"up_count": 2029, "down_count": 3353, "flat_count": 200},
    )
    text = strip_tags(html)
    assert "2029只上涨" in text
    assert "3353只下跌" in text
    assert "200只平盘" in text
    assert "市场宽度（2026-12-28）" in text


def test_overview_renders_available_breadth_without_filling_missing(monkeypatch):
    html = _render_overview(monkeypatch, {"flat_count": 62})
    text = strip_tags(html)
    assert "62只平盘" in text
    assert "只上涨" not in text
    assert "只下跌" not in text


def test_overview_does_not_invent_zero_when_breadth_missing(monkeypatch):
    html = _render_overview(monkeypatch, {})
    text = strip_tags(html)
    assert "市场宽度" not in text
    assert "0只平盘" not in text


def test_finalize_html_allows_old_names_in_company_news():
    """公司事件合法提及旧股名称不应触发最终校验失败。"""
    from v4.premarket_integrity.validator import finalize_html
    html = (
        '<html><body>'
        '<p>风华高科发布2027年一季报预告</p>'
        '<p>英维克参加行业峰会</p>'
        '<p>2027-01-04 盘前日报</p>'
        '</body></html>'
    )
    _, _, errors = finalize_html(html, "2027-01-04")
    name_errors = [e for e in errors if "旧持仓名称" in e]
    assert name_errors == [], f"旧股名称误伤公司事件: {name_errors}"


def test_finalize_html_still_blocks_old_codes():
    """旧股代码仍应在最终 HTML 被拦截。"""
    from v4.premarket_integrity.validator import finalize_html
    html = '<html><body><p>000636</p><p>2027-01-04</p></body></html>'
    _, _, errors = finalize_html(html, "2027-01-04")
    code_errors = [e for e in errors if "旧持仓代码" in e]
    assert len(code_errors) == 1


def test_finalize_html_still_blocks_var_hs():
    from v4.premarket_integrity.validator import finalize_html
    html = '<html><body><script>var HS = [...]</script><p>2027-01-04</p></body></html>'
    _, _, errors = finalize_html(html, "2027-01-04")
    hs_errors = [e for e in errors if "var HS" in e]
    assert len(hs_errors) == 1
