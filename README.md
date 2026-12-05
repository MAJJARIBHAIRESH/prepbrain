<div align="center">

<div align="center">

# 🧠 PrepBrain
### *Stop scrolling through messy folders at 2 AM before an interview. Just ask your notes.*

[![Live Demo](https://shields.io🚀_Live_Demo-Open_PrepBrain-FF4B4B?style=for-the-badge)](https://prepbrain-94zw6qqyjeqevxnvrtzbnp.streamlit.app/)

[![Python](https://shields.io)](https://python.org)
[![Streamlit](https://shields.io)](https://prepbrain-94zw6qqyjeqevxnvrtzbnp.streamlit.app/)
[![Scikit-Learn](https://shields.io)](https://scikit-learn.org)
[![Ollama](https://shields.io)](https://ollama.com)
[![Eval](https://shields.io)](#📊-30-question-benchmark-results)


---

**PrepBrain** is a fast, zero-API-cost **Retrieval-Augmented Generation (RAG)** assistant that answers questions strictly from *your own* interview-prep notes—complete with exact file names, section titles, PDF page numbers, and video timestamps.  

If a topic isn't in your notes, PrepBrain refuses with **`"Not in your notes."`** instead of making things up. 🚫🤥

</div>

---

## ✨ Why PrepBrain Rocks

* 🧩 **Topic-Aware Chunking (`src/ingest.py`)** — Splits markdown notes by `## ` headings instead of arbitrary token counts so every concept stays 100% intact.
* 🪄 **Smart Query Rewriting (`src/rag.py`)** — Translates half-remembered 2 AM thoughts (*"that sliding window thing"*, *"hash ring"*) into exact technical terms automatically.
* 🎯 **Auto-Metadata Filtering (`src/rag.py`)** — Ask *"Amazon graph questions from 2026 about islands"* and PrepBrain auto-extracts `company=Amazon` and `year=2026` before searching.
* 📍 **Pinpoint Citations** — Shows the exact file, section, PDF `(page X)`, or YouTube `[HH:MM:SS]` timestamp alongside a cosine similarity score.
* 🛡️ **Strict Anti-Hallucination Refusal** — Blocks low-confidence keyword noise below `0.17` similarity so you never study fake answers.
* 🦙 **Local LLM Synthesis (`src/llm.py`)** — Toggle **Ollama (`llama3.2`)** on locally for natural-language synthesis, or run in instant zero-dependency retrieval mode in the cloud.

---

## 📊 30-Question Benchmark Results

Evaluated via `python eval.py` across **22 in-scope questions** (direct lookups, vague queries, and metadata-filtered queries) and **8 out-of-scope trap questions**:

| Metric | Score | What It Proves |
| :--- | :---: | :--- |
| 🎯 **Recall@5** | **100.0% (22/22)** | Every valid question retrieves the exact target note inside the top 5 results |
| 📌 **Citation Accuracy** | **100.0% (22/22)** | The exact right note chunk is ranked **#1** every single time |
| 🛡️ **Correct Refusals** | **100.0% (8/8)** | Out-of-scope questions are cleanly rejected with `"Not in your notes."` |

---

## ⚙️ Under the Hood

```text
💬 User Question ("Amazon graph questions from 2026 about islands")
       │
       ▼
🪄 Query Rewriter ──────► Expands slang ("that coin dp thing" → "coin change problem")
       │
       ▼
🎯 Metadata Extractor ──► Auto-locks filters: {company: "Amazon", year: "2026"}
       │
       ▼
🔍 N-Gram TF-IDF Search ► Title-boosted cosine similarity across filtered chunks
       │
       ├──► Score < 0.17 ──► 🛡️ "Not in your notes."
       │
       └──► Score ≥ 0.17 ──► 📌 Cited Answer + Exact File / Page / Video Timestamp
```

---

## 💬 Try Asking PrepBrain

| Query Type | Example Prompt | What Happens |
| :--- | :--- | :--- |
| **Direct Lookup** | `What is chunking in RAG?` | Returns answer + `rag_video_notes.md, video @ 00:04:10` |
| **Vague Memory** | `that sliding window thing` | Rewrites query → retrieves `Sliding window technique` |
| **Metadata Filter** | `Google dynamic programming notes from 2026 on longest increasing subsequence` | Filters `company=Google, year=2026` + cites `(page 7)` |
| **Trap / Out-of-Scope** | `How do I fine-tune a model with LoRA?` | Refuses cleanly with `"Not in your notes."` |

---

## 🗂️ Project Structure

```text
prepbrain/
├── app.py                  # Interactive Streamlit chat UI & sidebar filters
├── eval.py                 # Automated Recall@5, citation & refusal benchmark
├── test_questions.json     # 30-question evaluation suite (22 positive, 8 negative)
├── requirements.txt        # Lightweight dependencies (streamlit, scikit-learn, numpy)
├── src/
│   ├── ingest.py           # Markdown & metadata parser with page/timestamp extraction
│   ├── rag.py              # Query rewriter, metadata filter & TF-IDF retrieval engine
│   └── llm.py              # Optional local Ollama (llama3.2) answer generator
└── data/
    └── notes/              # Structured interview-prep notes (*.md)
```

---

## 🚀 Quickstart

```bash
# 1. Clone the repository
git clone https://github.com
cd prepbrain

# 2. Install dependencies
pip install -r requirements.txt

# 3. Preview parsed chunks & metadata
python src/ingest.py data/notes

# 4. Run the 30-question evaluation benchmark
python eval.py

# 5. Launch the web app
streamlit run app.py
```

---

<div align="center">

Built with 🧠 & ☕ by **[MAJJARIBHAIRESH](https://github.com)**

</div>
