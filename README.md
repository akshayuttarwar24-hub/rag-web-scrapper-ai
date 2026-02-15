# rag-web-scrapper-ai
LLM with RAG using faiss db and pdf data search

rag-faiss-search-app/
│
├── rag/pdf_reader.py        # Extract text from PDF
├── rag/text_chunker.py      # Chunk text into segments
├── rag/embedder.py          # Generate embeddings
├── rag/vector_store.py      # FAISS HNSW index
├── rag/query_engine.py      # Query handling
├── main.py                  # Orchestration
├── config.py                # Orchestration
├── requiremnets.txt         # Orchestration
├── llm/clinet.py            # AI connectivity

