from fastapi import FastAPI, UploadFile, File
from typing import List
import os, shutil
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware

# 1️⃣ Create the FastAPI app instance first
app = FastAPI()

# 2️⃣ Add middleware after creating the app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3️⃣ Setup upload directory
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 4️⃣ File upload endpoint
@app.post("/upload")
async def upload(files: List[UploadFile] = File(...)):
    job_id = str(uuid4())
    folder = os.path.join(UPLOAD_DIR, job_id)
    os.makedirs(folder, exist_ok=True)

    for f in files:
        file_path = os.path.join(folder, f.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(f.file, buffer)

    return {"job_id": job_id, "files": [f.filename for f in files]}
from fastapi.responses import FileResponse

@app.get("/reconstruct/{job_id}")
def get_reconstructed(job_id: str):
    file_path = os.path.join("uploads", job_id, "reconstructed.png")
    if os.path.exists(file_path):
        return FileResponse(file_path)
    return {"error": "Reconstructed file not found"}
