import os
from pypdf import PdfReader

def load_text_from_file(filepath: str) -> str:
    try:
        if filepath.endswith(".txt"):
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()

        elif filepath.endswith(".pdf"):
            text = ""
            try:
                reader = PdfReader(filepath)
                for page in reader.pages:
                    text += page.extract_text() or ""
                return text
            except Exception as e:
                print(f"[WARN] Skipping invalid PDF {filepath}: {e}")
                return ""

        else:
            return ""

    except Exception as e:
        print(f"[ERROR] Could not read {filepath}: {e}")
        return ""
