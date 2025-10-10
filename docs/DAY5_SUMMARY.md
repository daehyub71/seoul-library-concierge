# Day 5: FastAPI 백엔드 API 개발 완료 보고서

## 📋 개요

Day 5에서는 **FastAPI 백엔드 API**를 구현하여 Day 4에서 개발한 Multi-Agent 시스템을 REST API로 노출했습니다.

---

## ✅ 완료된 작업

### 1. API 라우터 구현

#### 1.1 Library API (`fastapi_server/api/v1/library.py`)

**엔드포인트:**
- `POST /api/v1/library/search` - 도서관 검색 (위치 기반 + 일반 검색)
- `GET /api/v1/library/libraries/{library_id}` - 도서관 상세 정보
- `GET /api/v1/library/districts` - 서울시 자치구 목록
- `GET /api/v1/library/stats` - 도서관 통계

**주요 기능:**
- RAG Service 의존성 주입
- 위치 기반 검색 (위도/경도 + 최대 거리)
- 하이브리드 검색 (Vector + Keyword)
- Pydantic 모델 기반 Request/Response 검증

**Request 모델:**
```python
class LibrarySearchRequest(BaseModel):
    query: str
    latitude: Optional[float]
    longitude: Optional[float]
    max_distance_km: float = 5.0
    limit: int = Field(10, ge=1, le=50)
```

#### 1.2 Chat API (`fastapi_server/api/v1/chat.py`)

**엔드포인트:**
- `POST /api/v1/chat/message` - 챗봇 메시지 전송 (Workflow 연동)
- `POST /api/v1/chat/session` - 새 채팅 세션 생성
- `GET /api/v1/chat/history/{session_id}` - 채팅 기록 조회
- `DELETE /api/v1/chat/session/{session_id}` - 세션 삭제

**주요 기능:**
- **LangGraph Workflow 통합**
- 세션 ID 기반 대화 관리
- 후속 질문 제안
- 관련 도서관 추출
- 메타데이터 포함 응답

**Response 모델:**
```python
class ChatMessageResponse(BaseModel):
    success: bool
    session_id: str
    response: str
    follow_up_questions: List[str]
    action_buttons: List[Dict[str, str]]
    related_libraries: List[Dict[str, Any]]
    metadata: Optional[Dict[str, Any]]
```

#### 1.3 Program API (`fastapi_server/api/v1/program.py`)

**엔드포인트:**
- `GET /api/v1/program/programs` - 강좌/프로그램 검색
- `GET /api/v1/program/programs/{program_id}` - 프로그램 상세 정보

**쿼리 파라미터:**
- `query`: 검색어
- `district`: 자치구
- `age_group`: 연령대
- `category`: 카테고리
- `limit`: 결과 수 (기본 20개)

#### 1.4 Book API (`fastapi_server/api/v1/book.py`)

**엔드포인트:**
- `GET /api/v1/book/popular` - 인기 대출 도서 100선
- `GET /api/v1/book/new` - 신간 도서

#### 1.5 Health API (`fastapi_server/api/v1/health.py`)

**엔드포인트:**
- `GET /api/v1/health` - 헬스체크 (서버 상태)
- `GET /api/v1/readiness` - 준비 상태 확인 (Vector DB, Agents)

---

### 2. API 라우터 통합 (`fastapi_server/api/v1/router.py`)

**구조:**
```python
api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(library.router, prefix="/library", tags=["library"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(program.router, prefix="/program", tags=["program"])
api_router.include_router(book.router, prefix="/book", tags=["book"])
```

**URL 구조:**
- `/api/v1/health`
- `/api/v1/library/*`
- `/api/v1/chat/*`
- `/api/v1/program/*`
- `/api/v1/book/*`

---

### 3. 메인 FastAPI 앱 구현 (`fastapi_server/main.py`)

**주요 기능:**

#### 3.1 애플리케이션 생명주기 관리
```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Seoul Library Concierge 시작")
    # Vector DB 로드 등 초기화 로직
    yield
    print("🛑 Seoul Library Concierge 종료")
```

#### 3.2 CORS 설정
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501",
        settings.CLIENT_URL
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

#### 3.3 API 문서 자동 생성
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

#### 3.4 서버 설정
```python
uvicorn.run(
    "main:app",
    host="0.0.0.0",
    port=8000,
    reload=True,
    log_level="info"
)
```

---

### 4. Config 업데이트

**추가된 설정:**
```python
CLIENT_URL: str = "http://localhost:8501"
```

CORS와 Streamlit 클라이언트 연동을 위한 설정 추가

---

### 5. Day 5 Streamlit 점검 페이지 (`streamlit_checks/check_day5.py`)

**주요 기능:**

1. **서버 실행 확인**
   - Health API 호출
   - 서버 상태 체크

2. **Library API 테스트**
   - 검색어 입력
   - 위치 기반 검색 (위도/경도)
   - 검색 결과 표시

3. **Chat API 테스트**
   - 챗봇 메시지 전송
   - AI 응답 표시
   - 후속 질문 표시
   - 관련 도서관 표시

4. **Program/Book API 테스트**
   - 강좌 목록 조회
   - 인기 도서 조회

5. **API 문서 링크**
   - Swagger UI 링크
   - ReDoc 링크

6. **완료 체크리스트**
   - 9개 항목 체크
   - 완료 보고 버튼

---

## 📊 구현된 API 엔드포인트 목록

### Health (2개)
- `GET /api/v1/health`
- `GET /api/v1/readiness`

### Library (4개)
- `POST /api/v1/library/search`
- `GET /api/v1/library/libraries/{library_id}`
- `GET /api/v1/library/districts`
- `GET /api/v1/library/stats`

### Chat (4개)
- `POST /api/v1/chat/message`
- `POST /api/v1/chat/session`
- `GET /api/v1/chat/history/{session_id}`
- `DELETE /api/v1/chat/session/{session_id}`

### Program (2개)
- `GET /api/v1/program/programs`
- `GET /api/v1/program/programs/{program_id}`

### Book (2개)
- `GET /api/v1/book/popular`
- `GET /api/v1/book/new`

**총 14개 API 엔드포인트 구현**

---

## 🏗️ 아키텍처

```
FastAPI Server (Port 8000)
│
├── main.py (앱 생성, CORS, Lifespan)
│
├── api/v1/
│   ├── router.py (라우터 통합)
│   ├── health.py
│   ├── library.py (RAG Service 의존성)
│   ├── chat.py (Workflow 의존성)
│   ├── program.py
│   └── book.py
│
├── core/
│   ├── config.py (설정)
│   ├── workflow/ (LangGraph Workflow)
│   ├── agents/ (4개 Agent)
│   └── services/ (RAG Service)
│
└── services/
    └── vector_store.py (FAISS Vector DB)
```

---

## 🔧 핵심 설계 원칙

### 1. Dependency Injection 패턴

**RAG Service 의존성:**
```python
def get_rag_service() -> LibraryRAGService:
    global _rag_service
    if _rag_service is None:
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")
        _rag_service = LibraryRAGService(vector_store)
    return _rag_service

@router.post("/search")
async def search_libraries(
    request: LibrarySearchRequest,
    rag_service: LibraryRAGService = Depends(get_rag_service)
):
    ...
```

**Workflow 의존성:**
```python
async def get_workflow():
    global _workflow
    if _workflow is None:
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")
        rag_service = LibraryRAGService(vector_store)
        _workflow = LibraryWorkflow(rag_service)
    return _workflow
```

### 2. Pydantic 기반 검증

**장점:**
- 자동 Request/Response 검증
- 타입 안전성
- 자동 API 문서 생성
- 명확한 에러 메시지

### 3. 에러 처리

```python
try:
    # 로직
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

### 4. 비동기 처리

모든 엔드포인트는 `async/await` 패턴 사용:
- 높은 동시성
- 효율적인 리소스 사용
- LangChain/LangGraph와 호환

---

## 🧪 테스트 방법

### 1. 서버 실행

```bash
cd fastapi_server
python3 main.py
```

### 2. Swagger UI 접속

브라우저에서 `http://localhost:8000/docs` 접속

### 3. Streamlit 점검 앱 실행

**Terminal 1: 서버 실행**
```bash
cd seoul-library-concierge/fastapi_server
python3 main.py
```

**Terminal 2: 점검 앱 실행**
```bash
streamlit run streamlit_checks/check_day5.py
```

### 4. API 호출 예시

**Library Search:**
```bash
curl -X POST "http://localhost:8000/api/v1/library/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "강남구 도서관",
    "latitude": 37.4979,
    "longitude": 127.0276,
    "max_distance_km": 3.0,
    "limit": 5
  }'
```

**Chat Message:**
```bash
curl -X POST "http://localhost:8000/api/v1/chat/message" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "아이랑 주말에 갈만한 도서관 추천해줘",
    "location": [37.4979, 127.0276]
  }'
```

---

## 📈 성능 고려사항

### 1. Vector DB 로딩
- 전역 인스턴스 캐싱 (`_rag_service`, `_workflow`)
- 앱 시작 시 한 번만 로드
- 메모리 효율성

### 2. 비동기 처리
- 모든 I/O 작업 비동기화
- 동시 요청 처리 능력 향상

### 3. CORS 최적화
- 필요한 Origin만 허용
- Credentials 지원

---

## 🔜 다음 단계 (TODO)

### 1. 실제 데이터 연동
- [ ] Program API - Vector DB 또는 직접 검색
- [ ] Book API - 인기 도서 실제 데이터 로드
- [ ] Library Detail - JSON 파일 또는 DB에서 조회

### 2. 세션 관리
- [ ] Redis 기반 세션 스토리지
- [ ] 채팅 히스토리 DB 저장
- [ ] 세션 만료 정책

### 3. 캐싱
- [ ] Redis 캐싱 레이어
- [ ] 검색 결과 캐싱
- [ ] Vector DB 쿼리 캐싱

### 4. 인증/권한
- [ ] API 키 인증
- [ ] Rate Limiting
- [ ] 사용자별 쿼터

### 5. 모니터링
- [ ] LangSmith 통합
- [ ] LangFuse 통합
- [ ] 로그 수집 (structlog)
- [ ] 메트릭 수집 (Prometheus)

---

## 📝 체크리스트

- [x] Library API 구현 (search, detail, districts, stats)
- [x] Chat API 구현 (message, session, history)
- [x] Program API 구현
- [x] Book API 구현
- [x] Health API 구현
- [x] API 라우터 통합
- [x] CORS 설정
- [x] Lifespan 이벤트
- [x] Dependency Injection
- [x] Pydantic 모델 정의
- [x] 에러 처리
- [x] API 문서 자동 생성 (Swagger UI, ReDoc)
- [x] Day 5 Streamlit 점검 페이지
- [x] Config CLIENT_URL 추가

---

## 🎯 Day 5 목표 달성도

- ✅ **10개 이상 API 엔드포인트**: 14개 구현
- ✅ **Workflow 연동**: Chat API에서 LangGraph 실행
- ✅ **API 문서 자동 생성**: Swagger UI + ReDoc
- ✅ **Dependency Injection**: RAG Service, Workflow
- ✅ **CORS 설정**: Streamlit 클라이언트 연동
- ✅ **점검 페이지**: 모든 API 테스트 가능

---

## 🎉 Day 5 완료!

**완료 항목:**
- FastAPI 백엔드 API 구현 (14개 엔드포인트)
- Workflow 연동 (Chat API)
- API 문서 자동 생성
- Streamlit 점검 페이지

**다음 단계:**
- **Day 6**: Streamlit UI 개발
  - 메인 화면
  - 도서관 찾기 (지도 통합)
  - AI 챗봇 페이지
  - 도서/프로그램 페이지
