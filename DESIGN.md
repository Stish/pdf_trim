# PDF Trim Design

## Purpose
`pdf_trim.py` keeps only selected pages from an input PDF and writes a new PDF file.

## Scope
- Read one input PDF.
- Parse a user page selection string, for example `1,3,5-7`.
- Copy selected pages to a new output PDF.
- Show a small command-line progress indicator during copy.

## Command Interface
- Command:
  - `py pdf_trim.py <input.pdf> <output.pdf> --pages <spec>`
- Page selection format:
  - Single pages: `1,4,9`
  - Ranges: `10-20`
  - Mixed: `1,3,5-7,10`

## Core Flow
1. Load PDF backend (`pypdf` first, fallback to `PyPDF2`).
2. Parse page spec into sorted 0-based page indexes.
3. Ignore invalid/out-of-range page numbers.
4. Copy selected pages into a new writer.
5. Save output file.

## Error Handling
- If no backend is installed: raise module error with install hint.
- If page spec yields no valid pages: raise `ValueError`.

## Tradeoffs
- The script trims pages but does not optimize/compress PDF internals.
- Output size may remain close to input size when shared resources (images/fonts) dominate file size.

## Extension Ideas
- Add optional optimize/compress pass.
- Add strict mode to fail on out-of-range pages instead of ignoring.
- Add optional quiet mode to suppress progress output.
