from backend.llm_handler import generate_with_gemini

def answer_question(question, retrieved):
    if not retrieved:
        return {"answer": "I could not find relevant information in the uploaded PDF(s).", "sources": []}
    context = "\n\n".join(
        f"[Source: {x['file']}, page {x['page']}]\n{x['text']}" for x in retrieved)
    prompt = f"""Answer using ONLY the context below. If the answer is not supported, say the uploaded documents do not provide it. Do not invent facts. Include page references where useful.

CONTEXT:
{context}

QUESTION:
{question}"""
    answer = generate_with_gemini(prompt)
    if not answer:
        excerpts = "\n\n".join(
            f"**{x['file']} — page {x['page']}**\n> {x['text']}" for x in retrieved[:3])
        answer = ("Gemini is not configured. These are the most relevant retrieved passages. "
                  "Add GOOGLE_API_KEY to your .env file to enable generated answers.\n\n" + excerpts)
    sources = [{"file": x["file"], "page": x["page"], "text": x["text"]} for x in retrieved]
    return {"answer": answer, "sources": sources}
