from polymarket.market_scanner import scan_market


def test_scan_market_basic():
    row = scan_market({'bid': 0.4, 'ask': 0.5, 'volume': 1000, 'liquidity': 800})
    assert row['mid_price'] == 0.45
    assert row['spread'] == 0.1
