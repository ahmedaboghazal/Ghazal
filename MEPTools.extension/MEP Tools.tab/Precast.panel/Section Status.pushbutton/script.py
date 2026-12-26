"""List sections with their view template and how many dimensions and wall tags each has."""
from pyrevit import DB, revit

from meptools.model import elements, link, print_report

doc = revit.doc


def section_status(document):
    rows = []
    for view in DB.FilteredElementCollector(document).OfClass(DB.ViewSection):
        if view.IsTemplate or view.ViewType != DB.ViewType.Section:
            continue
        template = document.GetElement(view.ViewTemplateId)
        dimensions = len(elements(document, DB.BuiltInCategory.OST_Dimensions, view))
        tags = len(elements(document, DB.BuiltInCategory.OST_WallTags, view))
        rows.append([link(view), view.Name,
                     template.Name if template is not None else "none",
                     dimensions, tags])
    return sorted(rows, key=lambda row: row[1])


print_report("Sections",
             ["View", "Name", "Template", "Dimensions", "Wall tags"],
             section_status(doc))
