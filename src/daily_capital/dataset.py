"""Load the committed countries dataset."""

import json
from dataclasses import dataclass
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "countries.json"


@dataclass(frozen=True)
class Country:
    name: str
    iso2: str
    capitals: tuple[str, ...]
    note: str | None = None


def load_countries(path: Path = DATA_PATH) -> list[Country]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return [
        Country(
            name=entry["name"],
            iso2=entry["iso2"],
            capitals=tuple(entry["capitals"]),
            note=entry.get("note"),
        )
        for entry in raw["countries"]
    ]
