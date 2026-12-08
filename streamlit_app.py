
import streamlit as st
import os
import uuid

from services.pdf_service import extract_text_from_pdf
from services.chunking_service import split_text_into_chunks
from services.embedding_service import generate_embeddings
from services.vector_db_service import store_embeddings
from services.rag_service import answer_question

st.set_page_config(
    page_title="HemantDocs AI",
    page_icon="📚"
)

st.title("📚 HemantDocs AI")
st.write("Upload a PDF and ask questions about it.")

# Initialize session state
if "active_document_id" not in st.session_state:
    st.session_state.active_document_id = None

if "active_document_name" not in st.session_state:
    st.session_state.active_document_name = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file and st.button("Process PDF"):

    os.makedirs("data/documents", exist_ok=True)

    document_id = uuid.uuid4().hex
    file_path = f"data/documents/{document_id}.pdf"

    try:
        with st.spinner("Processing PDF..."):

            # Save PDF
            with open(file_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            # Extract text
            text = extract_text_from_pdf(file_path)

            if not text.strip():
                st.error("No readable text found in PDF.")
                st.stop()

            # Create chunks
            chunks = split_text_into_chunks(
                text,
                chunk_size=500,
                overlap=50
            )

            # Generate embeddings
            embeddings = generate_embeddings(chunks)

            # Store with unique document ID
            store_embeddings(
                chunks,
                embeddings,
                document_id
            )

            # Set active document
            st.session_state.active_document_id = document_id
            st.session_state.active_document_name = uploaded_file.name

            # Clear previous chat
            st.session_state.messages = []

        st.success("PDF processed successfully!")

    except Exception as e:
        st.error(f"PDF processing failed: {e}")

# Show active document
if st.session_state.active_document_id:
    st.info(
        f"Active PDF: {st.session_state.active_document_name}"
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask something about your PDF...")

if question:

    if not st.session_state.active_document_id:
        st.warning("Please upload and process a PDF first.")

    else:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    answer = answer_question(
                        question,
                        st.session_state.active_document_id
                    )

                    st.write(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
