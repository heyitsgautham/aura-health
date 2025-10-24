# Copilot Instructions

## Global Guidelines
- Keep the code logic simple, clean, and commented
- Don't create unwanted .md files
- Keep file lengths reasonable and focused
- Never start any server or kill any server I will handle that

## Task Given

RAG Implementation & Deployment 

Task 1 – Basic RAG Setup Install Ollama and run a small open-source model (e.g., mistral, llama2) Use LangChain to connect the model Pick a light vector DB (ChromaDB) Load 1–2 PDFs, split the text, and create embeddings using Hugging Face or Ollama's embedding model Store the vectors in the database Test a basic retrieval: Input a query and show top 3 matching text chunks 

Task 2 – Better Chunking + Metadata Use RecursiveCharacterTextSplitter with chunk_size=500 and overlap=100 Add simple metadata (file name and page number) Test again to check that search results include metadata info 

Task 3 – Improve Prompts & Evaluate Write a short system prompt: "Answer only from the given documents. If not found, say: 'Information not available in the knowledge base.'" Create 5 sample Q&A pairs from your docs Check the following: Did the retrieved text contain the answer? Did the model stay within context? 

Task 4 – Expose as an API Use FastAPI to create one /ask endpoint The endpoint should accept a JSON query and return answer + sources Add simple error handling (if Ollama not running, etc.) Optional: Add a short README on how to run the app 

Implement the RAG for a MultiSpeciality Hospital , where multi domain doctor will access the same app but get the result according to their domain - built it in a way it is domain specific and implement the guardrail to prevent the threating queries. Additonally try to build an Patient facing end were they get result to limited queries like 104 degree needs treatment or parcetomol is enough
