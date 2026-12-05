"""Evaluate retrieval. Run from the prepbrain folder: python eval.py

test_questions.json: [{"question": "...", "expected_chunk": "file_stem#section" or null}]
null means the notes should NOT answer it (correct behavior is a refusal).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from rag import Retriever  # noqa: E402

tests = json.loads(Path(__file__).with_name("test_questions.json").read_text(encoding="utf-8"))
r = Retriever(Path(__file__).parent / "data" / "notes")

answerable = [t for t in tests if t["expected_chunk"]]
unanswerable = [t for t in tests if not t["expected_chunk"]]

hit5 = cited_ok = answered = refused_ok = 0
for t in answerable:
    ans = r.answer(t["question"], k=5)
    ids = [h.chunk.chunk_id for h in ans.sources]
    hit5 += t["expected_chunk"] in ids
    if not ans.refused:
        answered += 1
        cited_ok += bool(ids) and ids[0] == t["expected_chunk"]
    else:
        print(f"MISS (refused): {t['question']}")

for t in unanswerable:
    if r.answer(t["question"]).refused:
        refused_ok += 1
    else:
        print(f"FALSE ANSWER: {t['question']}")

pct = lambda a, b: f"{100 * a / b:.1f}% ({a}/{b})" if b else "n/a"
print(f"\nRecall@5:          {pct(hit5, len(answerable))}")
print(f"Citation accuracy: {pct(cited_ok, answered)}")
print(f"Correct refusals:  {pct(refused_ok, len(unanswerable))}")
