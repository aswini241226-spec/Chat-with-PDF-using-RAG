def split_pages(pages: list[dict], chunk_size: int = 900, overlap: int = 150) -> list[dict]:
    if chunk_size <= overlap: raise ValueError("chunk_size must be greater than overlap")
    chunks, step = [], chunk_size - overlap
    for page in pages:
        text = " ".join(page["text"].split())
        for start in range(0, len(text), step):
            part = text[start:start + chunk_size].strip()
            if part: chunks.append({"file": page["file"], "page": page["page"], "text": part})
    return chunks
