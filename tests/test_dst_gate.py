from datetime import datetime, timezone

from daily_capital.main import (
    CRON_DURING_BST,
    CRON_DURING_GMT,
    LONDON,
    expected_cron,
)

CRON_FIRE_TIMES_UTC = {CRON_DURING_BST: (6, 47), CRON_DURING_GMT: (7, 47)}


def sending_crons(year: int, month: int, day: int) -> list[str]:
    """Which of the two daily cron firings would pass the DST gate."""
    sending = []
    for cron, (hour, minute) in CRON_FIRE_TIMES_UTC.items():
        fire_utc = datetime(year, month, day, hour, minute, tzinfo=timezone.utc)
        if expected_cron(fire_utc.astimezone(LONDON)) == cron:
            sending.append(cron)
    return sending


def test_summer_belongs_to_early_cron():
    july = datetime(2026, 7, 15, 7, 47, tzinfo=LONDON)
    assert expected_cron(july) == CRON_DURING_BST


def test_winter_belongs_to_late_cron():
    january = datetime(2026, 1, 15, 7, 47, tzinfo=LONDON)
    assert expected_cron(january) == CRON_DURING_GMT


def test_exactly_one_cron_sends_on_any_day():
    for ymd in (
        (2026, 3, 29),  # day BST starts
        (2026, 10, 25),  # day GMT returns
        (2026, 6, 12),
        (2026, 12, 25),
        (2027, 1, 1),
        (2027, 7, 1),
    ):
        assert len(sending_crons(*ymd)) == 1, ymd
