"""Read-only helpers for the open Revit model."""
from pyrevit import DB, script


def id_number(element_id):
    """ElementId as a number, in Revit 2026 and in older versions."""
    if hasattr(element_id, "Value"):
        return element_id.Value
    return element_id.IntegerValue


def elements(doc, category, view=None):
    """Placed elements of a category, in the whole model or in one view."""
    if view is None:
        collector = DB.FilteredElementCollector(doc)
    else:
        collector = DB.FilteredElementCollector(doc, view.Id)
    return list(collector.OfCategory(category).WhereElementIsNotElementType())


def parameter_text(element, built_in_parameter):
    parameter = element.get_Parameter(built_in_parameter)
    if parameter is None:
        return ""
    return parameter.AsString() or parameter.AsValueString() or ""


def level_heights(doc):
    """(name, elevation) of every level, in internal coordinates."""
    levels = DB.FilteredElementCollector(doc).OfClass(DB.Level)
    return [(level.Name, level.ProjectElevation) for level in levels]


def models_with_links(doc):
    """(document, transform to this model) for the open model and each loaded link."""
    models = [(doc, DB.Transform.Identity)]
    for instance in DB.FilteredElementCollector(doc).OfClass(DB.RevitLinkInstance):
        linked = instance.GetLinkDocument()
        if linked is not None:
            models.append((linked, instance.GetTotalTransform()))
    return models


def print_report(title, columns, rows):
    output = script.get_output()
    output.print_md("## {} ({})".format(title, len(rows)))
    if rows:
        output.print_table(table_data=rows, columns=columns)


def link(element):
    """Clickable element id for a report."""
    return script.get_output().linkify(element.Id)
