from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from docjarvis.paths import DOCUMENTS_DIR


def save_document(file: UploadFile) -> tuple[str , Path]:
    document_id = str(uuid4())

    document_dir = DOCUMENTS_DIR / document_id
    document_dir.mkdir(parents=True, exist_ok=True)

    file_path = document_dir / file.filename

    with file_path.open("wb") as buffer:
        while chunk := file.file.read(1024 * 1024):
            buffer.write(chunk)

    return document_id , file_path