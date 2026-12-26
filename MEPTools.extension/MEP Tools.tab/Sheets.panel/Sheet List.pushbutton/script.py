"""List sheets with the views placed on them."""
from pyrevit import DB, revit

from meptools.model import link, print_report

doc = revit.doc


def sheet_list(document):
    rows = []
    for sheet in DB.FilteredElementCollector(document).OfClass(DB.ViewSheet):
        if sheet.IsPlaceholder:
            continue
        views = [document.GetElement(view_id).Name for view_id in sheet.GetAllPlacedViews()]
        rows.append([link(sheet), sheet.SheetNumber, sheet.Name,
                     ", ".join(sorted(views)) or "empty"])
    return sorted(rows, key=lambda row: row[1])


print_report("Sheets", ["Sheet", "Number", "Name", "Views"], sheet_list(doc))
