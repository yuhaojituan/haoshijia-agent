import os
from pathlib import Path
from typing import Any

import chromadb
from langchain_ollama import OllamaEmbeddings

CHROMA_DIR = Path(os.getenv("CHROMA_DIR", "C:/data/haoshijia_chroma_db"))
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
EMBED_MODEL = "nomic-embed-text"
COLLECTIONS = ("ingredients", "recipes", "rules")

_embedder = OllamaEmbeddings(model=EMBED_MODEL, base_url=OLLAMA_BASE_URL)


def _normalize(result: dict[str, Any]) -> list[dict[str, Any]]:
    ids = (result.get("ids") or [[]])[0]
    docs = (result.get("documents") or [[]])[0]
    metas = (result.get("metadatas") or [[]])[0]
    dists = (result.get("distances") or [[]])[0]

    items: list[dict[str, Any]] = []
    for i in range(len(ids)):
        items.append(
            {
                "id": ids[i],
                "document": docs[i] if i < len(docs) else "",
                "metadata": metas[i] if i < len(metas) else {},
                "distance": dists[i] if i < len(dists) else None,
            }
        )
    return items


def _query_collection(
    client: chromadb.PersistentClient, collection_name: str, query_embedding: list[float], top_k: int
) -> list[dict[str, Any]]:
    try:
        col = client.get_collection(collection_name)
    except Exception:
        return []

    res = col.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    return _normalize(res)


def retrieve_knowledge(query: str, top_k: int = 5) -> dict[str, list[dict[str, Any]]]:
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    q_emb = _embedder.embed_query(query)

    return {
        "ingredients": _query_collection(client, "ingredients", q_emb, top_k),
        "recipes": _query_collection(client, "recipes", q_emb, top_k),
        "rules": _query_collection(client, "rules", q_emb, top_k),
    }

