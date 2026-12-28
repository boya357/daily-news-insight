"""Empty-account-safe time machine renderer (V4 isolation).

The V3 overview assumes numeric total_return/health_score and formats total
value as account assets.  On an explicitly empty account those values are not
applicable, so this subclass renders only the confirmed empty state.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
V3_DIR = BASE_DIR / "v3"
if str(V3_DIR) not in sys.path:
    sys.path.insert(0, str(V3_DIR))

from components.pro import GlassCard  # noqa: E402
from generators.time_machine_pro import TimeMachinePage  # noqa: E402


class EmptyAwareTimeMachinePage(TimeMachinePage):
    def _get_available_dates(self) -> list[str]:
        """Only YYYY-MM-DD snapshots; ignore legacy portfolio_* exports."""
        if not os.path.isdir(self.data_dir):
            return []
        dates = [
            name[:-5]
            for name in os.listdir(self.data_dir)
            if re.fullmatch(r"20\d{2}-\d{2}-\d{2}\.json", name)
        ]
        return sorted(dates)

    def _is_empty_snapshot(self) -> bool:
        root = self.data or {}
        portfolio = root.get("portfolio") or {}
        summary = root.get("summary") or {}
        return bool(
            root.get("is_empty")
            or root.get("status") == "empty"
            or portfolio.get("is_empty")
            or portfolio.get("status") == "empty"
            or summary.get("is_empty")
        )

    def _generate_overview(self) -> str:
        if not self._is_empty_snapshot():
            return super()._generate_overview()

        portfolio = self.data.get("portfolio") or {}
        self.update_time = portfolio.get("update_time", "")
        data_date = self.data.get("data_date") or portfolio.get("data_date") or ""
        content = f'''
        <div class="flex items-center justify-between flex-wrap gap-4">
            <div>
                <div class="text-sm text-white/60 mb-1">账户状态 · {data_date}</div>
                <div class="text-3xl font-black text-white">当前空仓</div>
                <div class="text-sm text-white/60 mt-2">
                    无未平仓持仓；持仓市值为0不代表现金或总资产为0。
                </div>
            </div>
            <div class="grid grid-cols-3 gap-3">
                <div class="text-center p-3 bg-white/5 rounded-lg">
                    <div class="text-xl font-bold text-white">0</div>
                    <div class="text-xs text-white/60">持仓</div>
                </div>
                <div class="text-center p-3 bg-white/5 rounded-lg">
                    <div class="text-xl font-bold text-white">暂缺</div>
                    <div class="text-xs text-white/60">现金余额</div>
                </div>
                <div class="text-center p-3 bg-white/5 rounded-lg">
                    <div class="text-xl font-bold text-white">暂缺</div>
                    <div class="text-xs text-white/60">已实现盈亏</div>
                </div>
            </div>
        </div>
        <div class="mt-4 text-xs leading-6 text-white/55">
            卖出价格、数量、费用和已实现盈亏均未提供，需与券商成交记录对账；
            空仓期间不生成旧持仓收益、健康分、止损预警或个性化仓位指令。
        </div>
        '''
        return GlassCard(content=content, padding="p-6", extra_class="mb-6").render()
