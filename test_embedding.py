
from services.pdf_service import extract_text_from_pdf
from services.chunking_service import split_text_into_chunks
from services.embedding_service import generate_embeddings
from services.vector_db_service import collection_count, store_embeddings

# Extract PDF text
text = extract_text_from_pdf("data/documents/sample.pdf")

# Create chunks
chunks = split_text_into_chunks(
    text,
    chunk_size=100,
    overlap=20
)

# Generate embeddings
embeddings = generate_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))

# Store embeddings in vector database
store_embeddings(chunks, embeddings)
print("Total records in ChromaDB:", collection_count())

for index, embedding in enumerate(embeddings, start=1):
    print(f"\nChunk {index}")
    print("Vector dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])
