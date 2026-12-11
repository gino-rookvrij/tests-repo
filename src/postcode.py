import re

_POSTCODE = re.compile(r"([1-9][0-9]{3})\s*([A-Za-z]{2})")


def normaliseer_postcode(waarde):
    """Geeft een Nederlandse postcode als '1234 AB', of None als hij niet geldig is."""
    if not isinstance(waarde, str):
        return None
    gevonden = _POSTCODE.fullmatch(waarde.strip())
    if not gevonden:
        return None
    return f"{gevonden.group(1)} {gevonden.group(2).upper()}"
