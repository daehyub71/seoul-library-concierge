from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

router = APIRouter()

# Request/Response 모델
class LibrarySearchRequest(BaseModel):
    query: str = Field(..., description="검색어")
    latitude: Optional[float] = Field(None, description="사용자 위도")
    longitude: Optional[float] = Field(None, description="사용자 경도")
    max_distance_km: float = Field(5.0, description="최대 거리 (km)")
    limit: int = Field(10, ge=1, le=50, description="결과 수")
    filters: Optional[Dict[str, Any]] = Field(default_factory=dict)

class LibrarySearchResponse(BaseModel):
    success: bool
    libraries: List[Dict[str, Any]]
    total: int
    message: Optional[str] = None

class LibraryDetailResponse(BaseModel):
    success: bool
    library: Dict[str, Any]
    related_programs: Optional[List[Dict[str, Any]]] = None
    nearby_libraries: Optional[List[Dict[str, Any]]] = None


# Dependency: RAG Service
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

# 전역 인스턴스 (실제로는 Dependency Injection 사용)
_rag_service = None

def get_rag_service() -> LibraryRAGService:
    """RAG Service 의존성"""
    global _rag_service
    if _rag_service is None:
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")
        _rag_service = LibraryRAGService(vector_store)
    return _rag_service


# API 엔드포인트
@router.post("/search", response_model=LibrarySearchResponse)
async def search_libraries(
    request: LibrarySearchRequest,
    rag_service: LibraryRAGService = Depends(get_rag_service)
):
    """도서관 검색"""
    try:
        # 위치 기반 검색
        if request.latitude and request.longitude:
            results = await rag_service.search_with_location(
                query=request.query,
                user_location=(request.latitude, request.longitude),
                max_distance_km=request.max_distance_km,
                k=request.limit
            )

            libraries = [
                {
                    "id": r["library_id"],
                    "name": r["library_name"],
                    "distance_km": r["distance_km"],
                    "score": r["final_score"],
                    "metadata": r["document"].metadata
                }
                for r in results
            ]

        # 일반 검색
        else:
            docs = await rag_service.hybrid_search(
                query=request.query,
                k=request.limit
            )

            libraries = [
                {
                    "id": doc.metadata.get("library_id"),
                    "name": doc.metadata.get("library_name"),
                    "type": doc.metadata.get("library_type"),
                    "district": doc.metadata.get("district"),
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in docs
            ]

        return LibrarySearchResponse(
            success=True,
            libraries=libraries,
            total=len(libraries)
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/libraries/{library_id}", response_model=LibraryDetailResponse)
async def get_library_detail(
    library_id: str,
    include_programs: bool = Query(False),
    include_nearby: bool = Query(False)
):
    """도서관 상세 정보"""
    try:
        # TODO: 실제 구현 (JSON 파일 또는 DB에서 조회)
        library = {
            "id": library_id,
            "name": "샘플 도서관",
            "address": "서울시 강남구",
            "phone": "02-1234-5678"
        }

        response_data = {
            "success": True,
            "library": library
        }

        # 선택적 정보 추가
        if include_programs:
            response_data["related_programs"] = []

        if include_nearby:
            response_data["nearby_libraries"] = []

        return LibraryDetailResponse(**response_data)

    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Library not found: {library_id}")


@router.get("/districts")
async def get_districts():
    """서울시 자치구 목록"""
    districts = [
        "강남구", "강동구", "강북구", "강서구", "관악구",
        "광진구", "구로구", "금천구", "노원구", "도봉구",
        "동대문구", "동작구", "마포구", "서대문구", "서초구",
        "성동구", "성북구", "송파구", "양천구", "영등포구",
        "용산구", "은평구", "종로구", "중구", "중랑구"
    ]

    return {
        "success": True,
        "districts": districts
    }


@router.get("/stats")
async def get_library_stats():
    """도서관 통계"""
    # TODO: 실제 통계 계산
    return {
        "success": True,
        "stats": {
            "total_libraries": 150,
            "by_type": {
                "공공": 50,
                "작은": 80,
                "학교": 15,
                "장애인": 5
            },
            "by_district": {
                "강남구": 10,
                "서초구": 8,
            }
        }
    }
