"""Sous vide heating + pasteurization-hold estimates (stdlib only).

Heating model: slab approximation, minutes ~= 0.09 * thickness_mm^2 for the
core to approach bath temperature (25 mm ~ 56 min, 40 mm ~ 144 min,
50 mm ~ 225 min), x1.5 from frozen. Pasteurization hold bands are rough
notebook estimates only - see README honest limits; they do NOT replace
official pasteurization tables.
"""

DEMO = {"protein": "beef", "thickness_mm": 40, "bath_c": 56.5, "frozen": False}

# Typical bath ranges people use (guidance, not safety approval).
RANGES = {
    "beef": (54.4, 65), "pork": (56, 65), "chicken": (60, 74),
    "fish": (45, 60), "egg": (62, 66), "vegetable": (80, 90),
}


def _num(data, key, lo, hi):
    v = data.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi:
        raise ValueError(f"{key} must be a number between {lo} and {hi}")
    return float(v)


def pasteurize_hold_min(bath_c):
    """Rough hold-after-core-reaches-bath estimate, or None if too cool."""
    if bath_c < 54.4:
        return None
    if bath_c < 57:
        return 180
    if bath_c < 60:
        return 90
    if bath_c < 63:
        return 45
    if bath_c < 66:
        return 25
    return 10


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    protein = str(data.get("protein", "")).lower()
    if protein not in RANGES:
        raise ValueError("protein must be one of: " + ", ".join(sorted(RANGES)))
    thickness = _num(data, "thickness_mm", 5, 120)
    bath = _num(data, "bath_c", 30, 95)
    frozen = bool(data.get("frozen"))
    heat_min = round(0.09 * thickness * thickness * (1.5 if frozen else 1.0))
    hold = pasteurize_hold_min(bath)
    warnings = []
    lo, hi = RANGES[protein]
    if bath < 54.4 and protein not in ("fish", "vegetable"):
        warnings.append(
            "DANGER: bath below 54.4 C - bacteria can multiply instead of dying. "
            "Do not hold food here; this is not pasteurization.")
    if protein == "chicken" and bath < 60:
        warnings.append(
            "Poultry below 60 C needs very long, verified pasteurization holds; "
            "most home guidance uses 60 C or above. Consult an official table.")
    if protein == "fish" and bath < 54.4:
        warnings.append(
            "Low-temperature fish is not pasteurized: serve immediately, use "
            "sushi-grade sourcing, and never hold or store it warm.")
    if bath < lo or bath > hi:
        warnings.append(f"Bath {bath:g} C is outside the usual {lo:g}-{hi:g} C range for {protein}.")
    total = heat_min + hold if hold is not None else None
    if total is not None and total > 240:
        warnings.append(
            "Total time over 4 hours: plan carefully, keep the bath covered "
            "(evaporation), and chill leftovers fast in an ice bath.")
    return {
        "protein": protein, "thickness_mm": thickness, "bath_c": bath,
        "bath_f": round(bath * 9 / 5 + 32, 1), "frozen": frozen,
        "heat_to_core_min": heat_min,
        "pasteurize_hold_min": hold if hold is not None else "not pasteurizing",
        "total_min": total if total is not None else "unsafe / not applicable",
        "usual_range_c": f"{lo:g}-{hi:g}",
        "safety": [
            "verify bath temperature with a calibrated thermometer",
            "bags fully submerged, no air pockets",
            "chill leftovers fast in an ice bath, then refrigerate",
            "official pasteurization tables override this notebook",
        ],
        "warnings": warnings,
    }
