"""显式空仓状态下的报告兼容层。"""

from .report_guards import (
    empty_account_as_of,
    AccountAwareAftermarketGenerator,
    AccountAwareIntradayGenerator,
    get_position_info_safe,
    is_empty_account,
    install_data_loader_guard,
    install_pro_base_guard,
    install_all_guards,
    set_report_context,
)

__all__ = [
    "empty_account_as_of",
    "AccountAwareAftermarketGenerator",
    "AccountAwareIntradayGenerator",
    "get_position_info_safe",
    "is_empty_account",
    "install_data_loader_guard",
    "install_pro_base_guard",
    "install_all_guards",
    "set_report_context",
]
