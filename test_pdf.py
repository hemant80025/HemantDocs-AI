from services.pdf_service import extract_text_from_pdf

text = extract_text_from_pdf(
    "data/documents/uploaded.pdf"
)

print("Extracted characters:", len(text))
print("Text preview:", repr(text[:300]))