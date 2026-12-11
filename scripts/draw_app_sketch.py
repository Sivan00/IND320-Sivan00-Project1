"""Draw the two layout sketches used in my Project 4 notebook.

This documentation script needs ReportLab and pdftoppm (Poppler).
Run it from any folder with: python scripts/draw_app_sketch.py
"""

from pathlib import Path
import shutil
import subprocess
import tempfile

from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs" / "sketches"
WIDTH, HEIGHT = 640, 760
INK, TEAL, GREY = "#20343B", "#2F6F73", "#65737A"


# Top-down coordinates make it easier to place the boxes like a web page.
def text(c, x, y, value, size=11, bold=False, colour=INK):
    c.setFillColor(HexColor(colour))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, HEIGHT - y, value)


def box(c, x, y, w, h, fill="#FFFFFF", stroke="#B8C5C9"):
    c.setStrokeColor(HexColor(stroke))
    c.setFillColor(HexColor(fill))
    c.setLineWidth(1)
    c.roundRect(x, HEIGHT - y - h, w, h, 6, fill=1, stroke=1)


def lines(c, x, y, items, size=11, gap=17, **kwargs):
    for i, item in enumerate(items):
        text(c, x, y + i * gap, item, size, **kwargs)


def field(c, x, y, w, label, value):
    text(c, x, y, label, 10, bold=True)
    box(c, x, y + 8, w, 27, fill="#F6F8F9")
    text(c, x + 9, y + 26, value, 10)


def title(c, number, heading, subtitle):
    text(c, 20, 25, f"IND320 / PROJECT 4 / SKETCH {number}", 10, colour=TEAL)
    text(c, 20, 51, heading, 21, bold=True)
    text(c, 20, 70, subtitle, 10, colour=GREY)


def navigation(c):
    title(c, 1, "Page layout and navigation", "A wireframe of the existing app. Boxes show placement, not screenshots.")
    box(c, 20, 92, 600, 483)
    box(c, 30, 103, 188, 460, fill="#EEF4F4")
    text(c, 43, 126, "SIDEBAR / ALL PAGES", 11, bold=True, colour=TEAL)
    text(c, 43, 154, "Explore", 12, bold=True)
    lines(c, 53, 176, ["Home", "Area map", "Reservoir data", "Power transfers", "Exchange rates"], gap=22)
    text(c, 43, 297, "Analysis", 12, bold=True)
    lines(c, 53, 320, ["Reservoir patterns", "Weather outliers", "Weather and reservoirs"], gap=22)
    text(c, 43, 401, "Forecast", 12, bold=True)
    text(c, 53, 425, "Reservoir forecast")
    field(c, 43, 469, 161, "Electricity area", "NO3  /  choose NO1-NO5")
    text(c, 43, 542, "Shared between relevant pages", 9, colour=GREY)

    text(c, 236, 126, "MAIN PANEL / HOME EXAMPLE", 11, bold=True, colour=TEAL)
    text(c, 236, 161, "Norwegian energy data", 18, bold=True)
    lines(c, 236, 189, ["Short introduction to the data and model.", "The sidebar opens each page directly."], 11)
    box(c, 236, 237, 366, 115, fill="#F6F8F9")
    text(c, 250, 262, "Data available from NVE", 13, bold=True)
    lines(c, 250, 287, ["Number of weekly observations", "and the period covered by the data."], 11)
    lines(c, 236, 386, ["On the other pages:", "1. Page title and a short explanation", "2. Controls for that page", "3. Interactive plot, map or table", "4. Sources and notes where needed"], 11, 25)
    text(c, 236, 542, "The sidebar stays available when pages change.", 10, colour=GREY)

    box(c, 20, 595, 600, 142, fill="#F6F8F9")
    text(c, 35, 621, "One page for reservoir data", 13, bold=True)
    lines(c, 35, 644, ["Area type (EL / NO / VASS) and a time-period slider sit above the tabs.",
                       "Table  |  Plot  |  Area guide", "The table includes the small line charts. The tabs use the same chosen period."], 11, 23)
    c.showPage()


def chart(c, x, y, w, h):
    # These lines only show where a result would go; they are not measured values.
    box(c, x, y, w, h, fill="#F6F8F9")
    c.setStrokeColor(HexColor(GREY))
    c.line(x + 16, HEIGHT - y - h + 23, x + w - 12, HEIGHT - y - h + 23)
    c.line(x + 16, HEIGHT - y - h + 23, x + 16, HEIGHT - y - 12)
    c.setStrokeColor(HexColor(TEAL))
    c.setLineWidth(2)
    points = [(x + 20, y + 60), (x + 58, y + 45), (x + 96, y + 53), (x + 133, y + 33), (x + 163, y + 42)]
    path = c.beginPath()
    path.moveTo(points[0][0], HEIGHT - points[0][1])
    for px, py in points[1:]:
        path.lineTo(px, HEIGHT - py)
    c.drawPath(path)
    c.setDash(4, 3)
    c.setStrokeColor(HexColor("#A45A52"))
    c.line(x + 163, HEIGHT - y - 42, x + 220, HEIGHT - y - 25)
    c.setDash()
    text(c, x + 24, y + h - 7, "Observed       Forecast (illustration)", 9)


def selections(c):
    title(c, 2, "Map, forecast and shared choices", "The sidebar from sketch 1 remains visible beside both pages.")
    box(c, 20, 92, 288, 448)
    box(c, 332, 92, 288, 448)
    text(c, 34, 119, "AREA MAP", 14, bold=True, colour=TEAL)
    text(c, 346, 119, "RESERVOIR FORECAST", 14, bold=True, colour=TEAL)
    for x in (34, 346):
        field(c, x, 144, 260, "Last month in the history", "Selected month")
        field(c, x, 194, 124, "Months of history", "120  [slider]")
        field(c, x + 136, 194, 124, "Months to forecast", "3  [slider]")
    field(c, 34, 250, 260, "Map colour", "Fill / spot price / temperature / rain")
    field(c, 34, 300, 260, "Extra region outlines", "None / NVE / combined weather")
    box(c, 34, 346, 260, 125, fill="#EEF4F4")
    text(c, 48, 372, "Interactive area map", 12, bold=True)
    lines(c, 48, 394, ["Click an electricity area to select it.", "The outline highlights the chosen area.", "A colour scale explains the values."], 10, 19)
    lines(c, 34, 493, ["Local: spot-price day or weather day/month.", "VASS table and reference map below."], 10, 20)

    field(c, 346, 250, 124, "Previous months", "12  [select]")
    field(c, 482, 250, 124, "Similar months", "3  [select]")
    field(c, 346, 300, 260, "Optional inputs", "EUR / USD / temperature / rain")
    chart(c, 346, 346, 260, 125)
    lines(c, 346, 493, ["Play forecast + month animation control.", "Test error and results table below."], 10, 20)

    # The connecting lines distinguish shared choices from controls local to a page.
    c.setLineWidth(1.5)
    c.setStrokeColor(HexColor(TEAL))
    c.line(164, HEIGHT - 540, 164, HEIGHT - 563)
    c.line(476, HEIGHT - 540, 476, HEIGHT - 563)
    box(c, 20, 563, 600, 83, fill="#EEF4F4", stroke=TEAL)
    text(c, 35, 588, "Shared in both directions", 13, bold=True, colour=TEAL)
    text(c, 35, 609, "Electricity area  +  last history month  +  history length  +  forecast horizon", 11)
    text(c, 35, 630, "Changing these on one page carries the choices to the other through session state.", 10)
    lines(c, 20, 676, ["Other pages keep their own controls when a shared choice would not make sense.",
                       "For example, transfers have a connection and year; correlation has a window and lag.",
                       "Loading spinners and short messages sit near the result when data takes time or is missing."], 10, 22)
    c.showPage()


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    poppler = shutil.which("pdftoppm")
    if not poppler:
        raise SystemExit("pdftoppm is needed to turn the drawings into notebook images.")
    with tempfile.TemporaryDirectory() as temporary:
        pdf = Path(temporary) / "app_sketch.pdf"
        c = canvas.Canvas(str(pdf), pagesize=(WIDTH, HEIGHT))
        c.setTitle("IND320 Project 4 - App layout and navigation")
        navigation(c)
        selections(c)
        c.save()
        for number, name in [(1, "app_navigation.png"), (2, "app_shared_controls.png")]:
            subprocess.run([poppler, "-f", str(number), "-singlefile", "-r", "180", "-png", str(pdf), str(DEST / name.removesuffix(".png"))], check=True)
    print("Saved both sketches in docs/sketches.")


if __name__ == "__main__":
    main()
