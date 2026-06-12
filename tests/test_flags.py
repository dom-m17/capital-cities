import pycountry

from daily_capital.flags import IOS_KEYBOARD_FLAGS, flag_emoji


def test_france():
    assert flag_emoji("FR") == "\U0001F1EB\U0001F1F7"


def test_united_kingdom():
    assert flag_emoji("GB") == "\U0001F1EC\U0001F1E7"


def test_lowercase_input():
    assert flag_emoji("gb") == "\U0001F1EC\U0001F1E7"


def test_unassigned_code_returns_none():
    assert flag_emoji("XK") is None


def test_allowlist_matches_officially_assigned_iso_codes():
    assert IOS_KEYBOARD_FLAGS == frozenset(
        country.alpha_2 for country in pycountry.countries
    )
