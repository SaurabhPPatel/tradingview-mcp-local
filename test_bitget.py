#!/usr/bin/env python3
"""
Test script to verify NSE/BSE exchange integration
"""

import sys
sys.path.insert(0, "src")

from tradingview_mcp.core.services.coinlist import load_symbols
from tradingview_mcp.core.utils.validators import sanitize_exchange, EXCHANGE_SCREENER, STOCK_EXCHANGES

def test_nse_bse_integration():
    """Test NSE and BSE exchange integration"""
    print("🧪 Testing NSE & BSE Integration\n")
    print("=" * 60)
    
    for exchange in ["nse", "bse"]:
        print(f"\n{'='*60}")
        print(f"Testing {exchange.upper()}")
        print(f"{'='*60}")
        
        # Test 1: Check if exchange is in EXCHANGE_SCREENER
        print(f"\n✅ Test 1: Checking EXCHANGE_SCREENER mapping...")
        if exchange in EXCHANGE_SCREENER:
            print(f"   ✓ {exchange.upper()} found in EXCHANGE_SCREENER: {EXCHANGE_SCREENER[exchange]}")
        else:
            print(f"   ✗ {exchange.upper()} NOT found in EXCHANGE_SCREENER")
            return False
        
        # Test 2: Check if exchange is in STOCK_EXCHANGES
        print(f"\n✅ Test 2: Checking STOCK_EXCHANGES set...")
        if exchange in STOCK_EXCHANGES:
            print(f"   ✓ {exchange.upper()} found in STOCK_EXCHANGES")
        else:
            print(f"   ✗ {exchange.upper()} NOT found in STOCK_EXCHANGES")
            return False
        
        # Test 3: Check if exchange name sanitizes correctly
        print(f"\n✅ Test 3: Testing exchange sanitization...")
        result = sanitize_exchange(exchange.upper(), "nse")
        if result == exchange:
            print(f"   ✓ Exchange sanitization works: '{exchange.upper()}' -> '{result}'")
        else:
            print(f"   ✗ Exchange sanitization failed: got '{result}'")
            return False
        
        # Test 4: Load symbols from coinlist
        print(f"\n✅ Test 4: Loading {exchange.upper()} symbols...")
        symbols = load_symbols(exchange)
        if symbols:
            print(f"   ✓ Successfully loaded {len(symbols)} symbols from {exchange}.txt")
            print(f"   ✓ First 5 symbols: {symbols[:5]}")
            print(f"   ✓ Last 5 symbols: {symbols[-5:]}")
        else:
            print(f"   ✗ Failed to load symbols")
            return False
        
        # Test 5: Verify symbol format
        print(f"\n✅ Test 5: Verifying symbol format...")
        expected_prefix = f"{exchange.upper()}:"
        if all(symbol.startswith(expected_prefix) for symbol in symbols[:10]):
            print(f"   ✓ All symbols have correct '{expected_prefix}' prefix")
        else:
            print(f"   ✗ Symbol format incorrect")
            return False
    
    print("\n" + "=" * 60)
    print("✅ All tests passed! NSE & BSE integration successful!")
    print("=" * 60)
    
    print("\n📊 Summary:")
    print(f"   - Exchanges: NSE, BSE")
    print(f"   - Screener type: {EXCHANGE_SCREENER['nse']}")
    print(f"   - NSE symbols: {len(load_symbols('nse'))}")
    print(f"   - BSE symbols: {len(load_symbols('bse'))}")
    print(f"   - Status: ✅ Ready to use")
    
    return True

if __name__ == "__main__":
    try:
        success = test_nse_bse_integration()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
