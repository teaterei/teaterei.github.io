from trading.paper_trader import PaperTrader


def test_open_position_updates_capital():
    t = PaperTrader(100)
    pos = t.open_position('m1', 0.5, 10, 0.1, 0.8)
    assert pos is not None
    assert t.capital == 95
