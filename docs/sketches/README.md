# Project 4 app sketch

I expanded the original text outline into these drawings after feedback. They show the page layout, navigation and shared controls in my app. Both drawings are also included near the start of the [notebook](../../notebooks/IND320_assignment4.ipynb) and its [PDF](../../pdfs/IND320_project_4_notebook.pdf).

## Page layout and navigation

The sidebar groups the pages by task. Reservoir data has three tabs, so the table, plot and area guide use the same selected period.

![Sidebar, page groups and main content layout](app_navigation.png)

## Map and forecast controls

The selected electricity area and the three time settings carry between the map and forecast. Other choices stay local to the relevant page.

![Map and forecast layouts with shared choices](app_shared_controls.png)

The light background is for readability in the notebook and PDF. These are layout sketches, not screenshots or new measurements. I used Codex to help draw them from my text outline and the existing page code.

The editable source is [draw_app_sketch.py](../../scripts/draw_app_sketch.py). It uses ReportLab and Poppler for the documentation images; the Streamlit app does not need these packages.

[Back to Project 4](../../projects/project-4/README.md)
