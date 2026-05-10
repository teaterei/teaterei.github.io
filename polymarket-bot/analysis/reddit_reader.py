import praw


def read_reddit(subreddits: list[str], client_id: str, client_secret: str, user_agent: str, keywords: list[str]) -> list[dict]:
    if not (client_id and client_secret and user_agent):
        return []
    reddit = praw.Reddit(client_id=client_id, client_secret=client_secret, user_agent=user_agent)
    rows = []
    for sub in subreddits:
        sr = reddit.subreddit(sub)
        for kw in keywords[:5]:
            for post in sr.search(kw, limit=5):
                rows.append({
                    'title': post.title,
                    'score': int(post.score),
                    'num_comments': int(post.num_comments),
                    'body': post.selftext or '',
                    'created_utc': float(post.created_utc),
                    'subreddit': sub,
                })
    return rows
