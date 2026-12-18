"""
Lesson 2: going further with pdfplumber.

pdfplumber knows WHERE every character sits on the page (x/y coordinates).
That lets it do things pypdf can't easily do:
  * pull out tables as rows and columns
  * read only one region of a page (e.g. just the left column)
  * look at individual words with their positions

Run:  python 02_pdfplumber_tables.py [path/to/file.pdf]
"""
import sys

import pdfplumber

path = sys.argv[1] if len(sys.argv) > 1 else "sample.pdf"

with pdfplumber.open(path) as pdf:
    page1 = pdf.pages[0]

    # 1. Tables. pdfplumber looks for drawn lines (the grid) and uses them
    #    to split text into cells. Each table is a list of rows; each row a list.
    print("=== Tables on page 1 ===")
    for table in page1.extract_tables():
        header, *rows = table
        print("Header:", header)
        for row in rows:
            print("  ", row)

        # Turn rows into dictionaries, which are much nicer to work with.
        # (`if row[0]` skips the "Grand total" row, whose Item cell is empty.)
        items = [dict(zip(header, row)) for row in rows if row[0]]
        print("\nAs dictionaries:")
        for item in items:
            print("  ", item)

    # 2. Words with positions. Every PDF page is a canvas measured in points
    #    (1/72 inch); x0 is the distance from the left, top from the top.
    print("\n=== First 5 words on page 1, with positions ===")
    for word in page1.extract_words()[:5]:
        print(f"  {word['text']!r:25} x0={word['x0']:.0f} top={word['top']:.0f}")

    # 3. Cropping. Page 2 has two columns side by side. Plain extract_text()
    #    reads straight across, so lines from both columns can get mixed.
    page2 = pdf.pages[1]
    print("\n=== Page 2, whole page (columns may interleave) ===")
    print(page2.extract_text())

    middle = page2.width / 2
    left = page2.crop((0, 0, middle, page2.height))
    right = page2.crop((middle, 0, page2.width, page2.height))
    print("\n=== Page 2, left half only ===")
    print(left.extract_text())
    print("\n=== Page 2, right half only ===")
    print(right.extract_text())
