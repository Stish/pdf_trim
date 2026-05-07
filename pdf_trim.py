"""
pdf_trim.py

Usage:
	py pdf_trim.py <input.pdf> <output.pdf> --pages <spec>

Examples:
	py pdf_trim.py input.pdf output.pdf --pages 1,3,5-7
	py pdf_trim.py report.pdf report_trimmed.pdf --pages 170-211

Notes:
	- Page numbers are 1-based.
	- Out-of-range pages are ignored.
	- Requires pypdf or PyPDF2.
"""

import argparse
from importlib import import_module


def load_pdf_lib():
	"""Load the first available PDF backend and return reader/writer classes."""
	for module_name in ("pypdf", "PyPDF2"):
		try:
			module = import_module(module_name)
			return module.PdfReader, module.PdfWriter
		except ModuleNotFoundError:
			continue
	raise ModuleNotFoundError(
		"No PDF library found. Install one with: pip install pypdf"
	)


def parse_pages(page_spec: str, total_pages: int) -> list[int]:
	"""Parse 1-based page specs like '1,3,5-7' into sorted 0-based indices."""
	pages = set()
	for part in page_spec.split(","):
		part = part.strip()
		if not part:
			continue

		if "-" in part:
			start_s, end_s = part.split("-", 1)
			start, end = int(start_s), int(end_s)
			if start > end:
				start, end = end, start
			for page in range(start, end + 1):
				if 1 <= page <= total_pages:
					pages.add(page - 1)
		else:
			page = int(part)
			if 1 <= page <= total_pages:
				pages.add(page - 1)

	return sorted(pages)


def keep_configured_pages(input_pdf: str, output_pdf: str, page_spec: str) -> None:
	"""Copy only configured pages from input PDF into output PDF."""
	PdfReader, PdfWriter = load_pdf_lib()
	reader = PdfReader(input_pdf)
	writer = PdfWriter()

	selected_pages = parse_pages(page_spec, len(reader.pages))
	if not selected_pages:
		raise ValueError("No valid pages selected. Use page numbers like: 1,3,5-7")

	# Print a tiny in-place progress indicator during page copy.
	total = len(selected_pages)
	for i, idx in enumerate(selected_pages, start=1):
		writer.add_page(reader.pages[idx])
		print(f"\rProcessing pages: {i}/{total}", end="", flush=True)

	print()

	with open(output_pdf, "wb") as f:
		writer.write(f)

	print(f"Saved: {output_pdf}")


def main() -> None:
	"""CLI entry point."""
	parser = argparse.ArgumentParser(
		description="Keep configured pages from a PDF and save as a new file."
	)
	parser.add_argument("input", help="Input PDF path")
	parser.add_argument("output", help="Output PDF path")
	parser.add_argument(
		"--pages",
		required=True,
		help="Pages to keep (1-based), e.g. 1,3,5-7",
	)
	args = parser.parse_args()

	keep_configured_pages(args.input, args.output, args.pages)


if __name__ == "__main__":
	main()
