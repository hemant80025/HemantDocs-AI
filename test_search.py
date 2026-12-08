from services.embedding_service import generate_embeddings
from services.vector_db_service import search_similar_chunks

question = "What type of document is this?"

question_embedding = generate_embeddings([question])[0]

results = search_similar_chunks(
    question_embedding,
    n_results=2
)

print("Retrieved chunks:", len(results))

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}:")
    print(result)