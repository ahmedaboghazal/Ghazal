"""List ducts, pipes, cable trays and conduits in the open view that have no tag."""
from pyrevit import DB, revit

from meptools.model import elements, id_number, link, print_report

CATEGORIES = (
    DB.BuiltInCategory.OST_DuctCurves,
    DB.BuiltInCategory.OST_PipeCurves,
    DB.BuiltInCategory.OST_CableTray,
    DB.BuiltInCategory.OST_Conduit,
)

doc = revit.doc


def tagged_ids(document, view):
    tagged = set()
    for tag in DB.FilteredElementCollector(document, view.Id).OfClass(DB.IndependentTag):
        for element_id in tag.GetTaggedLocalElementIds():
            tagged.add(id_number(element_id))
    return tagged


def untagged_elements(document, view):
    tagged = tagged_ids(document, view)
    rows = []
    for category in CATEGORIES:
        for element in elements(document, category, view):
            if id_number(element.Id) not in tagged:
                rows.append([link(element), element.Category.Name, element.Name])
    return rows


print_report("Untagged in " + doc.ActiveView.Name,
             ["Element", "Category", "Type"],
             untagged_elements(doc, doc.ActiveView))
