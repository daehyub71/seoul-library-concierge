"""
LangGraph Agent State 정의

Multi-Agent 시스템의 상태를 관리하는 TypedDict 클래스들
"""

from typing import TypedDict, List, Dict, Any, Optional
from langchain.schema import Document


class AgentStateDict(TypedDict, total=False):
    """LangGraph Agent의 공유 상태"""

    # 입력
    user_query: str
    user_location: Optional[tuple]  # (위도, 경도)
    max_distance_km: Optional[float]
    chat_history: List[Dict[str, str]]

    # 질의 분석 결과
    intent: str  # library_search, book_search, program_search, general_question
    keywords: List[str]
    entities: Dict[str, Any]
    filters: Dict[str, Any]
    confidence: float

    # 검색 결과
    retrieved_documents: List[Document]
    document_count: int
    search_strategy: str

    # 처리된 컨텐츠
    simplified_content: str
    key_points: List[str]

    # 최종 응답
    final_response: str
    suggested_followups: List[str]
    related_info: List[Dict[str, str]]
    response_confidence: float

    # 메타정보
    current_step: str
    error: Optional[str]
    execution_time: float

    # LangGraph 시각화용
    graph_state: str  # 현재 노드 상태
    visited_nodes: List[str]  # 방문한 노드 목록
