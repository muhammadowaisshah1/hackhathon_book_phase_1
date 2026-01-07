from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict
import time

router = APIRouter()

class HealthResponse(BaseModel):
    status: str
    timestamp: float
    version: str
    dependencies: Dict[str, str]

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Check the health status of the API.
    """
    return HealthResponse(
        status="healthy",
        timestamp=time.time(),
        version="1.0.0",
        dependencies={
            "vector_db": "not implemented yet",
            "llm": "not implemented yet"
        }
    )