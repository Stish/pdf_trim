# PDF Trim

Small Python CLI tool to keep only selected pages from a PDF and save the result as a new file.

## Features
- Keep only configured pages (single pages and ranges)
- Simple CLI usage
- Small progress indicator in terminal
- Supports `pypdf` with fallback to `PyPDF2`

## Requirements
- Python 3.8+
- One PDF library:
  - `pip install pypdf`
  - or `pip install PyPDF2`

## Usage
Run from this folder:

```powershell
py pdf_trim.py <input.pdf> <output.pdf> --pages <spec>
```

Examples:

```powershell
py pdf_trim.py input.pdf output.pdf --pages 1,3,5-7
py pdf_trim.py input.pdf output.pdf --pages 170-211
```

## Page Spec Format
- Single pages: `1,4,9`
- Range: `10-20`
- Mixed: `1,3,5-7,10`

Notes:
- Page numbering is 1-based.
- Out-of-range pages are ignored.
- If no valid pages are selected, the script raises an error.

## Files
- `pdf_trim.py`: script implementation
- `DESIGN.md`: short design notes
