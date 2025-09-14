from fastapi import FastAPI, UploadFile, File
from .services import segmentation, assembly, inpainting, ocr_nlp
import shutil
import uuid
import os

app = FastAPI(title="Forensic Document Reconstructor")

STORAGE = "storage/raw"

@app.get("/")
def root():
    return {"message": "Forensic Doc Reconstructor API is running"}

@app.post("/upload/")
async def upload_document(file: UploadFile = File(...)):
    doc_id = str(uuid.uuid4())
    doc_path = os.path.join(STORAGE, doc_id)
    os.makedirs(doc_path, exist_ok=True)

    file_path = os.path.join(doc_path, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Pipeline (simplified: just segmentation → assembly → OCR)
    pieces = segmentation.segment(file_path, doc_id)
    assembled = assembly.assemble(pieces, doc_id)
    final_img = inpainting.restore(assembled, doc_id)
    text = ocr_nlp.extract_text(final_img)

    return {"doc_id": doc_id, "text": text}
