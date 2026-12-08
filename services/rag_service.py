
from services.embedding_service import generate_embeddings
from services.vector_db_service import search_similar_chunks
from services.gemini_service import client


def answer_question(question, document_id):

    # Step 1: Generate question embedding
    question_embedding = generate_embeddings([question])[0]

    # Step 2: Search only the selected PDF
    relevant_chunks = search_similar_chunks(
        question_embedding,
        document_id=document_id,
        n_results=3
    )

    if not relevant_chunks:
        return "No information found for this document."

    # Step 3: Prepare context
    context = "\n\n".join(relevant_chunks)

    # Step 4: Prepare Gemini prompt
    prompt = f"""
    You are a PDF document assistant.

    Answer the user's question using the provided PDF context.

    Identify the document type when asked.
    Summarize the document when requested.
    Do not invent information.

    If information is missing, clearly say so.

    PDF Context:
    {context}

    User Question:
    {question}
    """

    # Step 5: Generate answer
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
