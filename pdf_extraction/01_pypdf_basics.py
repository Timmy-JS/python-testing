"""
Lesson 1: the basics with pypdf.

pypdf is pure Python (no extra system tools) and is the simplest place to start.
It can read:
  * how many pages there are
  * the metadata (title, author, ...)
  * the text on each page

Run:  python 01_pypdf_basics.py [path/to/file.pdf]
"""
import sys

from pypdf import PdfReader

path = sys.argv[1] if len(sys.argv) > 1 else "sample.pdf"

# 1. Open the file. PdfReader parses the PDF's internal structure,
#    but does not pull out text until you ask for it.
reader = PdfReader(path)

# 2. Metadata lives in a separate "info" dictionary, not on any page.
print("=== Metadata ===")
meta = reader.metadata
print("Title: ", meta.title if meta else None)
print("Author:", meta.author if meta else None)
print("Pages: ", len(reader.pages))

# 3. Text, page by page. extract_text() follows the drawing instructions
#    on the page and joins the characters it finds into lines.
for number, page in enumerate(reader.pages, start=1):
    print(f"\n=== Page {number} ===")
    print(page.extract_text())

# 4. A tiny "get information" example: find the invoice total.
#    Gotcha: pypdf put every table cell on its OWN line, so the label
#    "Grand total" and its amount ended up on separate lines. We have to look
#    at the line AFTER the label. Lesson 2 shows a cleaner way for tables.
lines = "\n".join(page.extract_text() for page in reader.pages).splitlines()
for i, line in enumerate(lines):
    if line.strip() == "Grand total":
        print("\nInvoice total ->", lines[i + 1].strip())
