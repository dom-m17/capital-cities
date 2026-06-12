# Capital Cities Daily SMS

Texts you one country a day — name, capital city, and flag emoji — at
~7:47am UK time, every day, for free.

```
🇫🇷 France
Capital: Paris
```

**How it works:** a GitHub Actions scheduled workflow runs a small Python
script that picks the country deterministically from the date
(`days since 2026-06-15, modulo 195`) and sends it via Twilio. The
country list is shuffled once and committed, so the order feels random
but never repeats until all 195 countries (193 UN members + Vatican City
+ Palestine) have appeared. There is no database and no server — the
whole state is [data/countries.json](data/countries.json) plus the date.

## Setup (one time, ~15 minutes)

### 1. Twilio account

1. Sign up at [twilio.com](https://www.twilio.com/try-twilio) **using the
   +44 mobile you want to receive the texts on** — the trial can only
   send to verified numbers, and your signup number is verified
   automatically.
2. In the Console, **get a trial phone number** (Phone Numbers → Manage →
   Buy a number; it's free on trial).
3. From the Console dashboard, copy your **Account SID** and **Auth Token**.

### 2. GitHub repository

1. Create a repo (private is fine — a daily 1-minute job uses ~31 of the
   2,000 free monthly minutes) and push this code.
2. Add four secrets under **Settings → Secrets and variables → Actions**:

   | Secret | Value |
   |---|---|
   | `TWILIO_ACCOUNT_SID` | from the Console dashboard |
   | `TWILIO_AUTH_TOKEN` | from the Console dashboard |
   | `TWILIO_FROM` | your Twilio trial number, E.164 (e.g. `+1844…`) |
   | `SMS_TO_NUMBER` | your mobile, E.164 (e.g. `+447700900123`) |

### 3. Test it

In the **Actions** tab → `daily-capital-sms` → **Run workflow**:

1. First with `dry_run` ticked (the default) — check the log shows the
   right country and message.
2. Then untick `dry_run` — a real text arrives. On trial it carries a
   *"Sent from your Twilio trial account"* prefix; that disappears when
   you upgrade.

After that, it runs itself every morning.

## Costs

- **Hosting: $0 forever** (GitHub Actions free tier).
- **SMS: free for the first months** on Twilio trial credit. When it
  runs out, upgrade the account (add a card) and switch `TWILIO_FROM`
  to an alphanumeric sender ID such as `Capitals` (free in the UK — no
  rented number, no carrier registration): ongoing cost ≈ **£1.50/month**.

## Operational notes

- **Delivery time** is ~7:47am UK year-round: two crons fire (06:47 and
  07:47 UTC) and the script sends on exactly the one matching the current
  BST/GMT offset. GitHub's scheduler can add 5–30 minutes of delay.
- **Keepalive:** GitHub disables scheduled workflows after 60 days
  without repo activity; the workflow re-enables itself on every run via
  the API, so this never triggers. As a safety net, don't ignore any
  "scheduled workflow disabled" email from GitHub — if the workflow ever
  stops, re-enable it in the Actions tab.
- **Failures email you:** the script exits non-zero if Twilio rejects
  the send (e.g. trial credit exhausted), and GitHub emails the workflow
  author automatically on failed runs.
- **Re-runs are safe:** the same date always produces the same country,
  so a duplicate run just sends the same message twice at worst.
- **Don't reorder `data/countries.json`** — the daily pick is positional.
  Regenerate only via `scripts/generate_dataset.py` (append-only edits),
  or accept that the cycle re-phases.

## Development

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest                                        # full suite
PYTHONPATH=src python -m daily_capital.main --dry-run
PYTHONPATH=src python -m daily_capital.main --dry-run --date 2026-12-25
```

Without the four Twilio environment variables the script always falls
back to dry-run, so nothing can be sent accidentally from a dev machine.
