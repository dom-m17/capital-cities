import json
import re

import pycountry

from daily_capital.dataset import DATA_PATH, load_countries
from daily_capital.flags import IOS_KEYBOARD_FLAGS

COUNTRIES = load_countries()


def test_exactly_195_countries():
    assert len(COUNTRIES) == 195


def test_iso_codes_unique_and_well_formed():
    codes = [c.iso2 for c in COUNTRIES]
    assert len(set(codes)) == len(codes)
    assert all(re.fullmatch(r"[A-Z]{2}", code) for code in codes)


def test_iso_codes_officially_assigned():
    for country in COUNTRIES:
        assert pycountry.countries.get(alpha_2=country.iso2) is not None, country


def test_names_unique():
    names = [c.name for c in COUNTRIES]
    assert len(set(names)) == len(names)


def test_capitals_non_empty():
    for country in COUNTRIES:
        assert country.capitals, country
        assert all(capital.strip() for capital in country.capitals), country


def test_every_country_has_an_ios_flag():
    # The "skip the flag" rule should never fire for the shipped dataset.
    for country in COUNTRIES:
        assert country.iso2 in IOS_KEYBOARD_FLAGS, country


def test_shuffle_seed_recorded():
    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert raw["shuffle_seed"] == 20260612
    assert raw["version"] == 1
