from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from ..services.rag_chatbot_service import RAGChatbotService
from ..models.rag_chatbot import ChatRequest, ChatResponse, ChatHistoryResponse, FeedbackRequest, FeedbackResponse

router = APIRouter()

# Initialize the RAG chatbot service
rag_service = RAGChatbotService()

class QueryRequest(BaseModel):
    query: str
    context: Optional[Dict[str, Any]] = None

@router.post("/chat/query", response_model=ChatResponse)
async def query_textbook(request: QueryRequest):
    """
    Submit a question about the textbook content and receive an AI-generated response
    based on the textbook knowledge.
    """
    try:
        # Process the query using the RAG service
        response = await rag_service.process_query(request.query, request.context)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/chat/history/{user_id}", response_model=ChatHistoryResponse)
async def get_chat_history(user_id: str, limit: int = 20, offset: int = 0):
    """
    Retrieve the chat history for a specific user.
    """
    try:
        history = await rag_service.get_chat_history(user_id, limit, offset)
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat/feedback", response_model=FeedbackResponse)
async def submit_feedback(request: FeedbackRequest):
    """
    Submit feedback on the quality of a response.
    """
    try:
        response = await rag_service.submit_feedback(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))