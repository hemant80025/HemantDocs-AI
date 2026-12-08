
from services.pdf_service import extract_text_from_pdf
from services.chunking_service import split_text_into_chunks

pdf_path = "data/documents/sample.pdf"

text = extract_text_from_pdf(pdf_path)

chunks = split_text_into_chunks(
    text,
    chunk_size=100,
    overlap=20
)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n===== CHUNK {index} =====")
    print(chunk)
