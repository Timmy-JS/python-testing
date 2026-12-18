# Getting information out of PDF files

A small, hands-on lesson in pulling text, metadata and tables out of PDFs with Python.

## Setup

```bash
cd pdf_extraction
pip install -r requirements.txt
python make_sample_pdf.py        # creates sample.pdf to practise on
python 01_pypdf_basics.py        # lesson 1
python 02_pdfplumber_tables.py   # lesson 2
```

Both lessons take an optional path, so you can try your own files:
`python 01_pypdf_basics.py "C:\path\to\something.pdf"`.

## The one idea to understand first

A PDF is **not** a text document like Word. It is a list of drawing instructions:
"use font F1 at size 11, move to x=78, y=720, draw the characters `Billed to:`".
There is no concept of a paragraph, a column or a table cell. Anything that
looks like structure is just characters and lines that happen to be placed near
each other.

So "extracting text" really means: collect the characters, then **guess** how
they group into words, lines and blocks based on where they sit. That's why
results vary between libraries, and why the same code works perfectly on one
PDF and badly on another.

## What each lesson shows

| Lesson | Library | You learn |
|---|---|---|
| `01_pypdf_basics.py` | pypdf | Open a file, read metadata, get each page's text, search it with plain string tools |
| `02_pdfplumber_tables.py` | pdfplumber | Pull a table out as rows, see word positions, crop a page to read one column at a time |

Things to notice when you run them:

1. **Line breaks are kept.** The long paragraph comes out as several lines, because the PDF stores lines, not paragraphs.
2. **pypdf flattens tables.** Every cell lands on its own line, so "Grand total" and "R 10,420.00" are separated. Lesson 1 works around it by reading the next line.
3. **pdfplumber understands tables** by using the drawn grid lines, and gives you `[['Item', 'Qty', ...], ...]` directly.
4. **Columns can interleave.** On page 2, pdfplumber reads straight across both columns. Cropping the page into left and right halves fixes it.

## Which library when?

- **pypdf**: quick text and metadata, also merging/splitting PDFs. Pure Python, no extras.
- **pdfplumber**: when *position* matters: tables, forms, invoices, columns.
- **Scanned PDFs** (a photo of a page) contain no text at all, only an image. Both libraries return an empty string. You need OCR for those (e.g. `pytesseract`), which is a good next lesson.

## Ideas to try next

- Run both lessons on a real PDF of yours (a bank statement or utility bill works well) and compare the output.
- Convert the table rows into numbers (strip `R ` and `,`, then `float()`) and check the total adds up.
- Save the extracted table to a CSV with the `csv` module.
