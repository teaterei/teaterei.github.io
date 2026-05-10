from .price_reader import implied_probability, mid_price


def scan_market(market: dict) -> dict:
    bid = float(market.get('bid', 0.0) or 0.0)
    ask = float(market.get('ask', 0.0) or 0.0)
    volume = float(market.get('volume', 0.0) or 0.0)
    liquidity = float(market.get('liquidity', 0.0) or 0.0)
    mid = mid_price(bid, ask)
    spread = max(ask - bid, 0.0) if ask and bid else 0.0
    prob = implied_probability(mid)
    attractiveness = (liquidity / 1000.0) + (volume / 5000.0) - spread
    return {
        **market,
        'bid': bid,
        'ask': ask,
        'volume': volume,
        'liquidity': liquidity,
        'mid_price': mid,
        'implied_probability': prob,
        'spread': spread,
        'price_variation': 0.0,
        'attractiveness_score': round(attractiveness, 4),
    }
