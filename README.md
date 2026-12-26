# Ghazal

Revit MEP shop drawing tools, as a pyRevit extension. Every button only reads the model.

| Panel | Button | What it lists |
|---|---|---|
| Builders Works | Slab Crossings | Pipes that pass a floor level, with the sleeve size |
| Plumbing | Lavatory Check | Hot and cold pipes not 150 mm apart or not centred, for lavatories in the model and its links |
| Electrical | Device Heights | Device heights above their level |
| Precast | Section Status | Sections with their template, dimensions and wall tags |
| QA | Untagged MEP | Ducts, pipes, trays and conduits with no tag in the open view |
| Sheets | Sheet List | Sheets and the views on them |

Shared code is in `MEPTools.extension/lib/meptools`. Sleeve sizes and lavatory spacing are in `rules.py`.

## Install

1. Download this repository to your PC.
2. In Revit, open pyRevit > Settings > Custom Extension Directories and add the downloaded folder.
3. Reload pyRevit. A tab named "MEP Tools" appears.

## Add a script

Put it in `MEPTools.extension/MEP Tools.tab/<Panel>.panel/<Button>.pushbutton/script.py`.

## Test

`python -m unittest discover tests` tests the rules without Revit.
