from io import BytesIO
from pypdf import PdfReader

def extract_pages(pdf_bytes: bytes, filename: str) -> list[dict]:
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        if reader.is_encrypted:
            try: reader.decrypt("")
            except Exception as exc: raise ValueError(f"{filename} is password-protected.") from exc
        result = []
        for number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text: result.append({"file": filename, "page": number, "text": text})
        return result
    except Exception as exc:
        if isinstance(exc, ValueError): raise
        raise ValueError(f"Unable to read {filename}: {exc}") from exc
