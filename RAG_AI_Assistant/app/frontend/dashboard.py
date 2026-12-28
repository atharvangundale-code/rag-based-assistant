import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from app.generation.rag_chain import rag_chain
from app.ingestion.ingestion_service import ingest_document

import streamlit as st
from pathlib import Path

from app.generation.rag_chain import rag_chain
from app.ingestion.ingestion_service import ingest_document

st.set_page_config(
    page_title="NEXUS AI",
    page_icon="🤖",
    layout="wide"
)

# ---------- FUTURISTIC GLASS UI ----------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 20% 10%, #202044, #080b18 70%);
    color: #ffffff;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.hero {
    padding: 40px;
    border-radius: 24px;
    background: linear-gradient(
        125deg,
        rgba(90, 70, 180, 0.25),
        rgba(0, 190, 255, 0.12)
    );
    border: 1px solid rgba(160, 180, 255, 0.25);
    box-shadow: 0 12px 50px rgba(0, 0, 0, 0.3);
    margin-bottom: 30px;
    backdrop-filter: blur(15px);
}

.hero h1 {
    font-size: 55px;
    font-weight: 800;
    color: #00d9ff;
    margin: 12px 0;
}

.hero p {
    color: #aebbd5;
    font-size: 18px;
}

.eyebrow {
    color: #00d9ff;
    letter-spacing: 4px;
    font-size: 12px;
}

.status {
    color: #63f5c0;
    margin-top: 18px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(160, 180, 255, 0.2);
    border-radius: 18px;
    padding: 18px;
    backdrop-filter: blur(15px);
}

div[data-testid="stChatMessage"] {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(160, 180, 255, 0.15);
    border-radius: 16px;
    padding: 15px;
}

[data-testid="stSidebar"] {
    background: rgba(15, 20, 40, 0.95);
}

.stButton button {
    background: linear-gradient(110deg, #654aff, #00cfff);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO HEADER ----------
st.markdown("""
<div class="hero">
    <div class="eyebrow">✦ NEXT GENERATION INTELLIGENCE</div>
    <h1>NEXUS AI</h1>
    <p>Your private intelligent document assistant</p>
    <div class="status">● SYSTEM ONLINE</div>
</div>
""", unsafe_allow_html=True)

# ---------- SYSTEM METRICS ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI ENGINE", "LLAMA 3.2", "LOCAL")

with col2:
    st.metric("VECTOR DATABASE", "CHROMA DB", "ACTIVE")

with col3:
    st.metric("EMBEDDINGS", "384 DIM", "READY")

# ---------- SESSION STATE ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- DOCUMENT MANAGEMENT ----------
st.sidebar.title("📁 Document Management")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF, DOCX or TXT",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if st.sidebar.button("Process Documents"):
    if not uploaded_files:
        st.sidebar.warning("Please upload documents first.")
    else:
        for uploaded_file in uploaded_files:
            try:
                save_path = Path("data/uploads") / uploaded_file.name
                save_path.parent.mkdir(parents=True, exist_ok=True)
                save_path.write_bytes(uploaded_file.getbuffer())

                result = ingest_document(str(save_path))

                st.sidebar.success(
                    f"{uploaded_file.name}: "
                    f"{result['chunks_stored']} chunks indexed"
                )

            except Exception as error:
                st.sidebar.error(f"Failed: {error}")

st.sidebar.divider()

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------- CHAT INTERFACE ----------
st.subheader("💬 Ask Questions")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
           st.caption("📚 Document Sources")

    for source in message["sources"]:
        source_name = source.get("source", "Unknown")
        page = source.get("page")

        if page is not None:
            st.caption(f"📄 {source_name} · Page {page}")
        else:
            st.caption(f"📄 {source_name}")

question = st.chat_input("Ask something about your documents...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            try:
                result = rag_chain.generate_answer(
                    question,
                    chat_history=st.session_state.messages[:-1]
                )

                answer = result.get("answer", "No answer generated.")
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    st.caption("📚 Document Sources")

                    for source in sources:
                        source_name = source.get("source", "Unknown")
                        page = source.get("page")

                        if page is not None:
                            st.caption(f"📄 {source_name} · Page {page}")
                        else:
                            st.caption(f"📄 {source_name}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:
                st.error(f"Error: {e}")

                st.markdown(result["answer"])

                if result["sources"]:
                    st.caption("📚 Document Sources")

                for source in message.get("sources", []):
                 source_name = source.get("source", "Unknown")
                 page = source.get("page")

                if page is not None:
                    st.caption(f"📄 {source_name} · Page {page}")
                else:
                    st.caption(f"📄 {source_name}")

            except Exception as error:
                st.error(f"Error: {error}")
