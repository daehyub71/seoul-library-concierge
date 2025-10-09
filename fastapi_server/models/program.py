"""
강좌/프로그램 데이터 모델
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class ProgramStatus(str):
    """프로그램 상태"""
    RECRUITING = "모집중"
    CLOSED = "마감"
    WAITING = "대기"
    COMPLETED = "완료"


class Program(BaseModel):
    """강좌/프로그램 모델"""
    id: str = Field(..., description="프로그램 ID")
    title: str = Field(..., description="프로그램명")
    library_id: Optional[str] = Field(None, description="도서관 ID")
    library_name: Optional[str] = Field(None, description="도서관명")

    # 프로그램 정보
    category: Optional[str] = Field(None, description="카테고리 (독서, 문화, IT 등)")
    target_audience: Optional[str] = Field(None, description="대상 (어린이, 청소년, 성인 등)")
    description: Optional[str] = Field(None, description="프로그램 설명")

    # 일정 정보
    start_date: Optional[str] = Field(None, description="시작일")
    end_date: Optional[str] = Field(None, description="종료일")
    schedule: Optional[str] = Field(None, description="일정 (예: 매주 수요일 19:00)")
    duration: Optional[str] = Field(None, description="기간")

    # 신청 정보
    capacity: Optional[int] = Field(None, description="정원")
    current_participants: Optional[int] = Field(None, description="현재 신청자 수")
    registration_status: Optional[str] = Field(None, description="신청 상태")
    registration_start: Optional[str] = Field(None, description="신청 시작일")
    registration_end: Optional[str] = Field(None, description="신청 마감일")
    registration_url: Optional[str] = Field(None, description="신청 URL")

    # 추가 정보
    instructor: Optional[str] = Field(None, description="강사명")
    fee: Optional[str] = Field(None, description="수강료")
    materials: Optional[str] = Field(None, description="준비물")

    # 메타데이터
    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict, description="원본 데이터")
    created_at: datetime = Field(default_factory=datetime.now)


class ProgramSearchRequest(BaseModel):
    """프로그램 검색 요청"""
    query: Optional[str] = Field(None, description="검색어")
    category: Optional[str] = Field(None, description="카테고리")
    target_audience: Optional[str] = Field(None, description="대상")
    library_id: Optional[str] = Field(None, description="도서관 ID")
    district: Optional[str] = Field(None, description="자치구")
    status: Optional[str] = Field(None, description="신청 상태")


class ProgramSearchResponse(BaseModel):
    """프로그램 검색 응답"""
    programs: List[Program] = Field(default_factory=list)
    total: int = Field(0, description="총 결과 수")
    query: Optional[str] = Field(None, description="검색어")
