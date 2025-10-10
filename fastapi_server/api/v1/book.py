from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter()

@router.get("/popular")
async def get_popular_books(limit: int = Query(100, ge=1, le=100)):
    """인기 대출 도서 100선"""

    # TODO: 실제 데이터 로드

    books = [
        {
            "rank": 1,
            "title": "트렌드 코리아 2025",
            "author": "김난도 외",
            "publisher": "미래의창",
            "category": "경제경영"
        }
    ]

    return {
        "success": True,
        "books": books,
        "total": len(books)
    }


@router.get("/new")
async def get_new_books(
    library_id: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=100)
):
    """신간 도서"""

    books = []

    return {
        "success": True,
        "books": books,
        "total": len(books)
    }
