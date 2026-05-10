class PaperTrader:
    def __init__(self, initial_capital: float):
        self.capital = initial_capital
        self.total_exposure = 0.0
        self.daily_pnl = 0.0
        self.positions = []

    def open_position(self, market_id: str, price: float, size: float, edge: float, confidence: float):
        cost = price * size
        if cost > self.capital:
            return None
        self.capital -= cost
        self.total_exposure += cost
        pos = {'market_id': market_id, 'entry_price': price, 'size': size, 'edge': edge, 'confidence': confidence}
        self.positions.append(pos)
        return pos
