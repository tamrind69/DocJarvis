from fastapi import APIRouter, File , UploadFile

from docjarvis.schemas.document import DocumentUploadResponse

#services
from docjarvis.services.documents import save_document
from docjarvis.services.extraction import extract_text
from docjarvis.services.chunking import chunk_text

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("", response_model=DocumentUploadResponse)
def upload_document(file : UploadFile = File(...)) -> DocumentUploadResponse:

    document_id , file_path = save_document(file)
    text = extract_text(file_path)
    chunks = chunk_text(text)
    
    
    return DocumentUploadResponse(
        document_id= document_id,
        filename= file.filename,
        message="Document uploaded successfully."
    )