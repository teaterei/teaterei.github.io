import logging
from typing import Any
import httpx

logger = logging.getLogger(__name__)


class PolymarketClient:
    BASE_URL = 'https://gamma-api.polymarket.com'

    def __init__(self, api_key: str = ''):
        self.api_key = api_key

    def get_active_markets(self, limit: int = 100) -> list[dict[str, Any]]:
        params = {'active': 'true', 'closed': 'false', 'limit': limit}
        headers = {'Authorization': f'Bearer {self.api_key}'} if self.api_key else {}
        try:
            with httpx.Client(timeout=20.0) as client:
                resp = client.get(f'{self.BASE_URL}/markets', params=params, headers=headers)
                resp.raise_for_status()
                data = resp.json()
        except Exception as exc:
            logger.exception('Failed to fetch markets: %s', exc)
            return []

        out = []
        for m in data:
            out.append({
                'market_id': str(m.get('id', '')),
                'question': m.get('question', ''),
                'slug': m.get('slug', ''),
                'outcomes': m.get('outcomes', []),
                'prices': m.get('outcomePrices', []),
                'volume': float(m.get('volume', 0.0) or 0.0),
                'liquidity': float(m.get('liquidity', 0.0) or 0.0),
                'end_date': m.get('endDate', ''),
                'is_active': bool(m.get('active', False)),
                'bid': float(m.get('bestBid', 0.0) or 0.0),
                'ask': float(m.get('bestAsk', 0.0) or 0.0),
            })
        return out
