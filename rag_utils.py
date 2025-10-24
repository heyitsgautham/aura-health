from ollama_client import generate_with_model
import chromadb
import os

PERSIST_DIR = './chroma_persist'

# System prompt
SYSTEM_PROMPT = (
    "You are an assistant that answers ONLY from the provided documents. "
    "If the answer is not found in the given documents, reply exactly: 'Information not available in the knowledge base.'"
)

# Load vectorstore
def load_vectorstore():
    client = chromadb.PersistentClient(path=PERSIST_DIR)
    collection = client.get_collection(name="hospital_docs")
    return collection

# Create QA function using Ollama directly
def make_qa_chain(model_name='mistral'):
    # Return a function that takes question and system, retrieves, and generates
    def qa_func(system, question, domain=None):
        collection = load_vectorstore()
        # Query with domain filter if provided
        if domain:
            results = collection.query(query_texts=[question], n_results=3, where={"domain": domain})
        else:
            results = collection.query(query_texts=[question], n_results=3)
        context = "\n".join(results['documents'][0]) if results['documents'] else ""
        prompt = f"{system}\n\nContext:\n{context}\n\nQuestion: {question}\n\nAnswer:"
        try:
            answer = generate_with_model(model_name, prompt, max_tokens=512, temperature=0.0)
            return answer
        except Exception as e:
            raise Exception(f"Ollama error: {e}")
    return qa_func

# Helper to get top k chunks manually
def retrieve_top_k(query: str, k=3, domain=None):
    collection = load_vectorstore()
    if domain:
        results = collection.query(query_texts=[query], n_results=k, where={"domain": domain})
    else:
        results = collection.query(query_texts=[query], n_results=k)
    # Format results
    top = []
    if results['documents']:
        for i, doc in enumerate(results['documents'][0]):
            metadata = results['metadatas'][0][i] if results['metadatas'] else {}
            top.append({"text": doc, "metadata": metadata})
    return top