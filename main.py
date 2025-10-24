from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from advanced_rag import AdvancedRAG
from ollama_client import is_ollama_running
import re

app = FastAPI(title="RAG MultiSpeciality Hospital - Advanced Techniques")

# Initialize Advanced RAG system
advanced_rag = AdvancedRAG(persist_dir='./chroma_persist', model='mistral')

# System prompt for medical domain
SYSTEM_PROMPT = (
    "You are a medical knowledge assistant that answers ONLY from the provided documents. "
    "If the answer is not found in the given documents, reply exactly: "
    "'Information not available in the knowledge base.'"
)

# Add CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (including file:// for local HTML files)
    allow_credentials=False,  # Must be False when allow_origins is "*"
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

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
    technique: Optional[str] = 'ensemble'  # basic, decomposition, ensemble, fusion, adaptive, flare

@app.post('/ask')
async def ask(req: AskRequest):
    """
    Main endpoint for medical question answering with advanced RAG techniques.
    
    Supports multiple retrieval strategies:
    - basic: Standard semantic search
    - decomposition: Break complex queries into sub-questions
    - ensemble: Combine multiple retrieval strategies
    - fusion: RAG-Fusion with query variations
    - adaptive: Adjust retrieval based on query complexity
    - flare: Forward-Looking Active Retrieval with iterative context building
    """
    # 1. Ollama running check
    if not is_ollama_running():
        raise HTTPException(
            status_code=503, 
            detail="Ollama server not running. Start Ollama and ensure models are available."
        )

    q = req.query.strip()
    
    # 2. Threat detection (safety guardrail)
    q_lower = q.lower()
    for tk in THREAT_KEYWORDS:
        if tk in q_lower:
            return {
                "answer": "Request blocked by safety policy.",
                "sources": [],
                "blocked": True,
                "technique_used": req.technique
            }

    # 3. Patient-facing restrictions (guardrail for patient mode)
    if req.patient:
        allowed = any(p.search(q) for p in PATIENT_ALLOWED_PATTERNS)
        if not allowed:
            return {
                "answer": "Patient-facing service supports only simple triage queries (fever, paracetamol, basic symptoms). Please consult a clinician for diagnostic questions.",
                "sources": [],
                "blocked": True,
                "technique_used": req.technique
            }

    # 4. Advanced Retrieval based on selected technique
    try:
        if req.technique == 'flare':
            # FLARE returns both answer and sources
            answer, retrieved_docs = advanced_rag.flare_retrieve(
                query=q,
                domain=req.domain,
                max_iterations=2
            )
            sources = retrieved_docs
        else:
            # Other techniques: retrieve then generate
            retrieved_docs = advanced_rag.retrieve(
                query=q,
                domain=req.domain,
                technique=req.technique
            )
            
            # Generate answer with contextual compression
            answer = advanced_rag.generate_answer(
                query=q,
                documents=retrieved_docs,
                system_prompt=SYSTEM_PROMPT
            )
            sources = retrieved_docs
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"RAG pipeline error: {e}")

    return {
        "answer": answer,
        "sources": sources[:5],  # Return top 5 sources
        "technique_used": req.technique,
        "num_sources_retrieved": len(sources)
    }