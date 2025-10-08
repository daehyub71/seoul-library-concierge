# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소의 코드를 작업할 때 참고하는 가이드입니다.

## 프로젝트 개요

**서울 도서관 컨시어지** - 서울시 도서관 정보를 통합하여 시민들에게 AI 기반 도서관 검색 서비스를 제공하는 Multi-Agent AI 시스템입니다. 위치 기반 도서관 검색, 도서 검색, 강좌/행사 정보 제공, AI 챗봇을 통한 대화형 정보 검색을 지원합니다.

**기술 스택:**
- **프론트엔드:** Streamlit (Python 웹 인터페이스)
- **백엔드:** FastAPI + LangChain + LangGraph
- **AI/ML:** Azure OpenAI (GPT-4o, text-embedding-3-large), FAISS 벡터 데이터베이스
- **인프라:** Docker, SQLite (세션 관리), pytest

## 자주 사용하는 명령어

### 환경 설정
```bash
# 환경 변수 템플릿 복사 및 Azure OpenAI 자격 증명 설정
cp .env.example .env
# .env 파일을 편집하여 Azure OpenAI 설정 입력 (AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT 등)

# 의존성 설치
pip install -r requirements.txt              # 서버 의존성
pip install -r requirements-client.txt       # 클라이언트 의존성
pip install -r requirements-dev.txt          # 개발 도구
```

### 애플리케이션 실행

**Docker (권장):**
```bash
# 전체 스택 시작
docker-compose up --build

# 백그라운드 실행
docker-compose up -d
```

**로컬 개발:**
```bash
# 터미널 1: FastAPI 서버 시작
cd fastapi_server
uvicorn main:app --reload --port 8000
# 서버: http://localhost:8000
# API 문서: http://localhost:8000/docs

# 터미널 2: Streamlit 클라이언트 시작
cd streamlit_app
streamlit run main.py
# 클라이언트: http://localhost:8501
```

### 데이터 수집 및 Vector DB 구축
```bash
# Seoul Open API에서 데이터 수집
python scripts/collect_data.py

# Vector Database 구축
python scripts/build_vector_db.py

# 데이터 품질 점검
python scripts/check_data_quality.py
```

### 개발 단계별 점검
```bash
# Day 1: API 연결 및 환경 설정 점검
streamlit run streamlit_checks/check_day1.py

# Day 2: 데이터 수집 상태 점검
streamlit run streamlit_checks/check_day2.py

# Day 3: Vector DB 및 RAG 점검
streamlit run streamlit_checks/check_day3.py

# Day 4: Multi-Agent 시스템 점검
streamlit run streamlit_checks/check_day4.py

# Day 5: API 엔드포인트 점검
streamlit run streamlit_checks/check_day5.py

# Day 6: UI 컴포넌트 점검
streamlit run streamlit_checks/check_day6.py
```

### 테스트
```bash
# 전체 테스트 실행
pytest

# 커버리지 포함
pytest --cov=fastapi_server --cov-report=html

# 특정 테스트 스위트 실행
pytest tests/unit/                  # 단위 테스트만
pytest tests/integration/           # 통합 테스트만
pytest tests/e2e/                   # E2E 테스트만

# 특정 마커로 실행
pytest -m unit
pytest -m integration
pytest -m e2e

# 단일 테스트 파일 실행
pytest tests/unit/test_agents.py
```

### 코드 품질
```bash
# 코드 포맷팅
black fastapi_server streamlit_app tests

# Import 정렬
isort fastapi_server streamlit_app tests

# 린팅
flake8 fastapi_server streamlit_app

# 타입 체킹
mypy fastapi_server
```

## 아키텍처 개요

### Multi-Agent 시스템 (LangGraph Workflow)

이 애플리케이션의 핵심은 LangGraph로 오케스트레이션되는 **4개 에이전트 워크플로우**입니다:

1. **LibraryQueryAnalyzer** - 사용자 질의를 분석하여 의도, 카테고리, 키워드, 엔티티를 추출
2. **LibraryRetriever** - FAISS에서 하이브리드 검색(벡터 + 키워드)을 수행하여 관련 도서관 정보 검색
3. **LibraryContentProcessor** - 공식 문서 언어를 시민 친화적인 콘텐츠로 변환 (핵심 포인트 및 용어 설명)
4. **LibraryResponseGenerator** - 후속 질문 및 관련 링크와 함께 대화형 응답 생성

**워크플로우 흐름:**
```
사용자 질의 → 질의 분석 → 문서 검색 → 콘텐츠 처리 → 응답 생성 → 최종 답변
```

각 에이전트:
- `fastapi_server/core/agents/interfaces.py`의 인터페이스를 구현
- 성공/오류 상태를 포함한 `AgentResult` 반환
- `fastapi_server/core/workflow/library_workflow.py`에 정의된 조건부 엣지를 통해 오케스트레이션

### 상태 관리

워크플로우는 `fastapi_server/core/workflow/state.py`에 정의된 타입이 지정된 상태 딕셔너리(`LibraryStateDict`)를 사용합니다:
- 사용자 질의 및 세션 정보
- 각 에이전트의 중간 결과 (키워드, 검색 결과, 간소화된 콘텐츠)
- 최종 응답 데이터
- 처리 시간 및 오류 추적

**주요 상태 관리 유틸리티:**
- `StateManager` - 상태 생성, 업데이트, 오류 처리 관리
- `WorkflowRouter` - 신뢰도 점수 및 결과 품질에 따라 에이전트 간 조건부 라우팅 로직 구현
- `StateTransitionRules` - 허용되는 상태 전환 검증

### API 구조

**주요 라우트:**
- `/api/v1/health` - 헬스 체크 엔드포인트
- `/api/v1/library/search` - 도서관 검색 (위치 기반)
- `/api/v1/book/search` - 도서 검색
- `/api/v1/program/search` - 강좌/행사 검색
- `/api/v1/chat/message` - 채팅 메시지 전송 (워크플로우 트리거)
- `/api/v1/chat/session` - 새 채팅 세션 생성
- `/api/v1/chat/history/{session_id}` - 채팅 히스토리 조회

**주요 파일:**
- `fastapi_server/main.py` - FastAPI 앱 초기화 및 미들웨어 설정
- `fastapi_server/api/v1/chat.py` - 채팅 엔드포인트 (메인 워크플로우 진입점)
- `fastapi_server/api/v1/library.py` - 도서관 검색 엔드포인트
- `fastapi_server/api/v1/book.py` - 도서 검색 엔드포인트
- `fastapi_server/api/v1/program.py` - 강좌/행사 엔드포인트
- `fastapi_server/core/config.py` - Pydantic Settings를 사용한 설정 관리

### 클라이언트 아키텍처

Streamlit 프론트엔드(`streamlit_app/`)는 다음과 같이 구성됩니다:
- `main.py` - 진입점 및 메인 앱 로직 (홈페이지)
- `pages/` - 멀티페이지 앱 구조
  - `1_🗺️_도서관_찾기.py` - 지도 기반 도서관 검색
  - `2_📖_도서_검색.py` - 도서 검색
  - `3_🎓_강좌_행사.py` - 강좌/행사 정보
  - `4_💬_AI_챗봇.py` - AI 챗봇 인터페이스
  - `9_🔧_관리자.py` - 관리자 전용 (데이터 점검)
- `components/` - 재사용 가능한 UI 컴포넌트 (도서관 카드, 도서 카드, 지도 뷰어, 채팅 인터페이스)
- `services/api_client.py` - 백엔드 API 호출을 위한 HTTP 클라이언트
- `utils/` - 세션 관리, 포맷팅, 입력 검증

## 중요한 개발 노트

### 환경 변수

**필수 Azure OpenAI 설정:**
```bash
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_GPT4O=gpt-4o
AZURE_OPENAI_DEPLOYMENT_GPT4O_MINI=gpt-4o-mini
AZURE_OPENAI_DEPLOYMENT_EMBEDDING=text-embedding-3-large
```

**필수 Seoul Open API 설정:**
```bash
SEOUL_API_KEY=your_seoul_api_key
SEOUL_API_BASE_URL=http://openapi.seoul.go.kr:8088
```

모든 설정은 `fastapi_server/core/config.py`를 통해 Pydantic Settings로 관리되며 유효성 검사가 포함됩니다.

### Seoul Open API 통합

이 프로젝트는 15개의 Seoul Open API 엔드포인트를 통합합니다:

**도서관 관련 API (10개):**
1. `SeoulPublicLibraryInfo` - 서울시 공공도서관 현황
2. `SeoulSmallLibraryInfo` - 서울시 작은도서관 현황
3. `SeoulPublicLibraryOperationInfo` - 공공도서관 운영 정보
4. `SeoulLibraryProgramInfo` - 도서관 프로그램 정보
5. `SeoulPublicLibraryFacilityInfo` - 공공도서관 시설 정보
6. 기타 5개 API

**도서 관련 API (5개):**
7. `SeoulLibraryNewBookInfo` - 신간 도서 정보
8. `SeoulLibraryPopularBookInfo` - 인기 도서 정보
9. `SeoulLibraryRecommendBookInfo` - 추천 도서 정보
10. 기타 2개 API

**API 클라이언트 구현:**
- `fastapi_server/services/seoul_api_client.py` - Seoul Open API HTTP 클라이언트
- `fastapi_server/services/data_collector.py` - 병렬 데이터 수집
- `fastapi_server/services/data_processor.py` - 데이터 전처리 및 정규화

### 에이전트 인터페이스 패턴

에이전트를 구현하거나 수정할 때:
1. 모든 에이전트는 `BaseAgent`를 상속하고 특정 인터페이스(예: `ILibraryQueryAnalyzer`)를 구현해야 함
2. 각 에이전트는 특정 작업을 위한 추상 메서드와 타입이 지정된 입력/출력 클래스를 받는 통합 `process()` 메서드를 가짐
3. 일관된 오류 처리를 유지하기 위해 모든 반환 값에 `AgentResult` 래퍼 사용
4. 입력/출력 데이터 클래스(예: `QueryAnalysisInput`, `QueryAnalysisOutput`)는 `fastapi_server/core/agents/interfaces.py`에 인터페이스와 함께 정의됨

### LangGraph 워크플로우 수정

`fastapi_server/core/workflow/library_workflow.py`에서 워크플로우를 수정할 때:
- 각 노드는 `LibraryStateDict`를 받아 업데이트된 `LibraryStateDict`를 반환하는 비동기 함수
- 상태 업데이트를 위해 `StateManager` 유틸리티 메서드 사용 (상태를 직접 변경하지 말 것)
- 조건부 엣지는 워크플로우 빌더에서 정의되며 의사 결정 로직에 `WorkflowRouter` 사용
- 워크플로우 그래프는 `LibraryWorkflowBuilder.build_graph()` 메서드에서 구축됨

### Vector Database

- 유사도 검색을 위해 IVF 인덱스 타입을 사용하는 FAISS 사용
- 임베딩 차원: 3072 (text-embedding-3-large)
- Vector DB 경로: `./data/vector_db` (`VECTOR_DB_PATH`로 설정 가능)
- 하이브리드 검색: Vector 검색 + Keyword 검색 + RRF (Reciprocal Rank Fusion) 알고리즘
- 위치 기반 검색: Haversine 거리 계산 통합

**Vector DB 구축 프로세스:**
1. Seoul Open API에서 데이터 수집
2. 도서관 정보를 LangChain `Document`로 변환 (청킹: 500자, 50자 오버랩)
3. text-embedding-3-large로 임베딩 생성
4. FAISS IVF 인덱스 생성 및 저장

### RAG (Retrieval-Augmented Generation)

**RAG 서비스 구현:**
- `fastapi_server/core/services/rag_service.py` - RAG 검색 서비스
- 하이브리드 검색: Vector 유사도 검색 + 키워드 검색
- RRF 알고리즘으로 검색 결과 병합 및 재순위화
- 위치 기반 필터링: 사용자 위치 기준 거리 계산 (Haversine)

**검색 파라미터:**
- `RAG_TOP_K=5` - 반환할 문서 개수
- `RAG_SIMILARITY_THRESHOLD=0.7` - 유사도 임계값
- `RAG_LOCATION_RADIUS_KM=5.0` - 위치 검색 반경 (km)

### 로깅

- `structlog` 및 `python-json-logger`를 사용한 구조화된 로깅
- `fastapi_server/core/logging_config.py`에 로거 설정
- 모든 에이전트는 일관된 로깅을 위해 `LoggerMixin` 상속
- `LOG_LEVEL` 환경 변수로 로그 레벨 제어 (DEBUG, INFO, WARNING, ERROR)

### 테스트 전략

- `tests/unit/` - 개별 에이전트 및 서비스 단위 테스트
- `tests/integration/` - API 엔드포인트 통합 테스트
- `tests/e2e/` - 전체 사용자 시나리오 E2E 테스트
- `tests/conftest.py` - pytest 설정 및 공통 픽스처
- 테스트용 Azure OpenAI 호출 모킹 (테스트 설정에서 플레이스홀더 자격 증명 사용)
- 비동기 테스트 지원을 위해 `pytest-asyncio` 사용

### 지리 정보 처리

**위치 기반 기능:**
- `fastapi_server/utils/geo.py` - Haversine 거리 계산
- `geopy` - 주소 지오코딩
- `folium` - Streamlit 지도 시각화
- `streamlit-folium` - Streamlit-Folium 통합

**지도 기능:**
- 사용자 위치 기준 도서관 검색
- 지도에 도서관 마커 표시 (클러스터링)
- 거리 계산 및 정렬
- 도서관 상세 정보 팝업

## 데이터 흐름

### 1. 데이터 수집 단계
```
Seoul Open API → data_collector.py → data/raw/*.json
```

### 2. 데이터 전처리 단계
```
data/raw/*.json → data_processor.py → data/processed/*.json
```

### 3. Vector DB 구축 단계
```
data/processed/*.json → vector_store.py → data/vector_db/index.faiss
```

### 4. 검색 단계
```
사용자 질의 → RAG 서비스 → Vector DB + 위치 필터링 → 검색 결과
```

### 5. 챗봇 워크플로우 단계
```
사용자 메시지 → Multi-Agent Workflow → LLM 응답 → 사용자
```

## 프로젝트 일정 (1주 개발)

**Day 1-2:** 환경 설정, API 연동, 데이터 수집
**Day 3:** Vector DB 구축 및 RAG 시스템
**Day 4:** Multi-Agent 시스템 구현
**Day 5:** FastAPI 백엔드 API 개발
**Day 6:** Streamlit UI 개발
**Day 7:** 테스트 및 배포

각 단계별로 `streamlit_checks/check_day*.py` 점검 앱을 통해 진행 상황 확인 가능

## 참고 문서

- [PROJECT_PLAN.md](docs/PROJECT_PLAN.md) - 전체 개발 계획서 (1주 + 확장 로드맵)
- [DETAILED_TASKS.md](docs/DETAILED_TASKS.md) - 상세 Task 분할 (Day 1-4)
- [DETAILED_TASKS_DAY5_7.md](docs/DETAILED_TASKS_DAY5_7.md) - 상세 Task 분할 (Day 5-7)
- [README.md](README.md) - 프로젝트 개요 및 빠른 시작 가이드
