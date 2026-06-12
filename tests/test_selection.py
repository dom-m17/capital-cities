from datetime import timedelta

from daily_capital.dataset import load_countries
from daily_capital.selection import EPOCH, country_for_date

COUNTRIES = load_countries()


def test_pinned_epoch_country():
    # Regression pin: the committed shuffle order must never change.
    assert country_for_date(EPOCH, COUNTRIES).name == "Nepal"


def test_full_cycle_covers_every_country_once():
    names = [
        country_for_date(EPOCH + timedelta(days=i), COUNTRIES).name
        for i in range(len(COUNTRIES))
    ]
    assert len(names) == 195
    assert sorted(names) == sorted(c.name for c in COUNTRIES)


def test_cycle_wraps():
    assert country_for_date(
        EPOCH + timedelta(days=len(COUNTRIES)), COUNTRIES
    ) == country_for_date(EPOCH, COUNTRIES)


def test_dates_before_epoch_are_safe():
    assert (
        country_for_date(EPOCH - timedelta(days=1), COUNTRIES) == COUNTRIES[-1]
    )
