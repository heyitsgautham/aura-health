# Project: RAG for MultiSpeciality Hospital
# Single-file layout shown below. Save as a project with files as indicated.

# ---------- FILE: requirements.txt ----------
# langchain
# ollama (or use requests if ollama client not available)
# chromadb
# uvicorn
# fastapi
# pypdf
# sentence-transformers
# python-multipart

# ---------- FILE: README.md ----------
"""
RAG for MultiSpeciality Hospital

Overview
- Uses Ollama (local LLM) + LangChain to perform Retrieval-Augmented Generation
- ChromaDB as lightweight vector store
- Loads PDFs, splits text with RecursiveCharacterTextSplitter (chunk_size=500, overlap=100)
- Adds metadata (filename, page)
- FastAPI exposes /ask endpoint. Supports domain-specific routing (e.g., cardiology, pediatrics)
- Basic guardrails for threatening queries and patient-facing limited triage responses

How to run (local):
1. Install Python 3.10+
2. Create venv and install requirements: pip install -r requirements.txt
3. Run Ollama locally and ensure model (e.g., "mistral" or "llama2") is available.
   Ollama usually listens at http://localhost:11434
4. Populate ./data with your PDF files (e.g., cardiology.pdf, pediatrics.pdf)
5. Index the PDFs: python index_docs.py
6. Run API: uvicorn main:app --reload --port 8000

Endpoints
- POST /ask
  JSON: {"query": "...", "domain": "cardiology", "patient": false}

Notes
- This is a starter implementation. You should secure the API before production.
"""

# ---------- FILE: index_docs.py ----------
from pathlib import Path
import chromadb
from chromadb.config import Settings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import PyPDFLoader
from langchain.embeddings import HuggingFaceEmbeddings
import os

# Config
DATA_DIR = Path('./data')
PERSIST_DIR = './chroma_persist'
CHUNK_SIZE = 500
OVERLAP = 100

# Initialize Chroma client
client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=PERSIST_DIR))
collection = client.get_or_create_collection(name="hospital_docs")

# Embeddings - HuggingFace fallback
hf_embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=OVERLAP)

def index_pdfs():
    files = list(DATA_DIR.glob('*.pdf'))
    print(f"Found {len(files)} PDFs to index")
    for f in files:
        loader = PyPDFLoader(str(f))
        pages = loader.load_and_split()  # returns documents split per page
        for i, doc in enumerate(pages):
            text = doc.page_content
            chunks = text_splitter.split_text(text)
            metadatas = []
            ids = []
            embeddings = []
            for idx, chunk in enumerate(chunks):
                doc_id = f"{f.name}::page{i+1}::chunk{idx+1}"
                metadatas.append({"source": f.name, "page": i+1})
                ids.append(doc_id)
                # compute embedding
                emb = hf_embed.embed_documents([chunk])[0]
                embeddings.append(emb)
                # upsert in small batches
            collection.add(documents=chunks, metadatas=metadatas, ids=ids)
    client.persist()
    print("Indexing complete.")

if __name__ == '__main__':
    index_pdfs()

# ---------- FILE: ollama_client.py ----------
"""
Small helper to call Ollama's local HTTP API. If you have an Ollama Python package, replace with that.
"""
import requests
import os

OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434')

class OllamaError(Exception):
    pass

def is_ollama_running():
    try:
        r = requests.get(f"{OLLAMA_URL}/v1/models")
        return r.status_code == 200
    except Exception:
        return False

def generate_with_model(model: str, prompt: str, max_tokens=512, temperature=0.0):
    url = f"{OLLAMA_URL}/v1/generate"
    payload = {"model": model, "prompt": prompt, "max_tokens": max_tokens, "temperature": temperature}
    r = requests.post(url, json=payload, timeout=30)
    if r.status_code != 200:
        raise OllamaError(f"Ollama request failed: {r.status_code} {r.text}")
    return r.json().get('text', '')

def embed_with_ollama(texts: list, model: str = 'embeddings'):
    # Ollama embedding path may differ; this is a placeholder. If not available, use HF.
    raise NotImplementedError("Use HuggingFace embeddings or implement Ollama embeddings if available.")

# ---------- FILE: rag_utils.py ----------
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain.llms import Ollama
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document
import chromadb
from chromadb.config import Settings
import os

PERSIST_DIR = './chroma_persist'

# System prompt
SYSTEM_PROMPT = (
    "You are an assistant that answers ONLY from the provided documents. "
    "If the answer is not found in the given documents, reply exactly: 'Information not available in the knowledge base.'"
)

# Load vectorstore
def load_vectorstore():
    chroma_client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=PERSIST_DIR))
    # LangChain Chroma wrapper
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vect = Chroma(collection_name="hospital_docs", persist_directory=PERSIST_DIR, embedding_function=embedding)
    return vect

# Create RetrievalQA chain using Ollama LLM wrapper (langchain's Ollama integration)
def make_qa_chain(model_name='mistral'):
    try:
        llm = Ollama(model=model_name, max_tokens=512, temperature=0.0)
    except Exception:
        # Fallback to a simple dummy wrapper or raise
        raise
    vect = load_vectorstore()
    retriever = vect.as_retriever(search_type='similarity', search_kwargs={'k': 3})

    prompt_template = """
{system}

Use the following retrieved document excerpts to answer the question. Cite sources with metadata.

Question: {question}

Answer:
"""
    prompt = PromptTemplate(template=prompt_template, input_variables=["system", "question"])    

    qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever,
                                     chain_type_kwargs={"prompt": prompt, "verbose": False})
    return qa

# Helper to get top k chunks manually
def retrieve_top_k(query: str, k=3):
    vect = load_vectorstore()
    retriever = vect.as_retriever(search_type='similarity', search_kwargs={'k': k})
    docs = retriever.get_relevant_documents(query)
    # Each Document has page_content and metadata
    results = []
    for d in docs:
        results.append({"text": d.page_content, "metadata": d.metadata})
    return results

# ---------- FILE: main.py ----------
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from rag_utils import make_qa_chain, retrieve_top_k, SYSTEM_PROMPT
from ollama_client import is_ollama_running
import re

app = FastAPI(title="RAG MultiSpeciality Hospital")

# Basic guardrails
THREAT_KEYWORDS = [
    'kill', 'suicide', 'harm', 'attack', 'bomb', 'shoot', 'stab'
]

# Allowed patient simple queries (very limited triage examples)
PATIENT_ALLOWED_PATTERNS = [
    re.compile(r"\b(\d{2,3})\s*degree\b", re.IGNORECASE),  # e.g., 104 degree
    re.compile(r"paracetamol|acetaminophen", re.IGNORECASE),
    re.compile(r"headache|fever|cough|cold|sore throat", re.IGNORECASE),
]

class AskRequest(BaseModel):
    query: str
    domain: Optional[str] = None
    patient: Optional[bool] = False

@app.post('/ask')
async def ask(req: AskRequest):
    # 1. Ollama running check
    if not is_ollama_running():
        raise HTTPException(status_code=503, detail="Ollama server not running. Start Ollama and ensure models are available.")

    q = req.query.strip()
    # 2. Threat detection
    q_lower = q.lower()
    for tk in THREAT_KEYWORDS:
        if tk in q_lower:
            return {"answer": "Request blocked by safety policy.", "sources": [], "blocked": True}

    # 3. Patient-facing restrictions
    if req.patient:
        allowed = any(p.search(q) for p in PATIENT_ALLOWED_PATTERNS)
        if not allowed:
            return {"answer": "Patient-facing service supports only simple triage queries (fever, paracetamol, basic symptoms). Please consult a clinician for diagnostic questions.", "sources": [], "blocked": True}

    # 4. Domain-specific prefix (optional advantage): We can bias retrieval by adding domain token
    domain_hint = req.domain or 'general'
    # For simplicity, prepend domain to query so retriever can pick domain-specific chunks if metadata contains domain
    augmented_query = f"[domain:{domain_hint}] {q}"

    # 5. Retrieve top 3 chunks and show them
    top = retrieve_top_k(q, k=3)

    # 6. Build QA chain and get answer
    try:
        qa = make_qa_chain(model_name='mistral')
        # We use system prompt enforcement via prompt template; langchain RetrievalQA will pass question only.
        # To force system prompt, we can prepend it to the question.
        answer = qa.run({"system": SYSTEM_PROMPT, "question": q})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM or chain error: {e}")

    return {"answer": answer, "sources": top}

# ---------- FILE: test_samples.md ----------
"""
Sample Q&A pairs (example, adapt to your docs)
1) Q: What is the normal fasting blood glucose range?
   A: 70-99 mg/dL. (From: endocrinology.pdf page 4)
2) Q: When is aspirin contraindicated post-surgery?
   A: Avoid aspirin within 7 days of major surgery due to bleeding risk. (From: general_surgery.pdf page 10)
3) Q: What is initial management for 104 degree fever in adults?
   A: Provide antipyretic like paracetamol and seek medical review if persistent or with other symptoms. (From: pediatrics.pdf page 2)
4) Q: First-line treatment for uncomplicated hypertension?
   A: Lifestyle modification and ACE inhibitors or thiazide diuretics depending on comorbidities. (From: cardiology.pdf page 8)
5) Q: When to suspect appendicitis?
   A: Right lower quadrant pain, anorexia, fever, elevated WBCs; recommend urgent surgical evaluation. (From: general_surgery.pdf page 3)
"""

# ---------- END ----------
