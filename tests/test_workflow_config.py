import re
from pathlib import Path

from daily_capital.main import CRON_DURING_BST, CRON_DURING_GMT

WORKFLOW = (
    Path(__file__).resolve().parents[1] / ".github" / "workflows" / "daily-sms.yml"
)


def test_workflow_crons_match_dst_gate_constants():
    # The DST gate compares TRIGGER_CRON byte-for-byte against these
    # constants; if the YAML and main.py drift apart, every run would
    # either skip or fail.
    crons = re.findall(r'-\s*cron:\s*"([^"]+)"', WORKFLOW.read_text())
    assert sorted(crons) == sorted((CRON_DURING_BST, CRON_DURING_GMT))
