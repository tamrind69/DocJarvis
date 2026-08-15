from fastapi import APIRouter, File , UploadFile

from docjarvis.schemas.document import DocumentUploadResponse

#services
from docjarvis.services.documents import save_document
from docjarvis.services.extraction import extract_text
from docjarvis.services.chunking import chunk_text
from docjarvis.services.embeddings import get_embeddings
from docjarvis.services.vector_store import store_chunks

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("", response_model=DocumentUploadResponse)
def upload_document(file : UploadFile = File(...)) -> DocumentUploadResponse:

    document_id , file_path = save_document(file)
    text = extract_text(file_path)
    chunks = chunk_text(text)

    embeddings = get_embeddings(chunks)

    store_chunks(
    chunks,
    embeddings,
    document_id,
    file.filename,
    )
    
    
    return DocumentUploadResponse(
        document_id= document_id,
        filename= file.filename,
        message="Document uploaded successfully."
    )