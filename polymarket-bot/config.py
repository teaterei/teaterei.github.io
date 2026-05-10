from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

    polymarket_api_key: str = Field(default='')
    polymarket_secret: str = Field(default='')

    reddit_client_id: str = Field(default='')
    reddit_client_secret: str = Field(default='')
    reddit_user_agent: str = Field(default='')

    database_url: str = Field(default='sqlite:///polymarket_bot.db')

    dry_run: bool = Field(default=True)
    real_trading: bool = Field(default=False)

    initial_paper_capital: float = Field(default=1000.0)
    max_position_size: float = Field(default=10.0)
    max_daily_loss: float = Field(default=25.0)
    max_portfolio_exposure: float = Field(default=100.0)
    risk_per_trade: float = Field(default=0.01)

    min_edge: float = Field(default=0.05)
    min_confidence: float = Field(default=0.70)
    max_spread: float = Field(default=0.08)
    min_liquidity: float = Field(default=500.0)

    rss_feeds: list[str] = [
        'https://www.reutersagency.com/feed/?best-topics=business-finance&post_type=best',
        'https://rss.nytimes.com/services/xml/rss/nyt/World.xml',
    ]
    subreddits: list[str] = ['politics', 'worldnews', 'economics']


settings = Settings()
