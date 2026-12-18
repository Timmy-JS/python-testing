"""
Step 0: make a PDF to practise on.

We build our own PDF so you know exactly what is inside it, which makes it
easy to check whether the extraction scripts got everything right.

The sample has:
  * metadata (title, author)   -> hidden "info" fields stored in the file
  * a heading and paragraphs   -> ordinary text
  * a two-column page          -> shows why reading order can get mixed up
  * a table of invoice lines   -> shows table extraction

Run:  python make_sample_pdf.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

OUT = Path(__file__).with_name("sample.pdf")


def build() -> Path:
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        title="Sample Invoice", author="Python Learning Project",
        subject="PDF extraction practice",
    )

    story = [
        Paragraph("Invoice #2026-042", styles["Title"]),
        Paragraph("Billed to: Example Company (Pty) Ltd, Cape Town", styles["Normal"]),
        Paragraph("Invoice date: 18 December 2026", styles["Normal"]),
        Spacer(1, 12),
        Paragraph(
            "Thank you for your business. This paragraph is long on purpose, "
            "so that the PDF has to wrap it across several lines. Notice later "
            "that the extracted text keeps those line breaks, because a PDF "
            "stores lines, not paragraphs.",
            styles["Normal"],
        ),
        Spacer(1, 18),
    ]

    rows = [
        ["Item", "Qty", "Unit price", "Total"],
        ["Website design", "1", "R 8,500.00", "R 8,500.00"],
        ["Hosting (12 months)", "12", "R 150.00", "R 1,800.00"],
        ["Domain name", "1", "R 120.00", "R 120.00"],
        ["", "", "Grand total", "R 10,420.00"],
    ]
    table = Table(rows, colWidths=[180, 50, 100, 100])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -2), 0.5, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (2, -1), (-1, -1), "Helvetica-Bold"),
    ]))
    story += [table, PageBreak()]

    # Page 2: two side-by-side columns, built as a borderless table.
    left = Paragraph(
        "LEFT COLUMN. Payment is due within 30 days. Please use the invoice "
        "number as your payment reference.", styles["Normal"])
    right = Paragraph(
        "RIGHT COLUMN. Questions? Email accounts@example.com or call "
        "021 555 0100 during office hours.", styles["Normal"])
    story += [
        Paragraph("Payment terms", styles["Heading2"]),
        Table([[left, right]], colWidths=[220, 220]),
    ]

    doc.build(story)
    return OUT


if __name__ == "__main__":
    print(f"Wrote {build()}")
