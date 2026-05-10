import argparse
import logging
from analysis.probability_model import estimate_probability
from analysis.reddit_reader import read_reddit
from analysis.rss_reader import read_rss
from analysis.sentiment import sentiment_label, sentiment_score
from config import settings
from data.database import Market, MarketAnalysis, MarketSnapshot, NewsItem, RedditItem, SentimentScore, init_db
from polymarket.client import PolymarketClient
from polymarket.market_scanner import scan_market
from trading.paper_trader import PaperTrader
from trading.real_trader import execute_real_trade
from trading.risk_manager import RiskInput, RiskManager
from trading.trade_logger import log_trade

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s - %(message)s')
logger = logging.getLogger('main')


def run_observe(session):
    markets = PolymarketClient(settings.polymarket_api_key).get_active_markets()
    scanned = [scan_market(m) for m in markets]
    for m in scanned:
        session.merge(Market(market_id=m['market_id'], question=m['question'], slug=m['slug'], outcomes=str(m['outcomes']), end_date=m['end_date'], is_active=m['is_active']))
        session.add(MarketSnapshot(market_id=m['market_id'], volume=m['volume'], liquidity=m['liquidity'], bid=m['bid'], ask=m['ask'], mid_price=m['mid_price'], implied_probability=m['implied_probability'], spread=m['spread'], attractiveness_score=m['attractiveness_score']))
    session.commit()
    logger.info('Observed %d markets', len(scanned))
    for m in scanned[:5]:
        logger.info('%s | mid=%.3f spread=%.3f vol=%.0f', m['question'][:60], m['mid_price'], m['spread'], m['volume'])
    return scanned


def run_analyze(session):
    scanned = run_observe(session)
    rss = read_rss(settings.rss_feeds)
    keywords = [m['question'].split()[0] for m in scanned if m.get('question')]
    reddit = read_reddit(settings.subreddits, settings.reddit_client_id, settings.reddit_client_secret, settings.reddit_user_agent, keywords)
    for m in scanned:
        related_news = [n for n in rss if m['question'].lower().split()[0] in n['title'].lower()]
        related_reddit = [r for r in reddit if m['question'].lower().split()[0] in r['title'].lower()]
        text_blob = ' '.join([n['title'] + ' ' + n['summary'] for n in related_news] + [r['title'] + ' ' + r['body'] for r in related_reddit])
        s = sentiment_score(text_blob)
        session.add(SentimentScore(market_id=m['market_id'], score=s, label=sentiment_label(s)))
        analysis = estimate_probability(m['implied_probability'], s, m['volume'], m['liquidity'])
        session.add(MarketAnalysis(market_id=m['market_id'], **analysis))
        for n in related_news[:5]:
            session.add(NewsItem(market_id=m['market_id'], **n))
        for r in related_reddit[:5]:
            session.add(RedditItem(market_id=m['market_id'], **r))
    session.commit()
    logger.info('Analysis complete for %d markets', len(scanned))
    return scanned


def run_paper(session):
    scanned = run_analyze(session)
    trader = PaperTrader(settings.initial_paper_capital)
    risk = RiskManager(settings)
    for m in scanned[:20]:
        analysis = estimate_probability(m['implied_probability'], 0.1, m['volume'], m['liquidity'])
        size = risk.size_for_trade(trader.capital)
        ok, reason = risk.allowed(RiskInput(trader.capital, trader.daily_pnl, trader.total_exposure, size, analysis['confidence_score'], analysis['edge'], m['spread'], m['liquidity']))
        if ok:
            pos = trader.open_position(m['market_id'], m['mid_price'], size, analysis['edge'], analysis['confidence_score'])
            if pos:
                log_trade(session, mode='paper', market_id=m['market_id'], side='buy', size=size, entry_price=m['mid_price'], estimated_probability=analysis['estimated_probability'], edge=analysis['edge'], confidence=analysis['confidence_score'], result='open')
        else:
            log_trade(session, mode='paper', market_id=m['market_id'], result='rejected', error_cause=reason)
    logger.info('Paper portfolio capital=%.2f open_positions=%d', trader.capital, len(trader.positions))


def run_live(session):
    scanned = run_analyze(session)
    if not scanned:
        return
    m = scanned[0]
    analysis = estimate_probability(m['implied_probability'], 0.1, m['volume'], m['liquidity'])
    risk = RiskManager(settings)
    size = risk.size_for_trade(settings.initial_paper_capital)
    ok, reason = risk.allowed(RiskInput(settings.initial_paper_capital, 0, 0, size, analysis['confidence_score'], analysis['edge'], m['spread'], m['liquidity']))
    result = execute_real_trade(settings, ok, {'market_id': m['market_id'], 'size': size, 'reason': reason})
    log_trade(session, mode='live', market_id=m['market_id'], size=size, entry_price=m['mid_price'], estimated_probability=analysis['estimated_probability'], edge=analysis['edge'], confidence=analysis['confidence_score'], result=result['status'], error_cause=result.get('reason', ''))
    logger.info('Live mode result: %s', result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['observe', 'analyze', 'paper', 'live'], required=True)
    args = parser.parse_args()
    Session = init_db(settings.database_url)
    with Session() as session:
        if args.mode == 'observe':
            run_observe(session)
        elif args.mode == 'analyze':
            run_analyze(session)
        elif args.mode == 'paper':
            run_paper(session)
        elif args.mode == 'live':
            run_live(session)


if __name__ == '__main__':
    main()
