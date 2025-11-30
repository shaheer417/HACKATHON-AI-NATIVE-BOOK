from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
import uuid

from app.core.db import get_db
from app.services.indexing import indexing_service
from app.models.chat_history import ChatHistory
from app.services.rag_pipeline import rag_pipeline

router = APIRouter()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    chat_history: Optional[List[ChatMessage]] = None
    context_text: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: List[dict]

@router.post("/index")
async def index_content():
    try:
        files_indexed, vectors_added = await indexing_service.index_markdown_docs()
        return {"status": "Indexing complete", "files_indexed": files_indexed, "vectors_added": vectors_added}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Indexing failed: {e}")

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        # Generate or use existing session ID
        session_id = request.session_id or str(uuid.uuid4())

        # Retrieve chat history from DB if not provided in request, or use request history
        # For now, let's trust the request history for the RAG context, but we could also fetch from DB
        
        # Convert chat history to format for RAG pipeline
        history = []
        if request.chat_history:
            history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.chat_history
            ]

        # If context_text is provided, prepend it to the query
        full_query = request.message
        if request.context_text:
            full_query = f"Context: {request.context_text}\n\nQuery: {request.message}"

        # Get answer from RAG pipeline
        result = rag_pipeline.answer_question(
            query=full_query,
            chat_history=history
        )
        
        answer = result['response']
        sources = result['sources']

        # Save to DB
        try:
            # Store interaction
            chat_entry = ChatHistory(
                session_id=session_id, 
                user_query=request.message, 
                bot_response=answer
            )
            db.add(chat_entry)
            db.commit()
        except Exception as e:
            print(f"Error saving chat history: {e}")
            # Don't fail the request if saving history fails

        return ChatResponse(
            response=answer,
            session_id=session_id,
            sources=sources
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/example-questions")
async def get_example_questions():
    examples = [
        {
            "category": "Basics",
            "questions": [
                "What is Physical AI?",
                "How do humanoid robots work?",
                "What's the difference between Physical AI and traditional AI?"
            ]
        },
        {
            "category": "Robots",
            "questions": [
                "Tell me about Tesla Optimus",
                "How does Boston Dynamics Atlas maintain balance?",
                "What are the key features of Figure 01?"
            ]
        },
        {
            "category": "Technical",
            "questions": [
                "What sensors do humanoid robots use?",
                "How do robots control their movements?",
                "What is Model Predictive Control?"
            ]
        },
        {
            "category": "Applications",
            "questions": [
                "What are the applications of humanoid robots?",
                "How can robots help in healthcare?",
                "What's the future of Physical AI?"
            ]
        }
    ]
    return {"examples": examples}
