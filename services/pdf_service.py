
from pypdf import PdfReader
import os


def extract_text_from_pdf(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError("PDF file not found!")

    reader = PdfReader(file_path)

    extracted_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_text.append(
                f"\n--- Page {page_number} ---\n{page_text}"
            )

    return "\n".join(extracted_text)
