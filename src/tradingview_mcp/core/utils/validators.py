from __future__ import annotations
import os
from typing import Set

ALLOWED_TIMEFRAMES: Set[str] = {"5m", "15m", "1h", "4h", "1D", "1W", "1M"}

# Indian stock exchanges only (TradingView market "india" for both NSE and BSE)
STOCK_EXCHANGES: Set[str] = {"nse", "bse"}

EXCHANGE_SCREENER = {
    "nse": "india",
    "bse": "india",
}

# Get absolute path to coinlist directory relative to this module
_this_file = __file__
_utils_dir = os.path.dirname(_this_file)
_core_dir = os.path.dirname(_utils_dir)
_package_dir = os.path.dirname(_core_dir)
COINLIST_DIR = os.path.join(_package_dir, "coinlist")


def sanitize_timeframe(tf: str, default: str = "5m") -> str:
    if not tf:
        return default
    tfs = tf.strip()
    return tfs if tfs in ALLOWED_TIMEFRAMES else default


def sanitize_exchange(ex: str, default: str = "nse") -> str:
    if not ex:
        return default
    exs = ex.strip().lower()
    return exs if exs in EXCHANGE_SCREENER else default


def is_stock_exchange(exchange: str) -> bool:
    """Return True if the exchange is a stock market (not crypto)."""
    return exchange.strip().lower() in STOCK_EXCHANGES


def get_market_type(exchange: str) -> str:
    """Return the TradingView market type for screener queries."""
    return EXCHANGE_SCREENER.get(exchange.strip().lower(), "india")
