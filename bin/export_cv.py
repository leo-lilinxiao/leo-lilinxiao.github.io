# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML", "reportlab", "fonttools[woff]"]
# ///
"""Build the two-page academic CV from the website's public data.

Run `python3 bin/export_cv.py` from the repository root with the dependencies above.
This is a manual export and is independent of Jekyll.
"""
import html
import re
from datetime import date
from io import BytesIO
from pathlib import Path
from urllib.parse import urljoin

import yaml
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as PDFFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

cv = yaml.safe_load(Path("_data/cv.yml").read_text())["cv"]
sections = cv["sections"]
profiles = yaml.safe_load(Path("_data/socials.yml").read_text())
site = yaml.safe_load(Path("_config.yml").read_text())["url"]
cv_page = yaml.safe_load(Path("_pages/cv.md").read_text().split("---", 2)[1])
output = Path(cv_page["cv_pdf"].lstrip("/"))

# Use static instances of the same variable typefaces as the website.
for face, filename, axes in (
    ("Serif", "source-serif-4", {"wght": 430, "opsz": 17}),
    ("Heading", "source-serif-4", {"wght": 630, "opsz": 30}),
    ("Sans", "source-sans-3", {"wght": 420}),
    ("Label", "source-sans-3", {"wght": 630}),
):
    font = TTFont(f"assets/fonts/{filename}-latin.woff2")
    instantiateVariableFont(font, axes, inplace=True)
    # ReportLab caches faces by PostScript name, including other weights.
    font["name"].setName("CV" + face, 6, 3, 1, 0x409)
    font.flavor = None
    stream = BytesIO()
    font.save(stream)
    stream.seek(0)
    pdfmetrics.registerFont(PDFFont(face, stream))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Heading")
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Label")

ink, blue, bronze, muted = "#25272b", "#20587f", "#84522d", "#515c69"
width, height = A4
left, right, gutter = 42, width - 42, 136
buffer = BytesIO()
pdf = Canvas(buffer, pagesize=A4)
pdf.setTitle(f"{cv['name']} | Curriculum vitae")
pdf.setAuthor(cv["name"])


def link(label, url):
    return f'<a color="{blue}" href="{html.escape(urljoin(site, url))}">{html.escape(label)}</a>'


def clean(text):
    return html.unescape(re.sub("<[^>]+>", "", text)).strip()


def line(text, face="Serif", size=10.8, color=ink, x=left, end=right, advance=True):
    global y
    style = ParagraphStyle("cv", fontName=face, fontSize=size, leading=size * 1.29, textColor=color)
    # The Latin subsets bundled with the site omit the dagger.
    text = text.replace("†", '<font name="Times-Roman">†</font>')
    para = Paragraph(text, style)
    _, h = para.wrap(end - x, height)
    para.drawOn(pdf, x, height - y - h)
    if advance:
        y += h


def heading(title):
    global y
    y += 14
    line(title, "Heading", 15.2)
    pdf.setStrokeColor("#c7cbce")
    pdf.setLineWidth(0.55)
    pdf.line(left, height - y - 3, right, height - y - 3)
    y += 10


def row(label, title, detail):
    global y
    line(label, "Label", 10.7, bronze, end=gutter - 6, advance=False)
    line(title, "Heading", 11.7, x=gutter)
    if detail:
        y += 1.6
        line(detail, "Sans", 10.65, muted, x=gutter)
    y += 8


def finish(page):
    print(f"CV page {page}: content ends at {y:.0f} pt, footer at {height - 47:.0f} pt")
    if y > height - 47:
        raise ValueError(f"CV page {page} overlaps its footer")
    pdf.setLineWidth(0.55)
    pdf.setStrokeColor("#c7cbce")
    pdf.line(left, 40, right, 40)
    pdf.setFillColor(muted)
    pdf.setFont("Sans", 9.6)
    pdf.drawString(left, 24, f"{cv['name']}   /   {date.today():%B %Y}")
    pdf.drawRightString(right, 24, f"{page}   /   2")
    pdf.showPage()


y = 32
line(cv["name"], "Heading", 27)
line(html.escape(cv["label"]) + "   ·   " + cv["location"], "Sans", 12.2, muted)
y += 5
line("   ·   ".join((
    link(profiles["email"], "mailto:" + profiles["email"]),
    link("Academic homepage", site),
    link("Google Scholar", "https://scholar.google.com/citations?user=" + profiles["scholar_userid"]),
    link("GitHub", "https://github.com/" + profiles["github_username"]),
)), "Sans", 10.8)
y += 10
line(clean(cv["summary"]))
heading("Research and industry experience")
for job in sections["Experience"]:
    period = job["start_date"][:4] + " - " + (job["end_date"][:4] or "Present")
    organization = job["company"].split(" (")[0]
    description = clean(job["summary"])
    if job.get("highlights"):
        description += " " + clean(job["highlights"][0])
        if not job["end_date"]:
            description += " " + clean(job["highlights"][1])
    row(period, f"{organization}   ·   {job['position']}", description)
heading("Education")
for school in sections["Education"]:
    start, end = [date.fromisoformat(school[key] + "-01") for key in ("start_date", "end_date")]
    period = f"{start.year} - {end.year}" if start.year != end.year else f"{start:%b} - {end:%b %Y}"
    description = school["studyType"]
    if "area" in school:
        description += ", " + school["area"]
    for item in school.get("highlights", []):
        if item.startswith("Advisor"):
            description += "   ·   " + clean(item)
    row(period, link(school["institution"], school["url"]), description)
heading("Selected open source software")
for project in sections["Open Source"]:
    if project["role"] == "Creator":
        row(project["role"], link(project["name"], project["url"]), project["summary"])
heading("Academic service")
for item in sections["Academic Service"]:
    line(item["name"], "Label", 10.7, bronze, end=gutter - 6, advance=False)
    line(clean(item["summary"].replace("<br>", " ")), "Sans", 10.65, x=gutter)
    y += 5
finish(1)

y = 32
line(cv["name"], "Heading", 18)
heading("Publications")
line("* Equal contribution    ·    † Corresponding author", "Sans", 10.4, muted)
y += 11
for paper in sorted(sections["Publications"], key=lambda p: (p["date"], p["author_position"])):
    label = f'{paper["abbr"]} {paper["date"][:4]}'
    if paper.get("presentation") == "Oral":
        label += " · Oral"
    authors = html.unescape(paper["summary"]).replace("<strong>", "<b>").replace("</strong>", "</b>")
    row(label, link(paper["title"], paper["url"]), authors)
    y += 5
heading("Granted patents as first inventor")
for patent in sections["Patents"]:
    if clean(patent["summary"]).startswith("First inventor · Granted"):
        row(str(patent["date"]), link(patent["title"], "/opensource/#" + patent["id"]), clean(patent["summary"]))
y += 5
line(link("Full CV, including talks, honors and additional patents", "/cv/"), "Sans", 10.8)
finish(2)

pdf.save()
output.parent.mkdir(exist_ok=True)
output.write_bytes(buffer.getvalue())
print(f"Wrote {output} ({output.stat().st_size:,} bytes)")
