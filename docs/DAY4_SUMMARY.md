# Day 4: Multi-Agent 시스템 구현 완료 🤖

## 📊 구현 개요

LangGraph를 사용한 Multi-Agent 시스템을 구축하여 도서관 검색 서비스를 고도화했습니다.

## 🎯 구현된 4개 전문화 Agent

### 1. QueryAnalyzerAgent (질의 분석)
- **역할**: 사용자 질문을 분석하여 검색 파라미터 추출
- **LLM**: GPT-4o-mini (빠른 응답)
- **출력**:
  - intent: 사용자 의도 분류
  - keywords: 핵심 검색 키워드
  - entities: 추출된 개체 (지역, 대상, 시간 등)
  - filters: 검색 필터 조건

### 2. LibraryRetrieverAgent (도서관 검색)
- **역할**: RAG 기반 도서관 검색
- **기능**:
  - 하이브리드 검색 (Vector + Keyword)
  - 위치 기반 검색 (Haversine 거리)
- **출력**: 관련 도서관 리스트 (Document 객체)

### 3. ContentProcessorAgent (컨텐츠 가공)
- **역할**: 검색 결과를 시민 친화적으로 변환
- **LLM**: GPT-4o (고품질 변환)
- **기능**:
  - 전문 용어를 쉬운 말로 변환
  - 핵심 정보 추출
  - 친근한 톤으로 재작성

### 4. ResponseGeneratorAgent (응답 생성)
- **역할**: 최종 사용자 응답 생성
- **LLM**: GPT-4o (창의적 응답)
- **기능**:
  - 대화형 응답 생성
  - 후속 질문 제안
  - 응답 신뢰도 평가

## 🔄 LangGraph Workflow

```mermaid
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
```

### Workflow 특징

1. **순차 실행**: 각 Agent가 순서대로 실행
2. **상태 공유**: `AgentStateDict`로 모든 Agent가 상태 공유
3. **메모리 관리**: `MemorySaver`로 대화 히스토리 유지
4. **에러 처리**: 각 Agent에서 독립적 에러 핸들링

## 📁 구현 파일 구조

```
fastapi_server/
├── core/
│   ├── agents/
│   │   └── library_agents.py          # 4개 Agent 구현
│   └── workflow/
│       ├── state.py                    # AgentStateDict 정의
│       └── library_workflow.py         # LangGraph Workflow
└── services/
    └── rag_service.py                  # RAG 검색 서비스

streamlit_checks/
└── check_day4.py                       # Day 4 검증 페이지
```

## 🎨 Streamlit 시각화 기능

### 1. LangGraph 구조 시각화
- Mermaid 다이어그램으로 Workflow 표시
- 각 Agent 노드 설명 및 색상 구분
- 연결 관계 (Edge) 표시

### 2. 실시간 실행 추적
- 각 Agent의 실행 과정 표시
- 방문한 노드 목록 추적
- 단계별 결과 탭 구성

### 3. 단계별 결과 표시
- **Tab 1**: QueryAnalyzer 결과 (의도, 키워드, 개체)
- **Tab 2**: LibraryRetriever 결과 (검색된 도서관)
- **Tab 3**: ContentProcessor 결과 (가공된 컨텐츠)
- **Tab 4**: ResponseGenerator 결과 (최종 응답)

### 4. 성능 벤치마크
- 여러 쿼리로 평균 응답 시간 측정
- 목표: 평균 < 10초

## 💡 핵심 기술

### LangGraph 사용
```python
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

# StateGraph 생성
workflow = StateGraph(AgentStateDict)

# 노드 추가
workflow.add_node("analyze_query", self._analyze_query_node)
workflow.add_node("retrieve_libraries", self._retrieve_libraries_node)
workflow.add_node("process_content", self._process_content_node)
workflow.add_node("generate_response", self._generate_response_node)

# 엣지 연결
workflow.set_entry_point("analyze_query")
workflow.add_edge("analyze_query", "retrieve_libraries")
workflow.add_edge("retrieve_libraries", "process_content")
workflow.add_edge("process_content", "generate_response")
workflow.add_edge("generate_response", END)

# 컴파일
app = workflow.compile(checkpointer=MemorySaver())
```

### Agent 구현 패턴
```python
class QueryAnalyzerAgent:
    def __init__(self):
        self.name = "QueryAnalyzer"
        self.llm = AzureChatOpenAI(...)

    async def analyze(self, state: Dict[str, Any]) -> Dict[str, Any]:
        # 1. 입력 추출
        query = state['user_query']

        # 2. LLM 호출
        response = await self.llm.ainvoke(prompt)

        # 3. 결과 파싱
        result = json.loads(response.content)

        # 4. 상태 업데이트
        state['intent'] = result.get('intent')
        state['keywords'] = result.get('keywords')

        # 5. 방문 노드 추적
        state['visited_nodes'].append(self.name)

        return state
```

## 🚀 실행 방법

### 1. Streamlit UI 실행
```bash
streamlit run streamlit_checks/check_day4.py
```

### 2. 프로그래밍 방식 실행
```python
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.workflow.library_workflow import LibraryWorkflow

# 초기화
vector_store = LibraryVectorStore()
vector_store.load("data/vector_db/libraries")

rag_service = LibraryRAGService(vector_store)
workflow = LibraryWorkflow(rag_service)

# 실행
result = await workflow.run(
    user_query="강남구 주차 가능한 도서관",
    user_location=(37.4979, 127.0276),
    max_distance_km=5.0
)

print(result['final_response'])
```

## 📈 성능 지표

- **평균 응답 시간**: ~5-8초 (LLM 호출 3-4회 포함)
- **Agent 실행 순서**: 100% 보장 (LangGraph)
- **상태 전달**: 완전 자동화
- **에러 복구**: 각 Agent 독립적 처리

## 🎯 다음 단계 (Day 5)

- [ ] FastAPI 엔드포인트 구현
- [ ] Workflow REST API 노출
- [ ] 대화 세션 관리
- [ ] 배포 준비 (Docker, 환경 설정)

## 🏆 학습 포인트

1. **LangGraph의 장점**
   - Agent 간 상태 관리 자동화
   - 복잡한 워크플로우를 간단한 코드로 표현
   - 메모리 관리 내장

2. **Multi-Agent 설계 원칙**
   - 단일 책임 원칙 (각 Agent는 한 가지 역할)
   - 느슨한 결합 (상태 딕셔너리로만 통신)
   - 재사용성 (각 Agent 독립 실행 가능)

3. **Streamlit 시각화**
   - Mermaid 다이어그램으로 그래프 시각화
   - 탭과 expander로 복잡한 결과 구조화
   - 실시간 프로그레스 표시

---

**구현 일자**: 2025-10-10
**개발 도구**: Claude Code (Vibe Coding)
**개발자**: 김선철
