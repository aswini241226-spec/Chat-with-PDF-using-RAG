import os

def generate_with_gemini(prompt):
    key = os.getenv("GOOGLE_API_KEY")
    if not key: return None
    try:
        from google import genai
        client = genai.Client(api_key=key)
        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"), contents=prompt)
        return response.text
    except Exception as exc:
        raise RuntimeError(f"Gemini request failed: {exc}") from exc
