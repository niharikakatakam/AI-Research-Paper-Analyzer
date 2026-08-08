from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pdf_utils import extract_text_from_pdf
from google import genai
from dotenv import load_dotenv
import tempfile
import os
from rag import create_chunks, find_relevant_chunks
import re

def clean_text(text):
    text = re.sub(r'#{1,6}\s*', '', text)       # Remove # headings
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text) # Remove **bold**
    text = re.sub(r'\*(.*?)\*', r'\1', text)     # Remove *italic*
    text = re.sub(r'^\s*[-*]\s+', '', text, flags=re.MULTILINE)  # Remove bullets
    return text.strip()
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Research Paper Analyzer 🚀"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(await file.read())
        temp_path = temp_file.name

    try:
        text = extract_text_from_pdf(temp_path)

        return {
            "filename": file.filename,
            "text": text[:5000]
        }

    finally:
        os.remove(temp_path)
@app.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(await file.read())
        temp_path = temp_file.name

    try:
        text = extract_text_from_pdf(temp_path)

        prompt = f"""
You are an AI research paper assistant.

Analyze the following research paper and provide:

1. A short summary
2. The main research problem
3. The methodology used
4. Key findings
5. Important keywords

Research paper:

{text[:30000]}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return {
            "filename": file.filename,
            "summary": clean_text(response.text)
        }

    finally:
        os.remove(temp_path)
@app.post("/ask")
async def ask_question(
    file: UploadFile = File(...),
    question: str = ""
):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(await file.read())
        temp_path = temp_file.name

    try:
        text = extract_text_from_pdf(temp_path)

        chunks = create_chunks(text)

        relevant_chunks = find_relevant_chunks(
            question,
            chunks
        )

        context = "\n\n".join(relevant_chunks)

        prompt = f"""
You are an AI research paper assistant.

Answer the user's question using ONLY the provided document context.

If the answer is not available in the context, say:
"The answer is not available in the provided document."

Question:
{question}

Document context:
{context}
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": question,
            "answer": clean_text(response.text),
            "sources": relevant_chunks
        }

    finally:
        os.remove(temp_path)