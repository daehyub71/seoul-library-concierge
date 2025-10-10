"""
도서관 Multi-Agent 시스템

4개의 전문화된 Agent로 구성:
1. QueryAnalyzer - 질의 분석
2. LibraryRetriever - 도서관 검색
3. ContentProcessor - 컨텐츠 가공
4. ResponseGenerator - 응답 생성
"""

from typing import List, Dict, Any, Optional
from langchain_openai import AzureChatOpenAI
from langchain.schema import Document
import json
import re

from fastapi_server.core.config import get_settings
from fastapi_server.core.services.rag_service import LibraryRAGService


class QueryAnalyzerAgent:
    """질의 분석 Agent - 사용자 질문을 분석하여 검색 파라미터 추출"""

    def __init__(self):
        self.name = "QueryAnalyzer"
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O_MINI,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.1
        )

    async def analyze(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """질의 분석 실행"""

        query = state['user_query']

        prompt = f"""
당신은 도서관 검색 전문가입니다. 사용자의 질문을 분석하여 JSON 형식으로 출력하세요.

사용자 질문: "{query}"

다음 정보를 추출하세요:

1. intent (의도) - 하나만 선택:
   - library_search: 도서관 찾기
   - facility_question: 시설/편의 문의
   - location_question: 위치/교통 문의
   - program_question: 프로그램/강좌 문의
   - general_question: 일반 질문

2. keywords: 핵심 검색 키워드 리스트 (3-5개)

3. entities (개체):
   - districts: 언급된 자치구 ["강남구", "서초구" 등]
   - target_audience: ["어린이", "청소년", "성인", "시니어"]
   - time: ["주말", "평일", "저녁", "오전"]
   - purpose: ["독서", "공부", "프로그램참여"]

4. filters (검색 필터):
   - has_parking: true/false (주차 관련 언급 시)
   - has_children_section: true/false (어린이 관련 언급 시)
   - open_weekend: true/false (주말 관련 언급 시)

5. confidence: 분석 신뢰도 (0.0-1.0)

**반드시 유효한 JSON 형식으로만 출력하세요.**

출력 예시:
{{
    "intent": "library_search",
    "keywords": ["강남", "주차", "어린이"],
    "entities": {{
        "districts": ["강남구"],
        "target_audience": ["어린이"],
        "time": [],
        "purpose": ["방문"]
    }},
    "filters": {{
        "has_parking": true,
        "has_children_section": true,
        "open_weekend": null
    }},
    "confidence": 0.9
}}
"""

        try:
            response = await self.llm.ainvoke(prompt)
            content = response.content.strip()

            # JSON 추출 (코드 블록 제거)
            if '```json' in content:
                content = content.split('```json')[1].split('```')[0].strip()
            elif '```' in content:
                content = content.split('```')[1].split('```')[0].strip()

            result = json.loads(content)

            state['intent'] = result.get('intent', 'library_search')
            state['keywords'] = result.get('keywords', [])
            state['entities'] = result.get('entities', {})
            state['filters'] = result.get('filters', {})
            state['confidence'] = result.get('confidence', 0.8)
            state['current_step'] = 'query_analyzed'

            # 방문 노드 추가
            if 'visited_nodes' not in state:
                state['visited_nodes'] = []
            state['visited_nodes'].append(self.name)

        except Exception as e:
            print(f"QueryAnalyzer 오류: {e}")
            # 기본값 설정
            state['intent'] = 'library_search'
            state['keywords'] = query.split()[:5]
            state['entities'] = {}
            state['filters'] = {}
            state['confidence'] = 0.5
            state['error'] = str(e)

        return state


class LibraryRetrieverAgent:
    """도서관 검색 Agent - RAG를 사용하여 관련 도서관 검색"""

    def __init__(self, rag_service: LibraryRAGService):
        self.name = "LibraryRetriever"
        self.rag_service = rag_service

    async def retrieve(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """도서관 검색 실행"""

        query = state['user_query']
        keywords = state.get('keywords', [])
        user_location = state.get('user_location')
        max_distance = state.get('max_distance_km', 5.0)

        try:
            # 위치 기반 검색
            if user_location:
                results = await self.rag_service.search_with_location(
                    query=query,
                    user_location=user_location,
                    max_distance_km=max_distance,
                    k=5
                )
                documents = [r['document'] for r in results]
                search_strategy = "location_based"

            # 하이브리드 검색
            else:
                documents = await self.rag_service.hybrid_search(
                    query=query,
                    keywords=keywords if keywords else None,
                    k=5
                )
                search_strategy = "hybrid"

            state['retrieved_documents'] = documents
            state['document_count'] = len(documents)
            state['search_strategy'] = search_strategy
            state['current_step'] = 'documents_retrieved'

            # 방문 노드 추가
            if 'visited_nodes' not in state:
                state['visited_nodes'] = []
            state['visited_nodes'].append(self.name)

        except Exception as e:
            print(f"LibraryRetriever 오류: {e}")
            state['retrieved_documents'] = []
            state['document_count'] = 0
            state['search_strategy'] = 'failed'
            state['error'] = str(e)

        return state


class ContentProcessorAgent:
    """컨텐츠 가공 Agent - 검색 결과를 시민 친화적으로 변환"""

    def __init__(self):
        self.name = "ContentProcessor"
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.3
        )

    async def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """컨텐츠 가공 실행"""

        documents = state.get('retrieved_documents', [])

        if not documents:
            state['simplified_content'] = "죄송합니다. 검색 결과가 없습니다."
            state['key_points'] = []
            return state

        try:
            # 문서 내용 병합
            content_parts = []
            for i, doc in enumerate(documents[:3], 1):  # 상위 3개만
                library_name = doc.metadata.get('library_name', f'도서관 {i}')
                content_parts.append(f"**{library_name}**\n{doc.page_content}\n")

            merged_content = "\n".join(content_parts)

            # 시민 친화적 변환
            prompt = f"""
다음 도서관 정보를 일반 시민이 이해하기 쉽게 요약하세요:

{merged_content}

요구사항:
- 친근한 말투 ("~해요", "~있어요")
- 핵심 정보만 간결하게
- 각 도서관별로 3-4줄 요약
- 이모지 사용 금지
- 불필요한 공문서 용어 제거

요약된 텍스트만 출력하세요.
"""

            response = await self.llm.ainvoke(prompt)
            simplified = response.content.strip()

            # 핵심 포인트 추출
            key_points = []
            for doc in documents[:3]:
                library_name = doc.metadata.get('library_name', '도서관')
                address = doc.metadata.get('address', '주소 정보 없음')
                key_points.append(f"{library_name} - {address}")

            state['simplified_content'] = simplified
            state['key_points'] = key_points
            state['current_step'] = 'content_processed'

            # 방문 노드 추가
            if 'visited_nodes' not in state:
                state['visited_nodes'] = []
            state['visited_nodes'].append(self.name)

        except Exception as e:
            print(f"ContentProcessor 오류: {e}")
            state['simplified_content'] = "컨텐츠 처리 중 오류가 발생했습니다."
            state['key_points'] = []
            state['error'] = str(e)

        return state


class ResponseGeneratorAgent:
    """응답 생성 Agent - 최종 사용자 응답 생성"""

    def __init__(self):
        self.name = "ResponseGenerator"
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.7
        )

    async def generate(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """최종 응답 생성"""

        query = state['user_query']
        simplified_content = state.get('simplified_content', '')
        document_count = state.get('document_count', 0)

        try:
            prompt = f"""
당신은 친근한 도서관 안내 AI입니다.

사용자 질문: {query}

도서관 정보:
{simplified_content}

검색 결과: {document_count}개 도서관

요구사항:
- 친근하고 도움이 되는 톤
- 명확한 구조 (마크다운 사용)
- 구체적인 액션 제안
- 이모지 사용 금지

응답을 생성하세요.
"""

            response = await self.llm.ainvoke(prompt)
            final_response = response.content.strip()

            # 후속 질문 제안
            followup_prompt = f"""
사용자가 물어볼만한 후속 질문 3개를 제안하세요:

원래 질문: {query}

JSON 배열로 출력: ["질문1", "질문2", "질문3"]
"""

            followup_response = await self.llm.ainvoke(followup_prompt)
            followup_content = followup_response.content.strip()

            # JSON 추출
            if '```json' in followup_content:
                followup_content = followup_content.split('```json')[1].split('```')[0].strip()
            elif '```' in followup_content:
                followup_content = followup_content.split('```')[1].split('```')[0].strip()

            try:
                suggested_followups = json.loads(followup_content)
            except:
                suggested_followups = [
                    "이 도서관의 운영시간이 궁금해요",
                    "주차 가능한가요?",
                    "어떤 프로그램이 있나요?"
                ]

            state['final_response'] = final_response
            state['suggested_followups'] = suggested_followups
            state['response_confidence'] = 0.85
            state['current_step'] = 'response_generated'

            # 방문 노드 추가
            if 'visited_nodes' not in state:
                state['visited_nodes'] = []
            state['visited_nodes'].append(self.name)

        except Exception as e:
            print(f"ResponseGenerator 오류: {e}")
            state['final_response'] = "응답 생성 중 오류가 발생했습니다."
            state['suggested_followups'] = []
            state['response_confidence'] = 0.0
            state['error'] = str(e)

        return state
