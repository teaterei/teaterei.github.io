def estimate_probability(market_probability: float, sentiment: float, volume: float, liquidity: float, trend: float = 0.0) -> dict:
    signal = 0.5 * sentiment + 0.2 * trend + min(volume / 100000, 0.2) + min(liquidity / 100000, 0.1)
    estimated = min(max(market_probability + signal * 0.1, 0.01), 0.99)
    edge = estimated - market_probability
    confidence = min(max(0.5 + abs(sentiment) * 0.3 + (liquidity / 1000000), 0.0), 1.0)
    return {
        'estimated_probability': estimated,
        'market_probability': market_probability,
        'edge': edge,
        'confidence_score': confidence,
    }
