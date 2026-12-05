"""Streamlit chat UI with live backend RAG pipeline visualization. Run: streamlit run app.py"""
import sys
import time
from pathlib import Path
import streamlit as st

sys.path.insert(0, str(Path(__file__).parent / "src"))
from rag import Retriever, cite  # noqa: E402
from llm import OllamaError, generate_answer  # noqa: E402

st.set_page_config(page_title="PrepBrain · Live RAG Pipeline", page_icon="🧠", layout="wide")

# Custom Neon Dark Pipeline CSS
st.markdown("""
<style>
.pipeline-wrap {
    background: radial-gradient(circle at 50% 50%, #0f172a 0%, #020617 100%);
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 1.4rem 1rem;
    margin: 1rem 0 1.5rem 0;
    box-shadow: 0 10px 30px rgba(14, 165, 233, 0.15);
}
.pipeline-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    flex-wrap: wrap;
}
.node-card {
    flex: 1;
    min-width: 140px;
    background: rgba(15, 23, 42, 0.85);
    border: 1.5px solid #334155;
    border-radius: 14px;
    padding: 0.9rem 0.6rem;
    text-align: center;
    color: #94a3b8;
    transition: all 0.3s ease;
}
.node-active {
    border-color: #38bdf8;
    color: #f8fafc;
    box-shadow: 0 0 18px rgba(56, 189, 248, 0.45);
    transform: translateY(-2px);
}
.node-done {
    border-color: #22c55e;
    color: #f8fafc;
    box-shadow: 0 0 14px rgba(34, 197, 94, 0.3);
}
.node-refused {
    border-color: #ef4444;
    color: #fecaca;
    box-shadow: 0 0 14px rgba(239, 68, 68, 0.35);
}
.node-icon { font-size: 1.5rem; margin-bottom: 0.3rem; }
.node-title { font-weight: 700; font-size: 0.88rem; margin-bottom: 0.2rem; }
.node-sub { font-size: 0.72rem; color: #94a3b8; min-height: 1.1rem; }
.connector {
    color: #38bdf8;
    font-weight: 900;
    font-size: 1.2rem;
    text-shadow: 0 0 10px #38bdf8;
}
.answer-card {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    border: 1px solid #4f46e5;
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    color: #f1f5f9;
    margin-bottom: 1rem;
    box-shadow: 0 8px 20px rgba(79, 70, 229, 0.2);
}
</style>
""", unsafe_allow_html=True)

def render_pipeline(placeholder, steps):
    """Renders the 5-stage visual backend pipeline."""
    cards = []
    for idx, s in enumerate(steps):
        cls = f"node-card node-{s['state']}"
        badge = "✅" if s["state"] == "done" else ("⏳" if s["state"] == "active" else ("🛡️" if s["state"] == "refused" else "⚪"))
        cards.append(f"""
        <div class="{cls}">
            <div class="node-icon">{s['icon']}</div>
            <div class="node-title">{s['title']}</div>
            <div class="node-sub">{s['detail']}</div>
            <div style="margin-top:4px;font-size:0.85rem;">{badge}</div>
        </div>
        """)
        if idx < len(steps) - 1:
            cards.append('<div class="connector">━━▶</div>')
    html = f'<div class="pipeline-wrap"><div class="pipeline-row">{"".join(cards)}</div></div>'
    placeholder.markdown(html, unsafe_allow_html=True)

@st.cache_resource
def get_retriever():
    return Retriever(Path(__file__).parent / "data" / "notes")

r = get_retriever()

st.title("🧠 PrepBrain: Live RAG Pipeline & Notes Assistant")
st.caption("Watch every backend stage—Query Rewriting, Metadata Filtering, TF-IDF Search, Guardrail Check & Generation—in real time.")

with st.sidebar:
    st.header("⚙️ Settings")
    use_llm = st.toggle("Write answer with Ollama (local only)", value=False)
    animate = st.toggle("Animate pipeline steps", value=True)
    st.header("🎯 Filters (optional)")
    company = st.selectbox("Company", ["Any"] + r.known["company"])
    year = st.selectbox("Year", ["Any"] + r.known["year"])
    topic = st.selectbox("Topic", ["Any"] + r.known["topic"])
    st.divider()
    st.caption(f"📚 **{len(r.chunks)}** topic chunks indexed")

question = st.text_input("💬 Ask a question from your interview notes", placeholder="e.g. Amazon graph questions from 2026 about islands")

if question:
    pipeline_box = st.empty()
    delay = 0.28 if animate else 0.0

    # Stage 1: Question Received
    stages = [
        {"icon": "📝", "title": "Your Question", "detail": f'"{question[:24]}..."' if len(question) > 24 else f'"{question}"', "state": "done"},
        {"icon": "🔍", "title": "Processing Query", "detail": "Rewriting & filtering...", "state": "active"},
        {"icon": "🗄️", "title": "Searching Docs", "detail": "Waiting...", "state": "idle"},
        {"icon": "🧠", "title": "LLM / Guardrail", "detail": "Waiting...", "state": "idle"},
        {"icon": "🏁", "title": "Final Response", "detail": "Waiting...", "state": "idle"},
    ]
    render_pipeline(pipeline_box, stages)
    time.sleep(delay)

    # Stage 2: Query Rewrite & Metadata Filter
    chosen = {k: v for k, v in {"company": company, "year": year, "topic": topic}.items() if v != "Any"}
    query, filters, hits = r.search(question, k=5, filters=chosen or None)
    active_filters = chosen or filters
    filter_txt = ", ".join(f"{k}={v}" for k, v in active_filters.items()) if active_filters else "no filters"
    stages[1]["state"] = "done"
    stages[1]["detail"] = f"`{query}` ({filter_txt})"
    stages[2]["state"] = "active"
    stages[2]["detail"] = f"Scanning {len(r.chunks)} chunks..."
    render_pipeline(pipeline_box, stages)
    time.sleep(delay)

    # Stage 3: Document Retrieval & Similarity Threshold
    refused = not hits or hits[0].score < r.min_score
    top_score = hits[0].score if hits else 0.0
    stages[2]["state"] = "done" if not refused else "refused"
    stages[2]["detail"] = f"Top score: {top_score:.2f} (min {r.min_score})"
    stages[3]["state"] = "active"
    stages[3]["detail"] = "Checking threshold..."
    render_pipeline(pipeline_box, stages)
    time.sleep(delay)

    # Stage 4 & 5: LLM / Guardrail & Response Generation
    if refused:
        stages[3]["state"] = "refused"
        stages[3]["detail"] = "Blocked (< threshold)"
        stages[4]["state"] = "refused"
        stages[4]["detail"] = "Safe Refusal"
        render_pipeline(pipeline_box, stages)

        st.markdown('<div class="answer-card"><strong>🛡️ Answer:</strong> Not in your notes.<br><span style="font-size:0.85rem;color:#94a3b8;">Guardrail triggered: No note chunk met the minimum similarity threshold, preventing hallucination.</span></div>', unsafe_allow_html=True)
    else:
        llm_status = "Direct Retrieval"
        if use_llm:
            stages[3]["detail"] = "Synthesizing with Ollama..."
            render_pipeline(pipeline_box, stages)
            try:
                text = generate_answer(query, hits[:3])
                llm_status = "Ollama Synthesized"
            except OllamaError:
                st.info("Local Ollama server not detected — using direct retrieval fallback.")
                text = hits[0].chunk.text.replace("\n", ": ", 1)
                llm_status = "Retrieval Fallback"
        else:
            text = hits[0].chunk.text.replace("\n", ": ", 1)

        stages[3]["state"] = "done"
        stages[3]["detail"] = llm_status
        stages[4]["state"] = "done"
        stages[4]["detail"] = f"{len(hits[:3])} citations ready"
        render_pipeline(pipeline_box, stages)

        st.markdown(f'<div class="answer-card"><strong>💡 Answer:</strong> {text}</div>', unsafe_allow_html=True)

        st.markdown("### 📌 Retrieved Source Evidence")
        cols = st.columns(min(3, len(hits)))
        for col, h in zip(cols, hits[:3]):
            with col:
                with st.container(border=True):
                    st.markdown(f"**{h.chunk.title}**")
                    st.caption(f"📄 `{h.chunk.meta['file']}` {('· ' + h.chunk.location) if h.chunk.location else ''}")
                    st.progress(min(1.0, max(0.0, h.score)), text=f"Similarity: {h.score:.2f}")
