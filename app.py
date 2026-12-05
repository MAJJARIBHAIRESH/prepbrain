"""Streamlit chat UI. Run: streamlit run app.py"""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent / "src"))
from rag import Retriever, cite  # noqa: E402
from llm import OllamaError, generate_answer  # noqa: E402

st.set_page_config(page_title="PrepBrain", page_icon="🧠")
st.title("PrepBrain: answers from your own interview notes")


@st.cache_resource
def get_retriever():
    return Retriever(Path(__file__).parent / "data" / "notes")


r = get_retriever()

with st.sidebar:
    st.header("Settings")
    use_llm = st.toggle("Write answer with Ollama (local only)", value=False)
    st.header("Filters (optional)")
    company = st.selectbox("Company", ["Any"] + r.known["company"])
    year = st.selectbox("Year", ["Any"] + r.known["year"])
    topic = st.selectbox("Topic", ["Any"] + r.known["topic"])
    st.caption(f"{len(r.chunks)} chunks indexed")

question = st.text_input("Ask a question", placeholder="e.g. What is the sliding window technique?")

if question:
    chosen = {k: v for k, v in {"company": company, "year": year, "topic": topic}.items() if v != "Any"}
    query, filters, hits = r.search(question, k=5, filters=chosen or None)
    refused = not hits or hits[0].score < r.min_score

    if refused:
        st.markdown("**Answer:** Not in your notes.")
    elif use_llm:
        try:
            text = generate_answer(query, hits[:3])
        except OllamaError:
            st.info("Local Ollama server not detected — showing direct retrieval answer.")
            text = hits[0].chunk.text.replace("\n", ": ", 1)
        st.markdown(f"**Answer:** {text}")
    else:
        st.markdown(f"**Answer:** {hits[0].chunk.text.replace(chr(10), ': ', 1)}")

    st.caption(f"Rewritten query: `{query}` · filters: {chosen or filters or 'none'}")
    if not refused:
        st.markdown("**Sources**")
        for h in hits[:3]:
            st.markdown(f"- {cite(h.chunk)} (score {h.score:.2f})")
