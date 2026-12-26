"""List pipes that pass a floor level, with the sleeve size for each system.

Uses level heights, not the slabs themselves, so it does not check slab openings or beams.
"""
from pyrevit import DB, revit

from meptools.model import elements, level_heights, link, parameter_text, print_report
from meptools.rules import has_slab, levels_crossed, sleeve_size

doc = revit.doc


def slab_crossings(document):
    levels = [level for level in level_heights(document) if has_slab(level[0])]
    rows = []
    for pipe in elements(document, DB.BuiltInCategory.OST_PipeCurves):
        curve = getattr(pipe.Location, "Curve", None)
        if curve is None:
            continue
        crossed = levels_crossed(curve.GetEndPoint(0).Z, curve.GetEndPoint(1).Z, levels)
        if not crossed:
            continue
        system = parameter_text(
            pipe, DB.BuiltInParameter.RBS_DUCT_PIPE_SYSTEM_ABBREVIATION_PARAM)
        size = parameter_text(pipe, DB.BuiltInParameter.RBS_CALCULATED_SIZE)
        rows.append([link(pipe), system, size, ", ".join(crossed),
                     sleeve_size(system) or "no rule"])
    return rows


print_report("Pipes through floor levels",
             ["Pipe", "System", "Pipe size", "Levels", "Sleeve (mm)"],
             slab_crossings(doc))
