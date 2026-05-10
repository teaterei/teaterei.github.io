def compute_performance(trades: list[dict]) -> dict:
    n = len(trades)
    wins = sum(1 for t in trades if t.get('pnl', 0) > 0)
    losses = sum(1 for t in trades if t.get('pnl', 0) < 0)
    total = sum(t.get('pnl', 0) for t in trades)
    return {
        'num_trades': n,
        'wins': wins,
        'losses': losses,
        'win_rate': wins / n if n else 0,
        'net_pnl': total,
    }
