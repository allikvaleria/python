from datetime import date
from src.date_utils import parse_date, is_weekend, days_between, add_days
import pytest
def test_parse_date_valid():
    d = parse_date("2023-12-01")
    assert d == date(2023,12,1)

def test_parse_date_invalid():
    with pytest.raises(ValueError):
        parse_date("12.01.2023")