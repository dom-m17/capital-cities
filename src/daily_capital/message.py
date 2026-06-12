"""SMS body formatting."""

from .dataset import Country
from .flags import flag_emoji


def format_message(country: Country) -> str:
    flag = flag_emoji(country.iso2)
    title = f"{flag} {country.name}" if flag else country.name
    label = "Capital" if len(country.capitals) == 1 else "Capitals"
    return f"{title}\n{label}: {', '.join(country.capitals)}"
