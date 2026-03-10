"""
Simple semantic retrieval prototype using:
- Dataset: apexlearningcurve/Amazon-Search-Benchmark
- Encoder: MiniLM (via sentence-transformers)
- Index: FAISS (inner product / cosine similarity)

This is intended as an initial, out-of-the-box (OOB) experiment.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict, Any

import faiss
import numpy as np
from datasets import load_dataset
from sentence_transformers import SentenceTransformer


DATASET_NAME = "apexlearningcurve/Amazon-Search-Benchmark"
DEFAULT_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@dataclass
class RetrievalResult:
    score: float
    product_text: str
    raw_item: Dict[str, Any]


def load_queries_split(split: str = "test"):
    """
    Load the query-product benchmark split.

    According to the dataset card, the test split includes:
      - product_text
      - short_query
      - long_query
      - queries_old
    """
    ds = load_dataset(DATASET_NAME, split=split)
    return ds


def build_faiss_index(
    model_name: str = DEFAULT_MODEL_NAME,
    split: str = "test",
) -> tuple:
    """
    Build a FAISS index over product_text embeddings using MiniLM.

    For this initial prototype, we:
      - Use the 20k-row test split as the product corpus.
      - Embed the product_text field.
      - Use an inner-product index with normalized embeddings (equivalent to cosine similarity).
    """
    dataset = load_queries_split(split=split)
    product_texts: List[str] = dataset["product_text"]

    model = SentenceTransformer(model_name)

    embeddings = model.encode(
        product_texts,
        batch_size=64,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    if not isinstance(embeddings, np.ndarray):
        embeddings = np.asarray(embeddings)

    dim = embeddings.shape[1]

    # Inner-product index; with normalized vectors, this corresponds to cosine similarity.
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    return dataset, index, model


def retrieve(
    query: str,
    dataset,
    index: faiss.Index,
    model: SentenceTransformer,
    top_k: int = 5,
) -> List[RetrievalResult]:
    """
    Embed a free-text query and retrieve top_k products from the FAISS index.
    """
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    scores, indices = index.search(query_embedding, top_k)
    scores = scores[0]
    indices = indices[0]

    results: List[RetrievalResult] = []
    for score, idx in zip(scores, indices):
        item = dataset[int(idx)]
        results.append(
            RetrievalResult(
                score=float(score),
                product_text=item.get("product_text", ""),
                raw_item=item,
            )
        )
    return results


def interactive_demo(
    model_name: str = DEFAULT_MODEL_NAME,
    split: str = "test",
    top_k: int = 5,
) -> None:
    """
    Run a simple CLI loop for ad-hoc semantic search.
    """
    print(f"Loading dataset '{DATASET_NAME}' (split='{split}')...")
    dataset, index, model = build_faiss_index(model_name=model_name, split=split)
    print("Index built. You can now type queries (empty input to exit).\n")

    while True:
        query = input("Query> ").strip()
        if not query:
            print("Exiting.")
            break

        print(f"\nTop {top_k} results for: {query!r}\n")
        results = retrieve(query, dataset, index, model, top_k=top_k)
        for rank, res in enumerate(results, start=1):
            preview = res.product_text.replace("\n", " ")
            if len(preview) > 240:
                preview = preview[:240] + "..."
            print(f"{rank}. score={res.score:.4f}")
            print(f"   {preview}\n")


if __name__ == "__main__":
    interactive_demo()

