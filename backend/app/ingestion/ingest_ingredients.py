import json
import os
from pathlib import Path
from typing import Any

import chromadb
from langchain_ollama import OllamaEmbeddings

ROOT = Path(__file__).resolve().parents[3]
DATA_FILE = ROOT / "data" / "ingredients" / "ingredients.json"
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", "C:/data/haoshijia_chroma_db"))
COLLECTION = "ingredients"


def _build_embeddings(docs: list[str]) -> list[list[float]]:
    """仅使用 Ollama 的 nomic-embed-text 生成向量。"""
    ollama_ef = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    )
    return ollama_ef.embed_documents(docs)


def _prepare_rows(rows: list[dict[str, Any]]) -> tuple[list[str], list[str], list[dict[str, Any]]]:
    ids, docs, metas = [], [], []
    for i, r in enumerate(rows, 1):
        rid = f"ingredient-{i}"
        text = (
            f"食材:{r['name']} "
            f"热量:{r['calories_per_100g']}kcal/100g "
            f"蛋白:{r['protein_per_100g']}g "
            f"脂肪:{r['fat_per_100g']}g "
            f"碳水:{r['carbs_per_100g']}g "
            f"适用:{'、'.join(r.get('suitable_for', []))} "
            f"过敏原:{'、'.join(r.get('allergens', []))} "
            f"宠物安全:{r.get('pet_safe_level', '')} "
            f"说明:{r.get('pet_notes', '')}"
        )
        ids.append(rid)
        docs.append(text)
        metas.append(
            {
                "name": r["name"],
                "type": "ingredient",
                "pet_safe_level": r.get("pet_safe_level", ""),
            }
        )
    return ids, docs, metas


def main() -> None:
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    if os.getenv("RESET_COLLECTION", "0") == "1":
        try:
            client.delete_collection(COLLECTION)
            print(f"[ingredients] deleted collection: {COLLECTION}")
        except Exception:
            pass
    col = client.get_or_create_collection(COLLECTION)

    rows = json.loads(DATA_FILE.read_text(encoding="utf-8-sig"))
    ids, docs, metas = _prepare_rows(rows)
    embeddings = _build_embeddings(docs)

    kwargs: dict[str, Any] = {"ids": ids, "documents": docs, "metadatas": metas, "embeddings": embeddings}
    col.upsert(**kwargs)
    print(f"[ingredients] upserted: {len(ids)} | collection={COLLECTION} | chroma_dir={CHROMA_DIR}")


if __name__ == "__main__":
    main()
