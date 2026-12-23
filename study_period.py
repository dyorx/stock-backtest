"""Shared study range. Never request an unfinished trading day's prices."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

START_YEAR = 2021
END_YEAR = 2026
YEARS = range(START_YEAR, END_YEAR + 1)

def default_as_of():
    yesterday = datetime.now(ZoneInfo('America/New_York')).date() - timedelta(days=1)
    return min(yesterday.isoformat(), f'{END_YEAR}-12-31')
