from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class ChatRequest(BaseModel):
    query: str
    context: Optional[Dict[str, Any]] = None

class SourceReference(BaseModel):
    chapter_id: str
    chapter_title: str
    section: str
    relevance_score: float

class ChatResponse(BaseModel):
    id: str
    query: str
    response: str
    sources: List[SourceReference]
    timestamp: str
    model_used: str

class ChatHistoryResponse(BaseModel):
    user_id: str
    history: List[Dict[str, Any]]
    total_count: int

class FeedbackRequest(BaseModel):
    query_id: str
    rating: int
    feedback_text: Optional[str] = None
    is_accurate: Optional[bool] = None
    is_helpful: Optional[bool] = None

class FeedbackResponse(BaseModel):
    status: str
    message: str