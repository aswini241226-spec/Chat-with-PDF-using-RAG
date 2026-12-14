# Chat with PDF Using RAG

An AI-powered PDF question-answering starter app using Streamlit, pypdf, sentence-transformers, FAISS, and optional Google Gemini.

## Features
- Upload one or multiple text-based PDFs.
- Extract text page by page and retain page references.
- Split text into overlapping chunks.
- Create local semantic embeddings with `all-MiniLM-L6-v2`.
- Retrieve relevant chunks using FAISS similarity search.
- Chat with documents and inspect the retrieved source passages.
- Gemini-generated answers when an API key is configured; otherwise the app displays retrieved excerpts rather than inventing an answer.

## Structure
```text
chat-with-pdf-rag/
├── app.py
├── backend/
│   ├── pdf_processor.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── rag_pipeline.py
│   └── llm_handler.py
├── data/sample_questions.md
├── tests/test_questions.md
├── .env.example
├── .gitignore
└── requirements.txt
```

## Setup (Windows / VS Code)
Use Python 3.10 or newer, preferably 64-bit. Open this folder in VS Code and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Optional Gemini setup
1. Copy `.env.example` and rename the copy to `.env`.
2. Add your Google AI Studio key to `GOOGLE_API_KEY`.
3. Keep `.env` private; `.gitignore` excludes it.

Without a key, document retrieval works and the app shows source excerpts. With a key, Gemini generates a response from retrieved context.

## Run
```powershell
streamlit run app.py
```
Upload PDFs in the sidebar, click **Process PDFs**, then ask a question in the chat box.

## RAG workflow
1. Extract PDF text page by page.
2. Split text into overlapping chunks with filename/page metadata.
3. Embed chunks and questions using the same sentence-transformer.
4. Index document vectors in FAISS.
5. Retrieve the most similar chunks for each question.
6. Send only retrieved context plus the question to Gemini (if configured).

## Limitations
- Scanned image PDFs need OCR; this starter handles text-based PDFs.
- The FAISS index is in memory and must be rebuilt after restarting the app.
- The embedding model downloads on first use and may take a while.
- Verify important answers against the original document.
- Do not send confidential PDFs to external AI services without permission.

## Testing
Use `tests/test_questions.md` and record actual outcomes. Tests are marked Not run until verified.

## GitHub checklist
Upload source code, README, `.env.example`, and `.gitignore`. Do not upload `.env`, API keys, virtual environments, or private PDFs.
