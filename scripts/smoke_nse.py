"""Quick checks for NSE wiring (no network required for core; optional TA fetch)."""
from __future__ import annotations

import os
import sys

# repo root: parent of scripts/
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from tradingview_mcp.core.utils.validators import (  # noqa: E402
    sanitize_exchange,
    get_market_type,
    is_stock_exchange,
    STOCK_EXCHANGES,
)
from tradingview_mcp.core.services.coinlist import load_symbols  # noqa: E402


def main() -> int:
    errors: list[str] = []

    if sanitize_exchange("NSE", "kucoin") != "nse":
        errors.append("sanitize_exchange(NSE) should normalize to nse")
    if get_market_type("nse") != "india":
        errors.append('get_market_type(nse) should be "india"')
    if not is_stock_exchange("nse"):
        errors.append("nse should be in STOCK_EXCHANGES")
    if "nse" not in STOCK_EXCHANGES:
        errors.append("STOCK_EXCHANGES missing nse")

    syms = load_symbols("nse")
    if len(syms) < 10:
        errors.append(f"nse coinlist too small: {len(syms)}")
    if not all(s.upper().startswith("NSE:") for s in syms):
        errors.append("nse.txt entries should be NSE:SYMBOL")

    # Optional: TradingView TA (network) — warning only
    try:
        from tradingview_ta import get_multiple_analysis

        r = get_multiple_analysis(
            screener="india", interval="1D", symbols=["NSE:TCS", "NSE:RELIANCE"]
        )
        if not r or all(v is None for v in r.values()):
            print("WARN tradingview_ta india/NSE returned no analysis (network or API)")
    except Exception as e:
        print("WARN tradingview_ta:", e)

    if errors:
        print("FAIL")
        for e in errors:
            print(" ", e)
        return 1
    print("OK nse symbols=", len(syms), "market=", get_market_type("nse"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
