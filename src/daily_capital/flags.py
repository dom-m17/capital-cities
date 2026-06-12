"""Flag emoji generation, gated on iOS keyboard availability.

The iOS keyboard ships a flag for every officially-assigned ISO 3166-1
alpha-2 code, so the allowlist is exactly that set (generated into
_iso_codes.py by scripts/generate_iso_codes.py). Codes outside it
(e.g. Kosovo's unofficial XK) get no flag and the message simply
omits it.
"""

from ._iso_codes import OFFICIALLY_ASSIGNED

IOS_KEYBOARD_FLAGS: frozenset[str] = OFFICIALLY_ASSIGNED

_REGIONAL_INDICATOR_OFFSET = 0x1F1E6 - ord("A")


def flag_emoji(iso2: str) -> str | None:
    code = iso2.upper()
    if code not in IOS_KEYBOARD_FLAGS:
        return None
    return "".join(chr(ord(c) + _REGIONAL_INDICATOR_OFFSET) for c in code)
