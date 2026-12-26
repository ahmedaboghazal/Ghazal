"""Check that lavatory hot and cold connectors are 150 mm apart and centred.

Measures the connectors of each lavatory family, not pipes that are not joined to them.
"""
from pyrevit import DB, revit

from meptools.model import elements, link, print_report
from meptools.rules import lavatory_problems, to_mm

NAME_WORDS = ("lavator", "basin")

doc = revit.doc


def is_lavatory(fixture):
    if not isinstance(fixture, DB.FamilyInstance):
        return False
    name = fixture.Symbol.FamilyName.lower()
    return any(word in name for word in NAME_WORDS)


def water_offsets(fixture):
    """Sideways offsets in mm from the family origin: (hot, cold), None when missing."""
    hot = cold = None
    manager = fixture.MEPModel.ConnectorManager if fixture.MEPModel else None
    if manager is None:
        return hot, cold
    origin = fixture.Location.Point
    for connector in manager.Connectors:
        if connector.Domain != DB.Domain.DomainPiping:
            continue
        offset = to_mm((connector.Origin - origin).DotProduct(fixture.HandOrientation))
        if connector.PipeSystemType == DB.Plumbing.PipeSystemType.DomesticHotWater:
            hot = offset
        elif connector.PipeSystemType == DB.Plumbing.PipeSystemType.DomesticColdWater:
            cold = offset
    return hot, cold


def check_lavatories(document):
    rows = []
    for fixture in elements(document, DB.BuiltInCategory.OST_PlumbingFixtures):
        if not is_lavatory(fixture):
            continue
        hot, cold = water_offsets(fixture)
        if hot is None or cold is None:
            problems = ["hot or cold connector missing"]
        else:
            problems = lavatory_problems(hot, cold)
        rows.append([link(fixture), fixture.Symbol.FamilyName,
                     "; ".join(problems) or "OK"])
    return rows


print_report("Lavatories", ["Lavatory", "Family", "Result"], check_lavatories(doc))
