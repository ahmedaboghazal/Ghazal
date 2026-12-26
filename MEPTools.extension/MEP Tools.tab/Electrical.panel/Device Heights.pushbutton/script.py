"""List electrical devices with their height above their level, for precast box setting out."""
from pyrevit import DB, revit

from meptools.model import elements, link, print_report
from meptools.rules import to_mm

CATEGORIES = (
    DB.BuiltInCategory.OST_ElectricalFixtures,
    DB.BuiltInCategory.OST_LightingDevices,
    DB.BuiltInCategory.OST_DataDevices,
    DB.BuiltInCategory.OST_CommunicationDevices,
    DB.BuiltInCategory.OST_FireAlarmDevices,
)

doc = revit.doc


def device_level(document, device):
    """The device's own level, or its schedule level when it is hosted on a face."""
    level = document.GetElement(device.LevelId)
    if level is None:
        parameter = device.get_Parameter(DB.BuiltInParameter.INSTANCE_SCHEDULE_ONLY_LEVEL_PARAM)
        level = document.GetElement(parameter.AsElementId()) if parameter else None
    return level


def device_heights(document):
    rows = []
    for category in CATEGORIES:
        for device in elements(document, category):
            point = getattr(device.Location, "Point", None)
            if point is None:
                continue
            level = device_level(document, device)
            height = "no level"
            if level is not None:
                height = "{:.0f}".format(to_mm(point.Z - level.ProjectElevation))
            rows.append([link(device), device.Category.Name, device.Name,
                         level.Name if level is not None else "", height])
    return rows


print_report("Electrical devices",
             ["Device", "Category", "Type", "Level", "Height (mm)"],
             device_heights(doc))
