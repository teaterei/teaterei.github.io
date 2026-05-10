from dataclasses import dataclass


@dataclass
class RiskInput:
    capital: float
    daily_pnl: float
    total_exposure: float
    position_size: float
    confidence: float
    edge: float
    spread: float
    liquidity: float


class RiskManager:
    def __init__(self, cfg):
        self.cfg = cfg

    def allowed(self, r: RiskInput) -> tuple[bool, str]:
        if r.daily_pnl <= -self.cfg.max_daily_loss:
            return False, 'daily loss limit reached'
        if r.total_exposure + r.position_size > self.cfg.max_portfolio_exposure:
            return False, 'portfolio exposure exceeded'
        if r.position_size > self.cfg.max_position_size:
            return False, 'position too large'
        if r.confidence < self.cfg.min_confidence:
            return False, 'confidence too low'
        if r.edge < self.cfg.min_edge:
            return False, 'edge too low'
        if r.spread > self.cfg.max_spread:
            return False, 'spread too high'
        if r.liquidity < self.cfg.min_liquidity:
            return False, 'liquidity too low'
        if r.capital <= 0:
            return False, 'no capital left'
        return True, 'ok'

    def size_for_trade(self, capital: float) -> float:
        return min(capital * self.cfg.risk_per_trade, self.cfg.max_position_size)
