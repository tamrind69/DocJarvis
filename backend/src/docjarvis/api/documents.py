from fastapi import APIRouter, File , UploadFile

from docjarvis.schemas.document import DocumentUploadResponse

from docjarvis.services.documents import save_document

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("", response_model=DocumentUploadResponse)
def upload_document(file : UploadFile = File(...)) -> DocumentUploadResponse:

    document_id = save_document(file)
    
    return DocumentUploadResponse(
        document_id= document_id,
        filename= file.filename,
        message="Document uploaded successfully."
    )