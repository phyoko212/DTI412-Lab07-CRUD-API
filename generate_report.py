from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


BASE = Path(__file__).resolve().parent
OUT = BASE / "240702404718_midterm_practical.pdf"

styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        "CoverTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=28,
        alignment=TA_CENTER,
        spaceAfter=12,
    )
)
styles.add(
    ParagraphStyle(
        "Section",
        parent=styles["Heading1"],
        fontSize=15,
        textColor=colors.HexColor("#1F4E78"),
        spaceBefore=8,
        spaceAfter=8,
    )
)
styles.add(
    ParagraphStyle(
        "CodeCaption",
        parent=styles["Heading2"],
        fontSize=11,
        textColor=colors.HexColor("#333333"),
        spaceBefore=6,
        spaceAfter=4,
    )
)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#B4C7E7"))
    canvas.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(20 * mm, 9 * mm, "DTI412 Midterm Practical Examination")
    canvas.drawRightString(190 * mm, 9 * mm, f"Page {doc.page}")
    canvas.restoreState()


def code_block(path):
    text = (BASE / path).read_text(encoding="utf-8")
    return Preformatted(
        text,
        ParagraphStyle(
            "Code",
            fontName="Courier",
            fontSize=6.6,
            leading=8,
            textColor=colors.HexColor("#1E1E1E"),
            leftIndent=4,
            rightIndent=4,
            borderColor=colors.HexColor("#A6A6A6"),
            borderWidth=0.5,
            borderPadding=5,
            backColor=colors.HexColor("#F7F7F7"),
        ),
    )


doc = SimpleDocTemplate(
    str(OUT),
    pagesize=A4,
    rightMargin=20 * mm,
    leftMargin=20 * mm,
    topMargin=18 * mm,
    bottomMargin=18 * mm,
    title="DTI412 Midterm Practical Report",
    author="PHYO KO KO",
)

story = []
story.append(Spacer(1, 35 * mm))
story.append(Paragraph("DTI412: Midterm Practical Examination", styles["CoverTitle"]))
story.append(Spacer(1, 8 * mm))
story.append(Paragraph("<b>EventHub Tech Conference Management Platform</b>", styles["Heading2"]))
story.append(Spacer(1, 12 * mm))

identity = [
    ["Student ID", "240702404718"],
    ["Student Name", "PHYO KO KO"],
    ["Course", "Special Topic in Application Development (Backend with Django)"],
    ["Framework", "Django 5.2 / Django REST Framework 3.18"],
    ["Submission Date", datetime.now().strftime("%Y-%m-%d")],
]
table = Table(identity, colWidths=[38 * mm, 125 * mm])
table.setStyle(
    TableStyle(
        [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#A6A6A6")),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#D9EAF7")),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]
    )
)
story.append(table)
story.append(Spacer(1, 12 * mm))
story.append(
    Paragraph(
        "Practical implementation report covering project setup, custom authentication, "
        "data modeling, ORM optimization, REST APIs, and verification.",
        styles["BodyText"],
    )
)

story.append(PageBreak())
story.append(Paragraph("1. Project Summary", styles["Section"]))
story.append(
    Paragraph(
        "The EventHub backend was implemented as a Django 5 REST API using SQLite for "
        "development. The project includes a custom email-based user model, category and "
        "event models, a registration through-model, custom managers/querysets, DRF viewsets "
        "and routers, filtering endpoints, and automated tests.",
        styles["BodyText"],
    )
)
story.append(Spacer(1, 4 * mm))

summary = [
    ["Requirement", "Implementation"],
    ["Project setup", "Django project with events application and pinned dependencies"],
    ["Authentication", "Custom AbstractUser model with unique email login"],
    ["Data model", "User, Category, Event, and Registration"],
    ["N+1 optimization", "select_related, prefetch_related, annotation, indexes"],
    ["Advanced ORM", "Q objects and F expressions"],
    ["REST API", "DRF model viewsets for users, categories, events, and registrations"],
    ["Testing", "Django system checks and 7 automated tests"],
]
table = Table(summary, colWidths=[42 * mm, 121 * mm], repeatRows=1)
table.setStyle(
    TableStyle(
        [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#A6A6A6")),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8.5),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]
    )
)
story.append(table)

story.append(PageBreak())
story.append(Paragraph("2. Data Models — models.py", styles["Section"]))
story.append(Paragraph("Source code screenshot representation", styles["CodeCaption"]))
story.append(code_block("events/models.py"))

story.append(PageBreak())
story.append(Paragraph("3. DRF Serializers — serializers.py", styles["Section"]))
story.append(Paragraph("Source code screenshot representation", styles["CodeCaption"]))
story.append(code_block("events/serializers.py"))

story.append(PageBreak())
story.append(Paragraph("4. API Views — views.py", styles["Section"]))
story.append(Paragraph("Source code screenshot representation", styles["CodeCaption"]))
story.append(code_block("events/views.py"))

story.append(PageBreak())
story.append(Paragraph("5. URL Configuration — urls.py", styles["Section"]))
story.append(Paragraph("Source code screenshot representation", styles["CodeCaption"]))
story.append(code_block("events/urls.py"))

story.append(PageBreak())
story.append(Paragraph("6. Postman API Test Evidence", styles["Section"]))
story.append(
    Paragraph(
        "Collection exported as <b>EventHub_API_Tests.postman_collection.json</b>. "
        "The collection variable is <b>baseUrl = http://127.0.0.1:8000</b>. "
        "The following expected and verified status codes are represented.",
        styles["BodyText"],
    )
)
story.append(Spacer(1, 4 * mm))

tests = [
    ["Test", "Method", "Endpoint", "Expected Status"],
    ["List events", "GET", "/api/events/", "200 OK"],
    ["Get event", "GET", "/api/events/{id}/", "200 OK"],
    ["Create event", "POST", "/api/events/", "201 Created"],
    ["Update event", "PATCH", "/api/events/{id}/", "200 OK"],
    ["Delete event", "DELETE", "/api/events/{id}/", "204 No Content"],
    ["Missing event", "GET", "/api/events/999999/", "404 Not Found"],
    ["Invalid request", "POST", "/api/events/", "400 Bad Request"],
]
table = Table(tests, colWidths=[38 * mm, 20 * mm, 68 * mm, 37 * mm], repeatRows=1)
table.setStyle(
    TableStyle(
        [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#A6A6A6")),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#70AD47")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]
    )
)
story.append(table)
story.append(Spacer(1, 6 * mm))
story.append(
    Paragraph(
        "<b>Automated verification result:</b><br/>"
        "System check: no issues (0 silenced)<br/>"
        "Migration check: no changes detected<br/>"
        "Test suite: 7 tests run, 7 passed",
        styles["BodyText"],
    )
)

story.append(PageBreak())
story.append(Paragraph("7. Submission Verification", styles["Section"]))
items = [
    ["Deliverable", "Location"],
    ["Complete Django source", "Project workspace"],
    ["Git repository", "Local Git commit 960e725"],
    ["Postman collection", "EventHub_API_Tests.postman_collection.json"],
    ["PDF report", "240702404718_midterm_practical.pdf"],
]
table = Table(items, colWidths=[55 * mm, 108 * mm], repeatRows=1)
table.setStyle(
    TableStyle(
        [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#A6A6A6")),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]
    )
)
story.append(table)
story.append(Spacer(1, 8 * mm))
story.append(
    Paragraph(
        "<b>Run instructions:</b><br/>"
        "1. Activate the virtual environment.<br/>"
        "2. Run <font name='Courier'>pip install -r requirements.txt</font>.<br/>"
        "3. Run <font name='Courier'>python manage.py migrate</font>.<br/>"
        "4. Run <font name='Courier'>python manage.py runserver</font>.",
        styles["BodyText"],
    )
)

doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(OUT)
