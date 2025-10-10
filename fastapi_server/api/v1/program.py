from fastapi import APIRouter, Query
from typing import List, Optional, Dict, Any

router = APIRouter()

@router.get("/programs")
async def search_programs(
    query: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    age_group: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=100)
):
    """강좌/프로그램 검색"""

    # TODO: 실제 구현 (Vector DB 또는 직접 검색)

    programs = [
        {
            "id": "PROG_001",
            "title": "어린이 코딩 교실",
            "library_name": "강남도서관",
            "category": "IT",
            "target_audience": "어린이",
            "schedule": "매주 토요일 14:00",
            "registration_status": "모집중"
        }
    ]

    return {
        "success": True,
        "programs": programs,
        "total": len(programs)
    }


@router.get("/programs/{program_id}")
async def get_program_detail(program_id: str):
    """프로그램 상세 정보"""

    program = {
        "id": program_id,
        "title": "어린이 코딩 교실",
        "description": "스크래치를 활용한 코딩 입문",
        "library_name": "강남도서관",
        "instructor": "김코딩",
        "schedule": "매주 토요일 14:00-16:00",
        "duration": "8주",
        "capacity": 20,
        "current_enrollment": 15,
        "registration_deadline": "2025-10-20",
        "fee": "무료"
    }

    return {
        "success": True,
        "program": program
    }
