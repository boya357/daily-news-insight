#!/usr/bin/env python3
"""Rebuild and independently verify the 2026-12-18 portfolio dashboard snapshot."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from v4.portfolio_dashboard_integrity import SafePortfolioDashboardGenerator


CHECKS = {
    "002837": {"current_price": 34.21, "pre_close": 35.43, "today_open": 36.00, "today_high": 36.30, "today_low": 34.10, "main_fund_net_yuan": -67120812},
    "301217": {"current_price": 61.30, "pre_close": 63.82, "today_open": 65.06, "today_high": 65.35, "today_low": 61.00, "main_fund_net_yuan": -54702614},
    "002409": {"current_price": 84.16, "pre_close": 86.03, "today_open": 87.47, "today_high": 87.48, "today_low": 83.88, "main_fund_net_yuan": 4460678},
    "002789": {"current_price": 7.35, "pre_close": 6.91, "today_open": 6.83, "today_high": 7.45, "today_low": 6.83, "main_fund_net_yuan": 802744},
    "688535": {"current_price": 89.80, "pre_close": 92.74, "today_open": 94.00, "today_high": 96.13, "today_low": 89.58, "main_fund_net_yuan": -32197252},
    "600584": {"current_price": 54.77, "pre_close": 55.18, "today_open": 56.00, "today_high": 56.27, "today_low": 54.19, "main_fund_net_yuan": -120857084},
    "000636": {"current_price": 29.79, "pre_close": 30.74, "today_open": 31.16, "today_high": 31.36, "today_low": 29.71, "main_fund_net_yuan": -170759545},
}

EVENTS = {
    "002789": {
        "desc": "已有公开事件：2026-12-17公告披露，持股5%以上股东刘海云所持78.65万股（占总股本0.49%）将被法院于2026-12-21至2027-01-20强制卖出；其直接持股已全部冻结，实际处置存在不确定性。本次未做全量公告/舆情扫描。",
        "url": "https://finance.sina.com.cn/7x24/2026-12-17/doc-inkemyvf1515592.shtml",
        "source": "新浪财经转引公司公告（2026-12-17 19:27）",
    }
}


def main():
    generator = SafePortfolioDashboardGenerator(
        data_path=str(ROOT / "data" / "portfolio.json"),
        independent_checks=CHECKS,
        event_facts=EVENTS,
    )
    if generator.portfolio.get("data_date") != "2026-12-18":
        raise SystemExit("本入口仅允许重建 2026-12-18 快照")
    if len(generator.stocks) != 7:
        raise SystemExit(f"预期7只持仓，实际{len(generator.stocks)}只")
    output = ROOT / "docs" / "portfolio_dashboard" / "index.html"
    result = generator.publish(str(output))
    if not result.get("success"):
        raise SystemExit(result)
    print(f"generated={output}")
    print(f"bytes={output.stat().st_size}")
    print("independent_quote_and_fund_checks=7/7 passed")


if __name__ == "__main__":
    main()
