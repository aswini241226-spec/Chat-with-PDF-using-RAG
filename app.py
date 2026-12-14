import streamlit as st
from dotenv import load_dotenv
from backend.pdf_processor import extract_pages
from backend.text_splitter import split_pages
from backend.embeddings import EmbeddingModel
from backend.vector_store import VectorStore
from backend.rag_pipeline import answer_question

load_dotenv()
st.set_page_config(page_title="Chat with PDF • RAG", page_icon="📚", layout="wide")
st.title("📚 Chat with your PDF")
st.caption("Ask questions and get answers grounded in your uploaded documents, with page references.")

with st.sidebar:
    st.header("Documents")
    uploads = st.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)
    process = st.button("Process PDFs", type="primary", disabled=not uploads)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state: st.session_state.messages = []
if "store" not in st.session_state: st.session_state.store = None
if "files" not in st.session_state: st.session_state.files = []

if process:
    try:
        with st.spinner("Extracting, chunking and indexing your PDFs..."):
            pages = []
            for file in uploads:
                pages.extend(extract_pages(file.getvalue(), file.name))
            chunks = split_pages(pages)
            if not chunks:
                st.error("No readable text found. Scanned PDFs need OCR.")
            else:
                embedder = EmbeddingModel()
                vectors = embedder.encode([c["text"] for c in chunks])
                store = VectorStore()
                store.build(chunks, vectors)
                st.session_state.store = store
                st.session_state.embedder = embedder
                st.session_state.files = [f.name for f in uploads]
                st.session_state.messages = []
                st.success(f"Indexed {len(chunks)} chunks from {len(uploads)} PDF(s).")
    except Exception as exc:
        st.error(f"PDF processing failed: {exc}")

if st.session_state.files:
    st.info("Indexed files: " + ", ".join(st.session_state.files))

if st.session_state.store is None:
    st.markdown("### Getting started")
    st.write("Upload PDF files in the sidebar, click **Process PDFs**, then ask a question.")
    st.write("The app uses local embeddings and FAISS retrieval. Configure Gemini in `.env` for generated answers; without a key, it displays relevant passages.")
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander("Sources used"):
                    for src in msg["sources"]:
                        st.markdown(f"**{src['file']} — page {src['page']}**")
                        st.write(src["text"])
    question = st.chat_input("Ask something about your PDF...")
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"): st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Searching documents..."):
                hits = st.session_state.store.search(st.session_state.embedder.encode([question]), top_k=4)
                result = answer_question(question, hits)
            st.markdown(result["answer"])
            if result["sources"]:
                with st.expander("Sources used"):
                    for src in result["sources"]:
                        st.markdown(f"**{src['file']} — page {src['page']}**")
                        st.write(src["text"])
        st.session_state.messages.append({"role": "assistant", **result})
