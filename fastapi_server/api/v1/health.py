from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check():
    """헬스체크"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Seoul Library Concierge",
        "version": "0.1.0"
    }

@router.get("/readiness")
async def readiness_check():
    """준비 상태 확인"""

    # Vector DB 로드 확인
    vector_db_ready = True  # TODO: 실제 확인

    # Agent 초기화 확인
    agents_ready = True  # TODO: 실제 확인

    ready = vector_db_ready and agents_ready

    return {
        "ready": ready,
        "checks": {
            "vector_db": vector_db_ready,
            "agents": agents_ready
        }
    }
