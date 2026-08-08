# AI Research Paper Analyzer

An AI-powered web application that analyzes PDF documents, generates summaries, and answers questions using Retrieval-Augmented Generation (RAG).

## Features

- Upload PDF documents
- Extract text from PDFs
- Generate AI-powered summaries
- Ask questions about uploaded documents
- Retrieve relevant document sections using TF-IDF
- Generate answers using Gemini
- Display retrieved source passages
- React-based web interface
- FastAPI backend

## Architecture

PDF
↓
Text Extraction
↓
Text Chunking
↓
TF-IDF Retrieval
↓
Relevant Context
↓
Gemini LLM
↓
AI Answer

## Tech Stack

### Frontend
- React
- Vite
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- Uvicorn

### AI / ML
- Google Gemini API
- Retrieval-Augmented Generation (RAG)
- TF-IDF
- Scikit-learn

### Document Processing
- PDF text extraction

## How It Works

1. User uploads a PDF.
2. The FastAPI backend extracts text from the document.
3. For summarization, the extracted text is sent to Gemini.
4. For questions, the document is divided into chunks.
5. TF-IDF calculates which chunks are most relevant to the user's question.
6. The relevant chunks are provided to Gemini as context.
7. Gemini generates an answer based on the retrieved context.
8. The application displays the answer and source passages.

## Project Structure

```text
AI-Research-Paper-Analyzer/
│
├── main.py
├── pdf_utils.py
├── rag.py
├── requirements.txt
├── .gitignore
├── .env
│
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── App.css
    │   └── main.jsx
    ├── package.json
    └── ...