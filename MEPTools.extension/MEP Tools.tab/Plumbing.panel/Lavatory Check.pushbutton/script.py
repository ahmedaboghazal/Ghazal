"""Check that lavatory hot and cold pipes are 150 mm apart and centred.

Finds lavatories in the open model and in its links, then measures the nearest
hot and cold pipe ends sideways from the lavatory centre.
"""
from pyrevit import DB, revit

from meptools.model import (
    elements, id_number, models_with_links, parameter_text, print_report)
from meptools.rules import lavatory_problems, nearest, to_mm

NAME_WORDS = ("lavator", "basin", "cloakroom")
HOT, COLD = "HWS", "CWS"
SEARCH_DISTANCE = 400

doc = revit.doc


def lavatories(document):
    """(element, centre, sideways direction) of each lavatory, in this model's coordinates."""
    found = []
    for model, transform in models_with_links(document):
        for fixture in elements(model, DB.BuiltInCategory.OST_PlumbingFixtures):
            if not isinstance(fixture, DB.FamilyInstance):
                continue
            name = fixture.Symbol.FamilyName.lower()
            if any(word in name for word in NAME_WORDS):
                found.append((fixture, transform.OfPoint(fixture.Location.Point),
                              transform.OfVector(fixture.HandOrientation)))
    return found


def pipe_ends(document, abbreviation):
    ends = []
    for category in (DB.BuiltInCategory.OST_PipeCurves, DB.BuiltInCategory.OST_FlexPipeCurves):
        for pipe in elements(document, category):
            system = parameter_text(
                pipe, DB.BuiltInParameter.RBS_DUCT_PIPE_SYSTEM_ABBREVIATION_PARAM)
            if abbreviation not in system:
                continue
            for connector in pipe.ConnectorManager.Connectors:
                if connector.ConnectorType == DB.ConnectorType.End:
                    ends.append(connector.Origin)
    return ends


def sideways_offset(centre, direction, ends):
    """Offset in mm of the nearest pipe end, or None when none is close."""
    end = nearest([(to_mm(centre.DistanceTo(point)), point) for point in ends],
                  SEARCH_DISTANCE)
    if end is None:
        return None
    return to_mm((end - centre).DotProduct(direction))


def check_lavatories(document):
    hot_ends, cold_ends = pipe_ends(document, HOT), pipe_ends(document, COLD)
    rows = []
    for fixture, centre, direction in lavatories(document):
        hot = sideways_offset(centre, direction, hot_ends)
        cold = sideways_offset(centre, direction, cold_ends)
        if hot is None or cold is None:
            rows.append([id_number(fixture.Id), fixture.Symbol.FamilyName, "", "",
                         "no hot or cold pipe within {} mm".format(SEARCH_DISTANCE)])
            continue
        rows.append([id_number(fixture.Id), fixture.Symbol.FamilyName,
                     "{:.0f}".format(abs(hot)), "{:.0f}".format(abs(cold)),
                     "; ".join(lavatory_problems(hot, cold)) or "OK"])
    return rows


print_report("Lavatories", ["Lavatory", "Family", "Hot (mm)", "Cold (mm)", "Result"],
             check_lavatories(doc))
