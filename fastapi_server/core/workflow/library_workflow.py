"""
LangGraph 기반 Multi-Agent Workflow

도서관 검색을 위한 4단계 Agent 파이프라인:
QueryAnalyzer → LibraryRetriever → ContentProcessor → ResponseGenerator
"""

from typing import Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
import time

from fastapi_server.core.workflow.state import AgentStateDict
from fastapi_server.core.agents.library_agents import (
    QueryAnalyzerAgent,
    LibraryRetrieverAgent,
    ContentProcessorAgent,
    ResponseGeneratorAgent
)
from fastapi_server.core.services.rag_service import LibraryRAGService


class LibraryWorkflow:
    """도서관 검색 Multi-Agent Workflow"""

    def __init__(self, rag_service: LibraryRAGService):
        self.rag_service = rag_service

        # Agent 초기화
        self.query_analyzer = QueryAnalyzerAgent()
        self.library_retriever = LibraryRetrieverAgent(rag_service)
        self.content_processor = ContentProcessorAgent()
        self.response_generator = ResponseGeneratorAgent()

        # Workflow 구성
        self.graph = self._build_graph()
        self.compiled_graph = None

    def _build_graph(self) -> StateGraph:
        """LangGraph 구성"""

        # StateGraph 생성
        workflow = StateGraph(AgentStateDict)

        # 노드 추가
        workflow.add_node("analyze_query", self._analyze_query_node)
        workflow.add_node("retrieve_libraries", self._retrieve_libraries_node)
        workflow.add_node("process_content", self._process_content_node)
        workflow.add_node("generate_response", self._generate_response_node)

        # 엣지 연결 (순차적 실행)
        workflow.set_entry_point("analyze_query")
        workflow.add_edge("analyze_query", "retrieve_libraries")
        workflow.add_edge("retrieve_libraries", "process_content")
        workflow.add_edge("process_content", "generate_response")
        workflow.add_edge("generate_response", END)

        return workflow

    async def _analyze_query_node(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """질의 분석 노드"""
        state['graph_state'] = 'analyzing_query'
        return await self.query_analyzer.analyze(state)

    async def _retrieve_libraries_node(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """도서관 검색 노드"""
        state['graph_state'] = 'retrieving_libraries'
        return await self.library_retriever.retrieve(state)

    async def _process_content_node(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """컨텐츠 가공 노드"""
        state['graph_state'] = 'processing_content'
        return await self.content_processor.process(state)

    async def _generate_response_node(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """응답 생성 노드"""
        state['graph_state'] = 'generating_response'
        return await self.response_generator.generate(state)

    def compile(self):
        """Workflow 컴파일"""
        if self.compiled_graph is None:
            # MemorySaver로 대화 히스토리 관리
            memory = MemorySaver()
            self.compiled_graph = self.graph.compile(checkpointer=memory)

        return self.compiled_graph

    async def run(
        self,
        user_query: str,
        user_location: tuple = None,
        max_distance_km: float = 5.0,
        chat_history: list = None
    ) -> Dict[str, Any]:
        """
        Workflow 실행

        Args:
            user_query: 사용자 질문
            user_location: 사용자 위치 (위도, 경도)
            max_distance_km: 최대 검색 반경 (km)
            chat_history: 대화 히스토리

        Returns:
            최종 상태 딕셔너리
        """

        start_time = time.time()

        # 초기 상태 생성
        initial_state: AgentStateDict = {
            'user_query': user_query,
            'user_location': user_location,
            'max_distance_km': max_distance_km,
            'chat_history': chat_history or [],
            'visited_nodes': [],
            'current_step': 'initialized'
        }

        # Workflow 컴파일
        app = self.compile()

        # 실행
        config = {"configurable": {"thread_id": "default"}}

        try:
            # astream으로 스트리밍 실행
            final_state = None
            async for state in app.astream(initial_state, config):
                final_state = state

            # 실행 시간 기록
            execution_time = time.time() - start_time
            if final_state:
                # 최종 상태 추출 (마지막 노드의 결과)
                last_node_state = list(final_state.values())[-1]
                last_node_state['execution_time'] = execution_time
                return last_node_state

            return initial_state

        except Exception as e:
            print(f"Workflow 실행 오류: {e}")
            return {
                **initial_state,
                'error': str(e),
                'execution_time': time.time() - start_time
            }

    def get_graph_visualization(self) -> str:
        """그래프 시각화 정보 반환 (Mermaid 형식)"""

        mermaid = """
graph TD
    START([시작]) --> A[QueryAnalyzer]
    A -->|질의 분석| B[LibraryRetriever]
    B -->|도서관 검색| C[ContentProcessor]
    C -->|컨텐츠 가공| D[ResponseGenerator]
    D -->|응답 생성| END([종료])

    style A fill:#e1f5ff
    style B fill:#fff4e1
    style C fill:#f3e1ff
    style D fill:#e1ffe1
"""
        return mermaid.strip()

    def get_graph_dict(self) -> Dict[str, Any]:
        """그래프 구조를 딕셔너리로 반환"""

        return {
            "nodes": [
                {
                    "id": "analyze_query",
                    "name": "QueryAnalyzer",
                    "description": "사용자 질문을 분석하여 검색 파라미터 추출",
                    "color": "#e1f5ff"
                },
                {
                    "id": "retrieve_libraries",
                    "name": "LibraryRetriever",
                    "description": "RAG 기반 도서관 검색",
                    "color": "#fff4e1"
                },
                {
                    "id": "process_content",
                    "name": "ContentProcessor",
                    "description": "검색 결과를 시민 친화적으로 변환",
                    "color": "#f3e1ff"
                },
                {
                    "id": "generate_response",
                    "name": "ResponseGenerator",
                    "description": "최종 사용자 응답 생성",
                    "color": "#e1ffe1"
                }
            ],
            "edges": [
                {"from": "analyze_query", "to": "retrieve_libraries"},
                {"from": "retrieve_libraries", "to": "process_content"},
                {"from": "process_content", "to": "generate_response"}
            ]
        }
