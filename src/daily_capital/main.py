"""CLI entry point.

Usage: python -m daily_capital.main [--dry-run] [--date YYYY-MM-DD]
"""

import argparse
import os
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from . import sms
from .dataset import load_countries
from .message import format_message
from .selection import country_for_date

LONDON = ZoneInfo("Europe/London")

# Two crons fire daily; exactly one corresponds to ~07:47 London time
# depending on whether the UK is on BST (UTC+1) or GMT.
CRON_DURING_BST = "47 6 * * *"
CRON_DURING_GMT = "47 7 * * *"


def expected_cron(now_london: datetime) -> str:
    if now_london.utcoffset() == timedelta(hours=1):
        return CRON_DURING_BST
    return CRON_DURING_GMT


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Send the daily capital-city SMS.")
    parser.add_argument(
        "--dry-run", action="store_true", help="print the message instead of sending"
    )
    parser.add_argument(
        "--date", help="override today's date (YYYY-MM-DD), implies no DST gate"
    )
    args = parser.parse_args(argv)

    now_london = datetime.now(LONDON)

    # DST gate: decided by which cron fired (schedule identity), not by
    # wall-clock, so GitHub's cron delays can't skip or double a day.
    # A --date override is a deliberate backfill/preview and bypasses it.
    trigger = os.environ.get("TRIGGER_CRON", "")
    if trigger and not args.date:
        if trigger not in (CRON_DURING_BST, CRON_DURING_GMT):
            print(
                f"Unrecognized TRIGGER_CRON '{trigger}': the workflow crons and "
                "the constants in main.py have drifted apart.",
                file=sys.stderr,
            )
            return 1
        wanted = expected_cron(now_london)
        if trigger != wanted:
            print(
                f"Skipping: triggered by cron '{trigger}', but today's London "
                f"UTC offset belongs to '{wanted}'."
            )
            return 0

    target_date = date.fromisoformat(args.date) if args.date else now_london.date()
    country = country_for_date(target_date, load_countries())
    body = format_message(country)

    dry_run = args.dry_run
    if not dry_run and not sms.have_credentials():
        if trigger:
            # A real scheduled send must not silently turn into a dry run:
            # fail the job so GitHub emails the user.
            print(
                "Twilio environment variables missing on a scheduled run - "
                "check the repository secrets.",
                file=sys.stderr,
            )
            return 1
        print("Twilio environment variables missing - falling back to dry run.")
        dry_run = True

    if dry_run:
        print(f"[dry-run] {target_date.isoformat()} -> {country.name} ({country.iso2})")
        print(body)
        return 0

    sms.send_sms(body)
    return 0


if __name__ == "__main__":
    sys.exit(main())
