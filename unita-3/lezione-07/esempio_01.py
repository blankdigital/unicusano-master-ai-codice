# rag_system.py
"""
Sistema RAG completo. Usa ChromaDB come vector store.
Il pattern è lo stesso con qualsiasi vector DB (Pinecone, Weaviate, Qdrant...).
"""

import os
import json
from pathlib import Path
from openai import OpenAI
import chromadb
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

# ── Step 1-4: Indicizzazione documenti ──────────────────────────

def create_knowledge_base(docs_folder: str, collection_name: str = "knowledge"):
    """Carica documenti, chunka, embedda, salva."""

    # ChromaDB locale (persiste su disco)
    chroma_client = chromadb.PersistentClient(path="./chroma_db")
    collection = chroma_client.get_or_create_collection(name=collection_name)

    # Carica tutti i .txt dalla cartella
    docs_path = Path(docs_folder)
    documents = []
    metadatas = []
    ids = []

    for i, file_path in enumerate(docs_path.glob("*.txt")):
        text = file_path.read_text(encoding="utf-8")

        # Chunking semplice: spezza per paragrafi o per dimensione
        chunks = chunk_text(text, chunk_size=500, overlap=50)

        for j, chunk in enumerate(chunks):
            doc_id = f"{file_path.stem}_{j}"
            documents.append(chunk)
            metadatas.append({"source": file_path.name, "chunk": j})
            ids.append(doc_id)

    # ChromaDB genera embedding automaticamente (usa un modello locale)
    # Per embedding OpenAI, passare embedding_function custom
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Indicizzati {len(documents)} chunk da {docs_path}")
    return collection

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list:
    """Spezza testo in chunk con overlap."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk.strip())
        start = end - overlap
    return chunks

# ── Step 5-8: Query con RAG ────────────────────────────────────

def query_rag(question: str, collection_name: str = "knowledge") -> dict:
    """Cerca documenti rilevanti e genera risposta."""

    chroma_client = chromadb.PersistentClient(path="./chroma_db")
    collection = chroma_client.get_collection(name=collection_name)

    # Cerca i 3 chunk più rilevanti
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    # Costruisci contesto dai risultati
    context_parts = []
    sources = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        context_parts.append(doc)
        sources.append(meta["source"])

    context = "\n\n---\n\n".join(context_parts)

    # Genera risposta con contesto
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Rispondi alla domanda usando SOLO il contesto fornito. "
                    "Se il contesto non contiene la risposta, di' 'Non ho informazioni su questo.' "
                    "Cita la fonte quando possibile."
                )
            },
            {
                "role": "user",
                "content": f"Contesto:\n{context}\n\nDomanda: {question}"
            }
        ],
        temperature=0
    )

    return {
        "answer": response.choices[0].message.content,
        "sources": list(set(sources)),
    }

# ── Test ────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Crea knowledge base di esempio
    kb_folder = Path("./knowledge_base")
    kb_folder.mkdir(exist_ok=True)

    (kb_folder / "azienda.txt").write_text(
        "Demo Srl è stata fondata nel 2017. "
        "Ci occupiamo di growth marketing per brand e-commerce nel settore lusso. "
        "Il team è composto da 8 persone tra Milano e Roma.",
        encoding="utf-8"
    )

    (kb_folder / "servizi.txt").write_text(
        "Offriamo servizi di: performance marketing, SEO, "
        "sviluppo e-commerce Shopify, automazioni AI, consulenza strategica. "
        "Il nostro approccio è data-driven con focus sul ROI misurabile.",
        encoding="utf-8"
    )

    # Indicizza
    collection = create_knowledge_base("./knowledge_base")

    # Query
    result = query_rag("Quando è stata fondata l'azienda?")
    print(f"Risposta: {result['answer']}")
    print(f"Fonti: {result['sources']}")

    result = query_rag("Quali servizi offrite?")
    print(f"\nRisposta: {result['answer']}")
    print(f"Fonti: {result['sources']}")
