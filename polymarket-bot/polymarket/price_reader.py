
def mid_price(bid: float, ask: float) -> float:
    if bid > 0 and ask > 0:
        return (bid + ask) / 2
    return max(bid, ask, 0.0)


def implied_probability(price: float) -> float:
    return min(max(price, 0.0), 1.0)
