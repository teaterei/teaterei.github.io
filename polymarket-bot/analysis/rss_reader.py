import feedparser


def read_rss(feeds: list[str]) -> list[dict]:
    items = []
    for feed_url in feeds:
        parsed = feedparser.parse(feed_url)
        for e in parsed.entries[:20]:
            items.append({
                'title': getattr(e, 'title', ''),
                'summary': getattr(e, 'summary', ''),
                'link': getattr(e, 'link', ''),
                'published_at': getattr(e, 'published', ''),
                'source': feed_url,
            })
    return items
