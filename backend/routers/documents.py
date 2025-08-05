from fastapi import APIRouter, UploadFile, File
from services.document_processor import process_document

router = APIRouter()

@router.post("/upload/")
async def upload_document(file: UploadFile = File(...)):
    content = await file.read()
    return process_document(content)
