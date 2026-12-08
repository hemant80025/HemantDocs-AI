
import chromadb

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="documind"
)


def store_embeddings(chunks, embeddings, document_id):

    ids = [
        f"{document_id}_chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {"document_id": document_id}
        for _ in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Embeddings stored successfully!")


def search_similar_chunks(
    query_embedding,
    document_id,
    n_results=3
):

    where = {"document_id": document_id}

    # Search only within the selected PDF
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where
    )

    if not results["documents"] or not results["documents"][0]:
        return []

    return results["documents"][0]


def collection_count():
    return collection.count()
