from fastapi import APIRouter
from pydantic import BaseModel
from services import resources_db, doc_loader, vector_store
import os

router = APIRouter()

# Path to your external resource folder
DB_PATH = "D:/Fivver/chatbot_test_pull"

class ResourceRequest(BaseModel):
    keyword: str
    answer: str
    url: str
    source: str


@router.on_event("startup")
def startup():
    # Init SQLite DB
    resources_db.init_db()

    # Init FAISS with docs in folder
    texts = []
    if os.path.exists(DB_PATH):
        for fname in os.listdir(DB_PATH):
            if fname.lower().endswith((".txt", ".pdf")):
                full_path = os.path.join(DB_PATH, fname)
                try:
                    text = doc_loader.load_text_from_file(full_path)
                    if text:
                        texts.append(text)
                        print(f"[LOADED] {fname} ({len(text)} chars)")
                    else:
                        print(f"[WARN] No text extracted from {fname}")
                except Exception as e:
                    print(f"[ERROR] Failed to load {fname}: {e}")

    if texts:
        vector_store.build_index(texts)
        print(f"[INDEX] Built on {len(texts)} documents")
    else:
        print("[INDEX] No documents loaded from folder")


# --- Database resources ---
@router.get("/")
def list_resources():
    return resources_db.get_resources()


@router.post("/")
def add_resource(req: ResourceRequest):
    resources_db.add_resource(req.keyword, req.answer, req.url, req.source)
    return {"message": "Resource added"}


# --- File resources ---
@router.get("/search")
def search_resources(query: str):
    results = vector_store.search(query)
    return {"query": query, "results": results}
