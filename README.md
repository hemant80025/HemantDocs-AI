# 🚀 HemantDocs AI – AI-Powered PDF Assistant

An AI-powered document assistant that allows users to upload PDF files and ask questions using natural language. Built using Google's Gemini API and Retrieval-Augmented Generation (RAG).

## 🌐 Live Demo

**Try HemantDocs AI:** https://hemantdocs-ai.streamlit.app/#hemant-docs-ai

## ✨ Features

- Upload PDF documents.
- Extract text from PDF files.
- Split documents into smaller chunks.
- Generate embeddings using Gemini.
- Store and retrieve document embeddings using ChromaDB.
- Semantic search for relevant document content.
- Ask questions and receive context-aware AI responses.
- Process multiple PDFs independently.
- Interactive chat interface built with Streamlit.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| Google Gemini API | AI-powered responses |
| Gemini Embedding Model | Text embeddings |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| RAG | Context-aware question answering |

## 🏗️ How It Works

1. User uploads a PDF document.
2. PyPDF extracts the document text.
3. Text is divided into smaller chunks.
4. Gemini generates embeddings for each chunk.
5. Embeddings and metadata are stored in ChromaDB.
6. User asks a question.
7. Semantic search retrieves relevant chunks.
8. Gemini generates an answer using the retrieved context.

## 📂 Project Structure

```text
HemantDocs-AI/
│
├── config/
│   └── settings.py
│
├── services/
│   ├── embedding_service.py
│   ├── chunking_service.py
│   ├── pdf_service.py
│   ├── rag_service.py
│   ├── gemini_service.py
│   ├── history_service.py
│   └── vector_db_service.py
│
├── storage/
├── data/
├── chroma_db/
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/hemant80025/HemantDocs-AI.git
cd HemantDocs-AI
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Run the application

```bash
streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal.

## 🔐 Security

- API keys are stored in environment variables or Streamlit Secrets.
- Sensitive configuration files are excluded using `.gitignore`.
- Do not upload private documents or API keys to GitHub.

## 👨‍💻 Author

**Hemant Kumar**

[GitHub](https://github.com/hemant80025/HemantDocs-AI)

---

⭐ If you find this project useful, consider giving it a star!
