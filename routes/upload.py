from fastapi import APIRouter, UploadFile, Form
import os, shutil

router = APIRouter()

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "resources")

@router.post("/file")
async def upload_file(file: UploadFile, role: str = Form(...)):
    role_path = os.path.join(UPLOAD_DIR, role)
    os.makedirs(role_path, exist_ok=True)
    filepath = os.path.join(role_path, file.filename)
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"name": file.filename, "role": role}

@router.get("/list")
async def list_files():
    files = []
    for role in ["customer", "mentor"]:
        role_path = os.path.join(UPLOAD_DIR, role)
        if os.path.exists(role_path):
            for f in os.listdir(role_path):
                files.append({"name": f, "role": role})
    return files
