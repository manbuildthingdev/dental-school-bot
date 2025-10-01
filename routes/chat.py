print("[CHAT] >>> Loaded backend/routes/chat.py")
from fastapi import APIRouter
from pydantic import BaseModel
from services import resources_db, vector_store

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/")
def chat_endpoint(req: ChatRequest):
    query = req.query.strip().lower()
    print(f"[CHAT] Incoming query: {query}")

    # --- 1. Check DB resources ---
    db_resources = resources_db.get_resources()
    print(f"[CHAT] DB resources loaded: {len(db_resources)}")

    for res in db_resources:
        keyword = res[0].lower()  # adjust indices if schema differs
        answer = res[1]
        url = res[2]
        source = res[3]

        if keyword in query:
            print(f"[CHAT] Matched DB keyword: {keyword}")
            return {
                "answer": f"{answer} <a href='{url}' target='_blank'>{url}</a>",
                "source": source
            }

    # --- 2. Search FAISS ---
    print("[CHAT] No DB match, searching FAISS...")
    results = vector_store.search(query, k=2)
    print(f"[CHAT] FAISS results: {results}")

    if results and "Index not built yet." not in results:
        return {
            "answer": results[0],   # best chunk
            "matches": results,     # optional: top chunks
            "source": "file-search"
        }

    # --- 3. Fallback ---
    print("[CHAT] Nothing found, returning fallback")
    return {
        "answer": f"I couldn't find anything for: {req.query}",
        "source": "general"
    }
