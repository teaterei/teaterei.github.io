POSITIVE = {'up', 'gain', 'win', 'growth', 'beat', 'approve'}
NEGATIVE = {'down', 'loss', 'fail', 'decline', 'risk', 'crisis'}


def sentiment_score(text: str) -> float:
    words = set((text or '').lower().split())
    pos = len(words & POSITIVE)
    neg = len(words & NEGATIVE)
    total = max(pos + neg, 1)
    return (pos - neg) / total


def sentiment_label(score: float) -> str:
    if score > 0.2:
        return 'positive'
    if score < -0.2:
        return 'negative'
    return 'neutral'
