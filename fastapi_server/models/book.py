"""
도서 데이터 모델
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class Book(BaseModel):
    """도서 모델"""
    id: str = Field(..., description="도서 ID")
    title: str = Field(..., description="도서명")
    author: Optional[str] = Field(None, description="저자")
    publisher: Optional[str] = Field(None, description="출판사")
    published_date: Optional[str] = Field(None, description="출판일")
    isbn: Optional[str] = Field(None, description="ISBN")
    category: Optional[str] = Field(None, description="카테고리")
    description: Optional[str] = Field(None, description="설명")
    cover_image: Optional[str] = Field(None, description="표지 이미지 URL")

    # 대출 정보
    is_popular: bool = Field(False, description="인기 도서 여부")
    is_new: bool = Field(False, description="신간 여부")
    is_recommended: bool = Field(False, description="추천 도서 여부")

    # 소장 도서관
    libraries: List[str] = Field(default_factory=list, description="소장 도서관 ID 목록")
    library_names: List[str] = Field(default_factory=list, description="소장 도서관명 목록")

    # 메타데이터
    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict, description="원본 데이터")
    created_at: datetime = Field(default_factory=datetime.now)


class BookSearchRequest(BaseModel):
    """도서 검색 요청"""
    query: Optional[str] = Field(None, description="검색어 (제목/저자)")
    category: Optional[str] = Field(None, description="카테고리")
    is_popular: Optional[bool] = Field(None, description="인기 도서 필터")
    is_new: Optional[bool] = Field(None, description="신간 필터")
    library_id: Optional[str] = Field(None, description="도서관 ID")


class BookSearchResponse(BaseModel):
    """도서 검색 응답"""
    books: List[Book] = Field(default_factory=list)
    total: int = Field(0, description="총 결과 수")
    query: Optional[str] = Field(None, description="검색어")
