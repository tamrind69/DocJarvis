from fastapi import APIRouter, File , UploadFile

from docjarvis.schemas.document import DocumentUploadResponse

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("", response_model=DocumentUploadResponse)
def upload_document(file : UploadFile = File(...)) -> DocumentUploadResponse:
    # Placeholder implementation for document upload
    return DocumentUploadResponse(
        document_id= "temp-id",
        filename= file.filename,
        message="Document uploaded successfully."
    )