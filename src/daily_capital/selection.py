"""Deterministic, stateless country-of-the-day selection."""

from datetime import date

from .dataset import Country

# Frozen forever: changing this (or the dataset order/length) re-phases
# the cycle, causing repeats or skips.
EPOCH = date(2026, 6, 15)


def country_for_date(d: date, countries: list[Country]) -> Country:
    return countries[(d - EPOCH).days % len(countries)]
