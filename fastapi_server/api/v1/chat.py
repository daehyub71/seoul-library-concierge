from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid

router = APIRouter()

# Request/Response 모델
class ChatMessageRequest(BaseModel):
    session_id: Optional[str] = None
    message: str = Field(..., min_length=1)
    location: Optional[List[float]] = None  # [lat, lon]
    chat_history: Optional[List[Dict[str, str]]] = Field(default_factory=list)

class ChatMessageResponse(BaseModel):
    success: bool
    session_id: str
    response: str
    follow_up_questions: List[str] = Field(default_factory=list)
    action_buttons: List[Dict[str, str]] = Field(default_factory=list)
    related_libraries: List[Dict[str, Any]] = Field(default_factory=list)
    metadata: Optional[Dict[str, Any]] = None

class SessionCreateRequest(BaseModel):
    user_id: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class SessionCreateResponse(BaseModel):
    success: bool
    session_id: str


# Dependency: Workflow
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.workflow.library_workflow import LibraryWorkflow

_workflow = None

async def get_workflow():
    """Workflow 의존성"""
    global _workflow

    if _workflow is None:
        # Vector Store 로드
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")

        # RAG Service
        rag_service = LibraryRAGService(vector_store)

        # Workflow 생성
        _workflow = LibraryWorkflow(rag_service)

    return _workflow


# API 엔드포인트
@router.post("/session", response_model=SessionCreateResponse)
async def create_session(request: SessionCreateRequest):
    """새 채팅 세션 생성"""
    session_id = str(uuid.uuid4())

    # TODO: 세션 DB에 저장

    return SessionCreateResponse(
        success=True,
        session_id=session_id
    )


@router.post("/message", response_model=ChatMessageResponse)
async def send_message(
    request: ChatMessageRequest,
    workflow = Depends(get_workflow)
):
    """챗봇 메시지 전송"""
    try:
        # 세션 ID 생성 (없으면)
        session_id = request.session_id or str(uuid.uuid4())

        # 초기 상태 구성
        initial_state = {
            "user_query": request.message,
            "user_location": tuple(request.location) if request.location else None,
            "visited_nodes": []
        }

        # Workflow 실행
        final_state = await workflow.run(initial_state)

        # 관련 도서관 정보 추출
        related_libraries = []
        for doc in final_state.get("retrieved_documents", [])[:3]:
            related_libraries.append({
                "id": doc.metadata.get("library_id"),
                "name": doc.metadata.get("library_name"),
                "snippet": doc.page_content[:100]
            })

        return ChatMessageResponse(
            success=True,
            session_id=session_id,
            response=final_state.get("final_response", "응답을 생성하지 못했습니다."),
            follow_up_questions=final_state.get("suggested_followups", []),
            action_buttons=[
                {"label": "도서관 찾기", "action": "search_libraries"},
                {"label": "프로그램 보기", "action": "view_programs"}
            ],
            related_libraries=related_libraries,
            metadata={
                "visited_nodes": final_state.get("visited_nodes", []),
                "documents_count": len(final_state.get("retrieved_documents", []))
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )


@router.get("/history/{session_id}")
async def get_chat_history(session_id: str):
    """채팅 기록 조회"""
    # TODO: 세션 DB에서 조회

    return {
        "success": True,
        "session_id": session_id,
        "messages": []
    }


@router.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """세션 삭제"""
    # TODO: 세션 DB에서 삭제

    return {
        "success": True,
        "message": "Session deleted"
    }
