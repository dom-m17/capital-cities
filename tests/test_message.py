from daily_capital.dataset import Country, load_countries
from daily_capital.message import format_message

COUNTRIES = load_countries()


def test_single_capital_with_flag():
    france = Country(name="France", iso2="FR", capitals=("Paris",))
    assert format_message(france) == "\U0001F1EB\U0001F1F7 France\nCapital: Paris"


def test_multi_capital_join():
    bolivia = Country(
        name="Bolivia",
        iso2="BO",
        capitals=("Sucre (constitutional)", "La Paz (seat of government)"),
    )
    assert format_message(bolivia) == (
        "\U0001F1E7\U0001F1F4 Bolivia\n"
        "Capitals: Sucre (constitutional), La Paz (seat of government)"
    )


def test_missing_flag_is_omitted_cleanly():
    kosovo = Country(name="Kosovo", iso2="XK", capitals=("Pristina",))
    message = format_message(kosovo)
    assert message == "Kosovo\nCapital: Pristina"
    assert not message.startswith(" ")


def test_all_messages_within_length_budget():
    # Emoji forces UCS-2 (70-char segments); <= 120 chars keeps every
    # message to at most 2 segments.
    for country in COUNTRIES:
        assert len(format_message(country)) <= 120, country
