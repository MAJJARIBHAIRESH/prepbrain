"""Retrieval: query rewrite -> metadata filter -> TF-IDF search -> refusal -> cited answer."""
import re
from dataclasses import dataclass

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from ingest import Chunk, load_corpus

QUERY_REWRITES = {
    "that sliding window thing": "sliding window technique",
    "the cycle thing": "cycle detection topological sort",
    "vector db": "vector database",
    "that coin dp thing": "coin change problem dynamic programming",
    "hash ring": "consistent hashing",
}
REFUSAL = "Not in your notes."


@dataclass
class Hit:
    chunk: Chunk
    score: float


@dataclass
class Answer:
    text: str
    refused: bool
    query_used: str
    filters: dict
    sources: list


def rewrite_query(q: str) -> str:
    low = q.lower()
    for vague, clear in QUERY_REWRITES.items():
        low = low.replace(vague, clear)
    return low


def extract_filters(q: str, known: dict) -> tuple[dict, str]:
    low, filters = q.lower(), {}
    for field_name, values in known.items():
        for v in values:
            v_low = v.lower()
            stem = v_low[:-1] if v_low.endswith("s") and len(v_low) > 3 else v_low
            pattern = rf"\b{re.escape(stem)}s?\b"
            if re.search(pattern, low):
                filters[field_name] = v
                low = re.sub(pattern, "", low)
                break
    low = re.sub(r"\b(questions?|notes?|problems?)\b", "", low)
    return filters, " ".join(low.split())


class Retriever:
    def __init__(self, notes_dir="data/notes", min_score=0.17):
        self.chunks = load_corpus(notes_dir)
        if not self.chunks:
            raise ValueError(f"No notes found in {notes_dir}")
        self.min_score = min_score
        self.vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
        self.matrix = self.vec.fit_transform([f"{c.title} {c.text}" for c in self.chunks])
        self.known = {
            k: sorted({c.meta.get(k, "") for c in self.chunks} - {""})
            for k in ("company", "year", "topic", "difficulty")
        }

    def search(self, question, k=5, filters=None):
        query = rewrite_query(question)
        if filters is None:
            filters, query = extract_filters(query, self.known)
        scores = (self.matrix @ self.vec.transform([query]).T).toarray().ravel()
        hits = [
            Hit(self.chunks[i], float(scores[i]))
            for i in np.argsort(-scores)
            if scores[i] > 0 and all(
                self.chunks[i].meta.get(f, "").lower() == v.lower() for f, v in filters.items()
            )
        ]
        return query, filters, hits[:k]

    def answer(self, question, k=5):
        query, filters, hits = self.search(question, k=k)
        if not hits or hits[0].score < self.min_score:
            return Answer(REFUSAL, True, query, filters, hits)
        top = hits[0].chunk
        return Answer(top.text.replace("\n", ": ", 1), False, query, filters, hits)


def cite(chunk: Chunk) -> str:
    where = f", {chunk.location}" if chunk.location else ""
    return f"{chunk.meta['file']} - \"{chunk.title}\"{where}"
