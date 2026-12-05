# PrepBrain: RAG over your interview-prep notes

Ask a question, get an answer from your own notes with the exact source (file, section, page or video timestamp). If the notes don't cover it, it says "Not in your notes."

## Planned structure
```
prepbrain/
  requirements.txt        scikit-learn, streamlit
  app.py                  Streamlit chat UI
  eval.py                 Recall@5, citation accuracy, correct refusals
  test_questions.json     ~30 questions from your own notes
  src/ingest.py           load notes, split by "## " topic, attach metadata
  src/rag.py              query rewrite, metadata filter, TF-IDF search, refusal, citations
  data/notes/*.md         your notes (metadata header + one "## " section per topic)
```

## Note file format
```
company: Amazon
year: 2026
topic: graphs
difficulty: medium
source: my_notes.pdf
---
## Sliding window technique
Your notes here...
(page 3)        or   [00:09:45] for a video timestamp
```

## How it works
1. Ingest: split by topic, not token count. Attach company, year, topic, difficulty and source metadata.
2. Embed: TF-IDF vectors, so no API key is needed. Swap in sentence-transformers or an API embedding later.
3. Query rewrite: map vague phrases to clear terms ("that sliding window thing" becomes "sliding window technique").
4. Metadata filter: "Amazon graph questions from 2026" searches only chunks where company=Amazon and year=2026.
5. Retrieve: top-k by cosine similarity.
6. Refuse: if the best score is below a threshold, answer "Not in your notes."
7. Cite: every answer shows its source.

## Run
```bash
pip install -r requirements.txt
python src/ingest.py data/notes   # preview chunks and metadata
python eval.py                    # measure your numbers
streamlit run app.py              # chat UI
```

## Evaluate
Write about 30 questions from your own notes. Use `expected_chunk` = `file_stem#section_number`, or `null` for questions your notes don't cover. Only put the measured numbers on your resume.
