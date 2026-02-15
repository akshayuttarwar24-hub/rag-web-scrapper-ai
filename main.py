from rag.pdf_reader import PDFReader
from rag.text_chunker import TextChunker
from rag.embedder import Embedder
from rag.vector_store import VectorStore
from rag.query_engine import QueryEngine
from llm.client import GeminiClient


def run_pipeline(pdf_path: str):
    pdf_reader = PDFReader(pdf_path)
    
    text_chunker = TextChunker(pdf_reader.extract_text_from_pdf())
    
    embedder = Embedder()
    embeddings = embedder.embed_documents(text_chunker.chunk_text())
    
    vector_store = VectorStore(dimension=embeddings.shape[1])
    vector_store.add_embeddings(embeddings)
    
    query_engine = QueryEngine(embedder, vector_store, text_chunker.chunk_text())
    
    return query_engine

def user_query(query_engine: QueryEngine, query: str):
    results = query_engine.get_relevant_chunks(query, k=5)

    return results 

def ask_gemini(query: str, context: list[str]) -> str: 
    prompt = f"Use the following context to answer:\n\n{context}\n\nQuestion: {query}"
    response = GeminiClient().call(prompt)
    return response

if __name__ == "__main__": 
    query_engine = run_pipeline("summary1.pdf")
    while True:
        query = input("User: ")
        results = user_query(query_engine, query)
        print(""ask_gemini(query, [chunk for chunk, dist in results]))   
    
