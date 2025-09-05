from datetime import datetime, timedelta
import pytest
def parse_date(date_srt):
    return datetime.strptime(date_srt, "%Y-%m-%d").date()

def is_weekend(date):
    return date.weekday() >= 5

def days_between(start_date, end_date):
    return abs((end_date - start_date).dats)

def add_days(date,days):
    return date + timedelta(days=days)