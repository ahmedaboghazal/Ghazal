"""Project-independent rules and arithmetic. No Revit imports, so it can be tested outside Revit."""

MM_PER_FOOT = 304.8

# Sleeve diameter in mm for each pipe system abbreviation.
SLEEVE_SIZES = {
    "REF": 75,
    "VP": 75,
    "CDP": 75,
    "CDR": 75,
    "FD": 110,
    "TD": 110,
    "SP": 160,
    "RWP": 160,
}

LAVATORY_PIPE_SPACING = 150


def to_mm(feet):
    return feet * MM_PER_FOOT


def sleeve_size(abbreviation):
    """Sleeve diameter in mm, or None when the system has no rule."""
    return SLEEVE_SIZES.get((abbreviation or "").strip().upper())


def levels_crossed(z_start, z_end, levels):
    """Names of the levels strictly between two heights. levels is a list of (name, elevation)."""
    low, high = min(z_start, z_end), max(z_start, z_end)
    ordered = sorted(levels, key=lambda level: level[1])
    return [name for name, elevation in ordered if low < elevation < high]


def lavatory_problems(hot, cold, spacing=LAVATORY_PIPE_SPACING, tolerance=2):
    """Compare hot and cold offsets in mm, measured sideways from the lavatory centre."""
    problems = []
    actual = abs(hot - cold)
    if abs(actual - spacing) > tolerance:
        problems.append("spacing {:.0f}, expected {:.0f}".format(actual, spacing))
    off_centre = abs(hot + cold) / 2.0
    if off_centre > tolerance:
        problems.append("off centre by {:.0f}".format(off_centre))
    return problems
