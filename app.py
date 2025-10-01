from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routes import chat, upload, resources, auth, admin
import os

app = FastAPI(title="Reusable Chatbot API")

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins during dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routes
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])
app.include_router(resources.router, prefix="/resources", tags=["resources"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])  # ✅ NEW

# Serve frontend (admin, mentor, customer)
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/app", StaticFiles(directory=frontend_path, html=True), name="frontend")

@app.get("/")
def root():
    return {"message": "Chatbot backend running"}
