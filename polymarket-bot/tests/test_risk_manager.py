from config import settings
from trading.risk_manager import RiskInput, RiskManager


def test_risk_reject_low_confidence():
    r = RiskManager(settings)
    ok, _ = r.allowed(RiskInput(1000, 0, 0, 5, 0.1, 0.2, 0.01, 1000))
    assert not ok
