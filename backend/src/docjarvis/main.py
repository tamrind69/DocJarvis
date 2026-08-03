from fastapi import FastAPI

from docjarvis.api.health import router as health_router
from docjarvis.api.documents import router as documents_router

app = FastAPI(
    title="DocJarvis API",
    description="Enterprise Document Intelligence Platform",
    version="0.1.0",
)

app.include_router(health_router)
app.include_router(documents_router)