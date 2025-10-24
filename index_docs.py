from pathlib import Path
import chromadb
from chromadb.config import Settings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

# Config
DATA_DIR = Path('./data')
PERSIST_DIR = './chroma_persist'
CHUNK_SIZE = 500
OVERLAP = 100

# Initialize Chroma client
client = chromadb.PersistentClient(path=PERSIST_DIR)
collection = client.get_or_create_collection(name="hospital_docs")

# Embeddings - HuggingFace
hf_embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=OVERLAP)

def index_documents():
    # Support both .txt and .pdf files
    txt_files = list(DATA_DIR.glob('*.txt'))
    pdf_files = list(DATA_DIR.glob('*.pdf'))
    all_files = txt_files + pdf_files

    print(f"Found {len(all_files)} files to index ({len(txt_files)} txt, {len(pdf_files)} pdf)")

    for f in all_files:
        # Infer domain from filename (e.g., neurology.txt or neurology.pdf -> neurology)
        domain = f.stem.lower()  # remove extension and lowercase

        if f.suffix.lower() == '.txt':
            loader = TextLoader(str(f))
        elif f.suffix.lower() == '.pdf':
            loader = PyPDFLoader(str(f))
        else:
            print(f"Skipping unsupported file type: {f}")
            continue

        docs = loader.load()

        for doc in docs:
            text = doc.page_content
            chunks = text_splitter.split_text(text)

            metadatas = []
            ids = []
            embeddings = []

            for idx, chunk in enumerate(chunks):
                doc_id = f"{f.name}::chunk{idx+1}"
                # Enhanced metadata
                metadata = {
                    "source": f.name,
                    "domain": domain,
                    "file_type": f.suffix.lower(),
                    "chunk_id": idx + 1
                }
                # Add page number if available (PDFs have this)
                if hasattr(doc, 'metadata') and 'page' in doc.metadata:
                    metadata["page"] = doc.metadata['page']

                metadatas.append(metadata)
                ids.append(doc_id)
                # compute embedding
                emb = hf_embed.embed_documents([chunk])[0]
                embeddings.append(emb)

            # Batch add to collection
            if chunks:
                collection.add(documents=chunks, metadatas=metadatas, ids=ids, embeddings=embeddings)

    print("Indexing complete.")

if __name__ == '__main__':
    index_documents()