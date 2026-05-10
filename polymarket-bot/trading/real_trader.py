import logging

logger = logging.getLogger(__name__)


def execute_real_trade(settings, approved: bool, summary: dict) -> dict:
    logger.info('Trade summary: %s', summary)
    if not settings.real_trading:
        return {'status': 'blocked', 'reason': 'REAL_TRADING=false'}
    if settings.dry_run:
        return {'status': 'blocked', 'reason': 'DRY_RUN=true'}
    if not approved:
        return {'status': 'blocked', 'reason': 'risk checks failed'}
    return {'status': 'simulated_live_order', 'detail': 'API integration placeholder'}
