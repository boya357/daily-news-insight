#!/usr/bin/env bash
# Content-level checks for the repaired 2026-12-18 dashboard, not merely HTML existence.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FILE="${1:-$ROOT/docs/portfolio_dashboard/index.html}"
[ -f "$FILE" ] || { printf 'missing: %s\n' "$FILE" >&2; exit 1; }
checks=0
fail() { printf 'FAIL: %s\n' "$1" >&2; exit 1; }
need() { local text="$1"; grep -F -q -- "$text" "$FILE" || fail "missing text: $text"; checks=$((checks+1)); }
forbid() { local text="$1"; if grep -F -q -- "$text" "$FILE"; then fail "forbidden text present: $text"; fi; checks=$((checks+1)); }
stock() {
  local code="$1" pattern="$2"
  rg -U -q "(?s)<article[^>]*data-stock-code=\"$code\">.*?$pattern.*?</article>" "$FILE" \
    || fail "$code missing in-card text: $pattern"
  checks=$((checks+1))
}

need '数据日期：2026-12-18（20261218）'
need '健康分限制：'
need '基于未复核旧止损参数，仅为内部风险排序，不是可靠评级。'
need '股数与成本沿用 portfolio.json，未与近期成交/送转对账'
need '总市值'
need '¥56,072'
need '-22,832元'
need '-1,323元'
need '-28.94%'
need '原始止损参数复核（5只）'
need '本次未做全量公告/舆情扫描'
need '无机构持仓变化、北向加减仓及多日连续性数据，不作相关推断。'
need '78.65万股（占总股本0.49%）'
need '2026-12-21至2027-01-20强制卖出'
need '实际处置存在不确定性'

stock 002837 '¥34.21'; stock 002837 '今日 -3.44%'; stock 002837 '\-7,002元'; stock 002837 '\-6712\.08万'; stock 002837 'MACD：金叉，红柱放大'
stock 301217 '¥61.30'; stock 301217 '今日 -3.95%'; stock 301217 '\-2,586元'; stock 301217 '\-5470\.26万'; stock 301217 'MACD：金叉，红柱放大'
stock 002409 '¥84.16'; stock 002409 '今日 -2.17%'; stock 002409 '\-2,464元'; stock 002409 '\+446\.07万'; stock 002409 'MACD：金叉，红柱放大'
stock 002789 '¥7.35'; stock 002789 '今日 \+6.37%'; stock 002789 '\-610元'; stock 002789 '\+80\.27万'; stock 002789 'MACD：金叉，红柱放大'
stock 688535 '¥89.80'; stock 688535 '今日 -3.17%'; stock 688535 '\-2,340元'; stock 688535 '\-3219\.73万'; stock 688535 'MACD：死叉，绿柱放大'
stock 600584 '¥54.77'; stock 600584 '今日 -0.74%'; stock 600584 '\-7,809元'; stock 600584 '\-1\.21亿'; stock 600584 'MACD：死叉，绿柱放大'
stock 000636 '¥29.79'; stock 000636 '今日 -3.09%'; stock 000636 '\-21元'; stock 000636 '\-1\.71亿'; stock 000636 'MACD：金叉，红柱放大'

for item in \
  '98.00 元，原始参数待复核，不构成交易指令。' \
  '78.44 元，原始参数待复核，不构成交易指令。' \
  '87.04 元，原始参数待复核，不构成交易指令。' \
  '12.50 元，原始参数待复核，不构成交易指令。' \
  '72.00 元，原始参数待复核，不构成交易指令。'; do need "$item"; done

for text in \
  'MACD死叉，短期趋势走弱' \
  '主力资金持续流入' \
  '机构持仓比例提升' \
  '北向资金持续加仓' \
  '消息面平静，无重大事件' \
  '公司经营情况稳定' \
  '长期逻辑未变' \
  '跌破止损价' \
  '硬止损位，无条件离场' \
  '跌破无条件离场' \
  '已深度破位' \
  '主力出货迹象明显' \
  '建议设置条件单自动止损' \
  '电子半导体板块获主力资金持续流入' \
  '组合波动率：中等' \
  '夏普比率：1.2' \
  '-6,880' '-2,334' '-2,277' '-1,752' '-7,686'; do forbid "$text"; done

printf 'content_assertions=PASS (%s checks)\n' "$checks"
