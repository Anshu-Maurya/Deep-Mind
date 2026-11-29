import re

from rag import vector_store
from rag.embedding import embedder

MAX_DISTANCE = 1.45
ARTICLE_MAX_DISTANCE = 1.75
ARTICLE_PATTERN = re.compile(r"\barticle\s+(\d+[A-Za-z]*)\b", re.IGNORECASE)
FIRST_CONTENT_PAGE = 32
FIRST_SCHEDULE_PAGE = 284


def search_documents(question, n_results=5):
    """Retrieve relevant Indian Constitution chunks for a question in one query."""
    question_embedding = embedder.create_embeddings([question])[0].tolist()

    filters = [
        {"topic": "Indian Constitution"},
        {"page_number": {"$gte": FIRST_CONTENT_PAGE}},
    ]
    max_distance = MAX_DISTANCE

    article_match = ARTICLE_PATTERN.search(question)
    if article_match:
        filters.append({"page_number": {"$lt": FIRST_SCHEDULE_PAGE}})
        max_distance = ARTICLE_MAX_DISTANCE

    query_kwargs = {
        "query_embeddings": [question_embedding],
        "n_results": n_results,
        "where": {"$and": filters},
        "include": ["documents", "metadatas", "distances"],
    }

    if article_match:
        article_num = article_match.group(1).upper()
        query_kwargs["where_document"] = {
            "$regex": rf"(?:^|\n|\[){re.escape(article_num)}\.[\s\S]{{0,160}}\.—"
        }

    raw = vector_store.collection.query(**query_kwargs)

    documents = (raw.get("documents") or [[]])[0]
    metadatas = (raw.get("metadatas") or [[]])[0]
    distances = (raw.get("distances") or [[]])[0]

    results = []
    for text, metadata, distance in zip(documents, metadatas, distances):
        if distance is None or distance > max_distance:
            continue
        meta = metadata or {}
        relevance = round(max(0.0, 1.0 - (float(distance) / 2.0)), 3)
        results.append({
            "text": text,
            "metadata": meta,
            "distance": round(float(distance), 4),
            "relevance": relevance,
        })

    if article_match and results:
        article_num = article_match.group(1).upper()
        exact_line = re.compile(
            rf"(?:^|\n|\[){re.escape(article_num)}\.[^\n]{{0,120}}\.—"
        )
        results.sort(key=lambda item: (0 if exact_line.search(item["text"]) else 1, item["distance"]))

    return results
