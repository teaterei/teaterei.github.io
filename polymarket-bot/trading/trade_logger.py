from data.database import TradeLog


def log_trade(session, **kwargs):
    row = TradeLog(**kwargs)
    session.add(row)
    session.commit()
    return row
