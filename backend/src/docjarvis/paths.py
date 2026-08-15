from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]

STORAGE_DIR = PROJECT_ROOT / "storage"
DOCUMENTS_DIR = STORAGE_DIR / "documents"
QDRANT_DIR = STORAGE_DIR / "qdrant"