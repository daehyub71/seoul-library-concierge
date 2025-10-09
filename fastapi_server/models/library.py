"""
도서관 데이터 모델
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class LibraryType(str, Enum):
    """도서관 종류"""
    PUBLIC = "공공"
    SMALL = "작은"
    SCHOOL = "학교"
    DISABLED = "장애인"
    SMART = "스마트"
    TOY = "장난감"
    BOOK_STORE = "서점"


class Library(BaseModel):
    """도서관 모델"""
    id: str = Field(..., description="도서관 ID")
    name: str = Field(..., description="도서관명")
    type: LibraryType = Field(..., description="도서관 종류")

    # 위치 정보
    address: str = Field(..., description="주소")
    district: str = Field("", description="자치구")
    latitude: Optional[float] = Field(None, description="위도")
    longitude: Optional[float] = Field(None, description="경도")

    # 연락처
    phone: Optional[str] = Field(None, description="전화번호")
    website: Optional[str] = Field(None, description="웹사이트")

    # 운영 정보
    open_hours: Optional[Dict[str, str]] = Field(default_factory=dict, description="운영시간")
    closed_days: Optional[List[str]] = Field(default_factory=list, description="휴관일")

    # 시설 정보
    facilities: Optional[List[str]] = Field(default_factory=list, description="편의시설")
    has_parking: bool = Field(False, description="주차 가능 여부")
    has_children_section: bool = Field(False, description="어린이 시설 여부")

    # 소장 정보
    collections_count: Optional[int] = Field(None, description="소장 도서 수")

    # 메타데이터
    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict, description="원본 데이터")
    created_at: datetime = Field(default_factory=datetime.now)

    class Config:
        use_enum_values = True


class LibrarySearchRequest(BaseModel):
    """도서관 검색 요청"""
    query: Optional[str] = Field(None, description="검색어")
    district: Optional[str] = Field(None, description="자치구")
    library_type: Optional[LibraryType] = Field(None, description="도서관 종류")
    latitude: Optional[float] = Field(None, description="사용자 위도")
    longitude: Optional[float] = Field(None, description="사용자 경도")
    radius_km: Optional[float] = Field(5.0, description="검색 반경 (km)")
    has_parking: Optional[bool] = Field(None, description="주차장 필터")
    has_children_section: Optional[bool] = Field(None, description="어린이 시설 필터")


class LibrarySearchResponse(BaseModel):
    """도서관 검색 응답"""
    libraries: List[Library] = Field(default_factory=list)
    total: int = Field(0, description="총 결과 수")
    query: Optional[str] = Field(None, description="검색어")
