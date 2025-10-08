# 우리동네 도서관 컨시어지 - 상세 Task 분할 (Day 5-7)

> 이 문서는 DETAILED_TASKS.md의 연속입니다.

## 🗓️ Day 5: FastAPI 백엔드 API 개발

### Task 5.1: API 라우터 구현 - Library API (1.5h)

**새 파일 생성:**
```python
# fastapi_server/api/v1/library.py
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from pydantic import BaseModel, Field

router = APIRouter()

# Request/Response 모델
class LibrarySearchRequest(BaseModel):
    query: str = Field(..., description="검색어")
    latitude: Optional[float] = Field(None, description="사용자 위도")
    longitude: Optional[float] = Field(None, description="사용자 경도")
    max_distance_km: float = Field(5.0, description="최대 거리 (km)")
    limit: int = Field(10, ge=1, le=50, description="결과 수")
    filters: Optional[dict] = Field(default_factory=dict)

class LibrarySearchResponse(BaseModel):
    success: bool
    libraries: List[dict]
    total: int
    message: Optional[str] = None

class LibraryDetailResponse(BaseModel):
    success: bool
    library: dict
    related_programs: Optional[List[dict]] = None
    nearby_libraries: Optional[List[dict]] = None


# Dependency: RAG Service
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

# 전역 인스턴스 (실제로는 Dependency Injection 사용)
_rag_service = None

def get_rag_service() -> LibraryRAGService:
    """RAG Service 의존성"""
    global _rag_service
    if _rag_service is None:
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")
        _rag_service = LibraryRAGService(vector_store)
    return _rag_service


# API 엔드포인트
@router.post("/search", response_model=LibrarySearchResponse)
async def search_libraries(
    request: LibrarySearchRequest,
    rag_service: LibraryRAGService = Depends(get_rag_service)
):
    """도서관 검색"""
    try:
        # 위치 기반 검색
        if request.latitude and request.longitude:
            results = await rag_service.search_with_location(
                query=request.query,
                user_location=(request.latitude, request.longitude),
                max_distance_km=request.max_distance_km,
                k=request.limit
            )

            libraries = [
                {
                    "id": r["library_id"],
                    "name": r["library_name"],
                    "distance_km": r["distance_km"],
                    "score": r["final_score"],
                    "metadata": r["document"].metadata
                }
                for r in results
            ]

        # 일반 검색
        else:
            docs = await rag_service.hybrid_search(
                query=request.query,
                k=request.limit
            )

            libraries = [
                {
                    "id": doc.metadata.get("library_id"),
                    "name": doc.metadata.get("library_name"),
                    "type": doc.metadata.get("library_type"),
                    "district": doc.metadata.get("district"),
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in docs
            ]

        return LibrarySearchResponse(
            success=True,
            libraries=libraries,
            total=len(libraries)
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/libraries/{library_id}", response_model=LibraryDetailResponse)
async def get_library_detail(
    library_id: str,
    include_programs: bool = Query(False),
    include_nearby: bool = Query(False)
):
    """도서관 상세 정보"""
    try:
        # TODO: 실제 구현 (JSON 파일 또는 DB에서 조회)
        library = {
            "id": library_id,
            "name": "샘플 도서관",
            "address": "서울시 강남구",
            "phone": "02-1234-5678"
        }

        response_data = {
            "success": True,
            "library": library
        }

        # 선택적 정보 추가
        if include_programs:
            response_data["related_programs"] = []

        if include_nearby:
            response_data["nearby_libraries"] = []

        return LibraryDetailResponse(**response_data)

    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Library not found: {library_id}")


@router.get("/districts")
async def get_districts():
    """서울시 자치구 목록"""
    districts = [
        "강남구", "강동구", "강북구", "강서구", "관악구",
        "광진구", "구로구", "금천구", "노원구", "도봉구",
        "동대문구", "동작구", "마포구", "서대문구", "서초구",
        "성동구", "성북구", "송파구", "양천구", "영등포구",
        "용산구", "은평구", "종로구", "중구", "중랑구"
    ]

    return {
        "success": True,
        "districts": districts
    }


@router.get("/stats")
async def get_library_stats():
    """도서관 통계"""
    # TODO: 실제 통계 계산
    return {
        "success": True,
        "stats": {
            "total_libraries": 150,
            "by_type": {
                "공공": 50,
                "작은": 80,
                "학교": 15,
                "장애인": 5
            },
            "by_district": {
                "강남구": 10,
                "서초구": 8,
                # ... 생략
            }
        }
    }
```

**체크리스트:**
- [ ] LibrarySearchRequest/Response 모델 정의
- [ ] `/search` 엔드포인트 구현
- [ ] `/libraries/{id}` 엔드포인트 구현
- [ ] `/districts` 엔드포인트 구현
- [ ] Dependency Injection 설정

---

### Task 5.2: Chat API 구현 (1.5h)

**파일 수정:**
```python
# fastapi_server/api/v1/chat.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid

router = APIRouter()

# Request/Response 모델
class ChatMessageRequest(BaseModel):
    session_id: Optional[str] = None
    message: str = Field(..., min_length=1)
    location: Optional[List[float]] = None  # [lat, lon]
    chat_history: Optional[List[Dict[str, str]]] = Field(default_factory=list)

class ChatMessageResponse(BaseModel):
    success: bool
    session_id: str
    response: str
    follow_up_questions: List[str] = Field(default_factory=list)
    action_buttons: List[Dict[str, str]] = Field(default_factory=list)
    related_libraries: List[Dict[str, Any]] = Field(default_factory=list)
    metadata: Optional[Dict[str, Any]] = None

class SessionCreateRequest(BaseModel):
    user_id: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class SessionCreateResponse(BaseModel):
    success: bool
    session_id: str


# Dependency: Workflow
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.agents.library_agents import (
    LibraryQueryAnalyzer,
    LibraryRetriever,
    LibraryContentProcessor,
    LibraryResponseGenerator
)
from fastapi_server.core.workflow.library_workflow import LibraryWorkflowBuilder

_workflow = None

async def get_workflow():
    """Workflow 의존성"""
    global _workflow

    if _workflow is None:
        # Vector Store 로드
        vector_store = LibraryVectorStore()
        vector_store.load("data/vector_db/libraries")

        # RAG Service
        rag_service = LibraryRAGService(vector_store)

        # Agents
        query_analyzer = LibraryQueryAnalyzer()
        retriever = LibraryRetriever(rag_service)
        processor = LibraryContentProcessor()
        generator = LibraryResponseGenerator()

        # 초기화
        await query_analyzer.initialize({})
        await retriever.initialize({})
        await processor.initialize({})
        await generator.initialize({})

        # Workflow 생성
        builder = LibraryWorkflowBuilder(
            query_analyzer,
            retriever,
            processor,
            generator
        )

        _workflow = builder.create_workflow()

    return _workflow


# API 엔드포인트
@router.post("/session", response_model=SessionCreateResponse)
async def create_session(request: SessionCreateRequest):
    """새 채팅 세션 생성"""
    session_id = str(uuid.uuid4())

    # TODO: 세션 DB에 저장

    return SessionCreateResponse(
        success=True,
        session_id=session_id
    )


@router.post("/message", response_model=ChatMessageResponse)
async def send_message(
    request: ChatMessageRequest,
    workflow = Depends(get_workflow)
):
    """챗봇 메시지 전송"""
    try:
        # 세션 ID 생성 (없으면)
        session_id = request.session_id or str(uuid.uuid4())

        # 초기 상태 구성
        initial_state = {
            "session_id": session_id,
            "user_query": request.message,
            "current_step": "query_analysis",
            "context": {
                "user_location": request.location if request.location else None
            },
            "chat_history": request.chat_history or []
        }

        # Workflow 실행
        final_state = await workflow.ainvoke(initial_state)

        # 응답 구성
        if final_state["current_step"] == "completed":
            # 관련 도서관 정보 추출
            related_libraries = []
            for result in final_state.get("search_results", [])[:3]:
                related_libraries.append({
                    "id": result.get("id"),
                    "name": result.get("title"),
                    "snippet": result.get("content", "")[:100]
                })

            return ChatMessageResponse(
                success=True,
                session_id=session_id,
                response=final_state["final_response"],
                follow_up_questions=final_state.get("follow_up_questions", []),
                action_buttons=[
                    {"label": "도서관 찾기", "action": "search_libraries"},
                    {"label": "프로그램 보기", "action": "view_programs"}
                ],
                related_libraries=related_libraries,
                metadata={
                    "confidence_score": final_state.get("confidence_score"),
                    "search_results_count": len(final_state.get("search_results", []))
                }
            )

        else:
            # 에러 처리
            error_msg = final_state.get("error_message", "처리 중 오류가 발생했습니다")

            return ChatMessageResponse(
                success=False,
                session_id=session_id,
                response=f"죄송합니다. {error_msg}",
                follow_up_questions=[
                    "다시 질문하기",
                    "도서관 목록 보기"
                ]
            )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )


@router.get("/history/{session_id}")
async def get_chat_history(session_id: str):
    """채팅 기록 조회"""
    # TODO: 세션 DB에서 조회

    return {
        "success": True,
        "session_id": session_id,
        "messages": []
    }


@router.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """세션 삭제"""
    # TODO: 세션 DB에서 삭제

    return {
        "success": True,
        "message": "Session deleted"
    }
```

**체크리스트:**
- [ ] ChatMessageRequest/Response 모델
- [ ] `/message` 엔드포인트 (Workflow 연동)
- [ ] `/session` 엔드포인트
- [ ] `/history` 엔드포인트
- [ ] Workflow Dependency 설정

---

### Task 5.3: Health & Program API 구현 (1h)

**파일 생성:**
```python
# fastapi_server/api/v1/program.py
from fastapi import APIRouter, Query
from typing import List, Optional

router = APIRouter()

@router.get("/programs")
async def search_programs(
    query: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    age_group: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=100)
):
    """강좌/프로그램 검색"""

    # TODO: 실제 구현 (Vector DB 또는 직접 검색)

    programs = [
        {
            "id": "PROG_001",
            "title": "어린이 코딩 교실",
            "library_name": "강남도서관",
            "category": "IT",
            "target_audience": "어린이",
            "schedule": "매주 토요일 14:00",
            "registration_status": "모집중"
        }
    ]

    return {
        "success": True,
        "programs": programs,
        "total": len(programs)
    }


@router.get("/programs/{program_id}")
async def get_program_detail(program_id: str):
    """프로그램 상세 정보"""

    program = {
        "id": program_id,
        "title": "어린이 코딩 교실",
        "description": "스크래치를 활용한 코딩 입문",
        "library_name": "강남도서관",
        "instructor": "김코딩",
        "schedule": "매주 토요일 14:00-16:00",
        "duration": "8주",
        "capacity": 20,
        "current_enrollment": 15,
        "registration_deadline": "2025-10-20",
        "fee": "무료"
    }

    return {
        "success": True,
        "program": program
    }


# fastapi_server/api/v1/book.py
from fastapi import APIRouter, Query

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
```

**Health API 수정:**
```python
# fastapi_server/api/v1/health.py
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check():
    """헬스체크"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Seoul Library Concierge",
        "version": "0.1.0"
    }

@router.get("/readiness")
async def readiness_check():
    """준비 상태 확인"""

    # Vector DB 로드 확인
    vector_db_ready = True  # TODO: 실제 확인

    # Agent 초기화 확인
    agents_ready = True  # TODO: 실제 확인

    ready = vector_db_ready and agents_ready

    return {
        "ready": ready,
        "checks": {
            "vector_db": vector_db_ready,
            "agents": agents_ready
        }
    }
```

**체크리스트:**
- [ ] Program API 구현
- [ ] Book API 구현
- [ ] Health/Readiness 체크

---

### Task 5.4: API 라우터 통합 및 메인 앱 설정 (1h)

**파일 수정:**
```python
# fastapi_server/api/v1/router.py
from fastapi import APIRouter

from fastapi_server.api.v1 import health, library, chat, program, book

api_router = APIRouter()

# 하위 라우터 등록
api_router.include_router(health.router, tags=["health"])
api_router.include_router(library.router, prefix="/library", tags=["library"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(program.router, prefix="/program", tags=["program"])
api_router.include_router(book.router, prefix="/book", tags=["book"])
```

**메인 앱 수정:**
```python
# fastapi_server/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from fastapi_server.core.config import get_settings
from fastapi_server.api.v1.router import api_router

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """애플리케이션 생명주기"""
    # 시작 시
    print("🚀 Seoul Library Concierge 시작")

    # Vector DB 로드 (백그라운드에서)
    # TODO: 초기화 로직

    yield

    # 종료 시
    print("🛑 Seoul Library Concierge 종료")


def create_app() -> FastAPI:
    """FastAPI 앱 생성"""

    app = FastAPI(
        title="우리동네 도서관 컨시어지 API",
        description="서울시민을 위한 AI 기반 도서관 검색 및 상담 서비스",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan
    )

    # CORS 설정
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

    # API 라우터 등록
    app.include_router(api_router, prefix="/api/v1")

    return app


app = create_app()


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "우리동네 도서관 컨시어지 API",
        "version": "0.1.0",
        "docs": "/docs",
        "health": "/api/v1/health"
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
```

**실행 테스트:**
```bash
cd fastapi_server
python main.py
```

**브라우저에서 확인:**
- http://localhost:8000/docs
- http://localhost:8000/api/v1/health

**체크리스트:**
- [ ] API 라우터 통합
- [ ] CORS 설정
- [ ] Lifespan 이벤트
- [ ] 서버 실행 성공
- [ ] Swagger UI 접근 가능

---

### ✅ Task 5.5: Day 5 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day5.py
import streamlit as st
import httpx
from pathlib import Path

st.set_page_config(page_title="Day 5 점검", page_icon="✅", layout="wide")
st.title("✅ Day 5: FastAPI 백엔드 API 점검")

# 서버 URL
SERVER_URL = "http://localhost:8000"

# 1. 서버 실행 확인
st.header("1️⃣ 서버 실행 확인")

if st.button("🔍 서버 상태 확인", type="primary"):
    try:
        response = httpx.get(f"{SERVER_URL}/api/v1/health", timeout=5.0)
        data = response.json()

        if response.status_code == 200:
            st.success(f"✅ 서버 실행 중: {data.get('status')}")
            st.json(data)
        else:
            st.error(f"❌ 서버 응답 오류: {response.status_code}")

    except Exception as e:
        st.error(f"❌ 서버 연결 실패: {e}")
        st.info("""
        서버를 먼저 실행하세요:
        ```bash
        cd fastapi_server
        python main.py
        ```
        """)

# 2. Library API 테스트
st.header("2️⃣ Library API 테스트")

with st.expander("📚 도서관 검색 API"):
    search_query = st.text_input("검색어", value="강남구 도서관", key="lib_search")

    col1, col2 = st.columns(2)
    with col1:
        lat = st.number_input("위도", value=37.4979, format="%.4f", key="lib_lat")
    with col2:
        lon = st.number_input("경도", value=127.0276, format="%.4f", key="lib_lon")

    if st.button("검색", key="lib_search_btn"):
        try:
            payload = {
                "query": search_query,
                "latitude": lat,
                "longitude": lon,
                "max_distance_km": 3.0,
                "limit": 5
            }

            response = httpx.post(
                f"{SERVER_URL}/api/v1/library/search",
                json=payload,
                timeout=10.0
            )

            data = response.json()

            if data["success"]:
                st.success(f"✅ {data['total']}개 결과")

                for lib in data["libraries"]:
                    with st.container():
                        st.markdown(f"**{lib['name']}**")
                        st.caption(f"거리: {lib.get('distance_km', 'N/A')}km")
                        st.divider()
            else:
                st.error("❌ 검색 실패")

        except Exception as e:
            st.error(f"❌ API 호출 실패: {e}")

# 3. Chat API 테스트
st.header("3️⃣ Chat API 테스트")

with st.expander("💬 챗봇 메시지 API"):
    chat_message = st.text_area(
        "메시지",
        value="아이랑 주말에 갈만한 도서관 추천해줘",
        height=100
    )

    if st.button("전송", key="chat_send_btn"):
        try:
            payload = {
                "message": chat_message,
                "location": [37.4979, 127.0276]
            }

            with st.spinner("AI가 응답을 생성하는 중..."):
                response = httpx.post(
                    f"{SERVER_URL}/api/v1/chat/message",
                    json=payload,
                    timeout=30.0  # 챗봇은 시간이 오래 걸림
                )

            data = response.json()

            if data["success"]:
                st.success("✅ 응답 생성 완료")

                # 응답 표시
                st.markdown("### 🤖 AI 응답")
                st.markdown(data["response"])

                # 후속 질문
                if data.get("follow_up_questions"):
                    st.markdown("### 💡 후속 질문")
                    for q in data["follow_up_questions"]:
                        st.write(f"- {q}")

                # 관련 도서관
                if data.get("related_libraries"):
                    st.markdown("### 📚 관련 도서관")
                    for lib in data["related_libraries"]:
                        st.write(f"- {lib['name']}")

                # 메타데이터
                with st.expander("상세 정보"):
                    st.json(data.get("metadata", {}))

            else:
                st.error("❌ 챗봇 응답 생성 실패")

        except httpx.ReadTimeout:
            st.error("❌ 타임아웃: 응답 시간이 너무 오래 걸립니다")
        except Exception as e:
            st.error(f"❌ API 호출 실패: {e}")

# 4. Program API 테스트
st.header("4️⃣ Program API 테스트")

if st.button("🎓 강좌 목록 조회"):
    try:
        response = httpx.get(
            f"{SERVER_URL}/api/v1/program/programs",
            params={"limit": 10},
            timeout=5.0
        )

        data = response.json()

        if data["success"]:
            st.success(f"✅ {data['total']}개 프로그램")

            for prog in data["programs"]:
                st.write(f"**{prog['title']}** - {prog['library_name']}")
        else:
            st.warning("프로그램 데이터 없음")

    except Exception as e:
        st.error(f"❌ API 호출 실패: {e}")

# 5. Book API 테스트
st.header("5️⃣ Book API 테스트")

if st.button("📖 인기 도서 조회"):
    try:
        response = httpx.get(
            f"{SERVER_URL}/api/v1/book/popular",
            params={"limit": 10},
            timeout=5.0
        )

        data = response.json()

        if data["success"]:
            st.success(f"✅ {data['total']}개 도서")

            for book in data["books"]:
                st.write(f"{book['rank']}. **{book['title']}** - {book['author']}")
        else:
            st.warning("도서 데이터 없음")

    except Exception as e:
        st.error(f"❌ API 호출 실패: {e}")

# 6. Swagger UI 링크
st.header("6️⃣ API 문서")

st.markdown(f"""
**Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)

**ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
""")

# 7. 체크리스트
st.header("7️⃣ Day 5 완료 체크리스트")

checklist = [
    "FastAPI 서버 실행 성공",
    "Health API 동작",
    "Library Search API 구현",
    "Chat Message API 구현 (Workflow 연동)",
    "Program API 구현",
    "Book API 구현",
    "CORS 설정 완료",
    "Swagger UI 접근 가능",
    "모든 API 테스트 통과"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 5 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 5 완료!

    **완료 항목:**
    - FastAPI 백엔드 API 구현
    - 10개 이상 API 엔드포인트
    - Workflow 연동 (Chat API)
    - API 문서 자동 생성

    **다음 단계:**
    Day 6 - Streamlit UI 개발
    """)
```

**실행:**
```bash
# Terminal 1: 서버 실행
cd fastapi_server
python main.py

# Terminal 2: 점검 앱 실행
streamlit run streamlit_checks/check_day5.py
```

**체크리스트:**
- [ ] 서버 실행 확인
- [ ] Library API 테스트 통과
- [ ] Chat API 테스트 통과 (AI 응답 생성)
- [ ] Program/Book API 동작
- [ ] Swagger UI 접근 가능
- [ ] 모든 체크리스트 완료

---

## 🗓️ Day 6: Streamlit UI 개발

### Task 6.1: Streamlit 메인 화면 구현 (2h)

**파일 수정:**
```python
# streamlit_app/main.py
import streamlit as st
import httpx
from pathlib import Path

# 페이지 설정
st.set_page_config(
    page_title="우리동네 도서관 컨시어지",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API 클라이언트 설정
SERVER_URL = "http://localhost:8000"

# 세션 상태 초기화
if 'session_id' not in st.session_state:
    st.session_state.session_id = None

# 사이드바
with st.sidebar:
    st.title("📚 도서관 컨시어지")

    st.divider()

    # 메뉴
    page = st.radio(
        "메뉴",
        [
            "🏠 홈",
            "🗺️ 도서관 찾기",
            "📖 도서 검색",
            "🎓 강좌/행사",
            "💬 AI 챗봇"
        ],
        index=0
    )

    st.divider()

    # 위치 설정
    st.subheader("📍 내 위치")

    use_location = st.checkbox("위치 사용", value=False)

    if use_location:
        col1, col2 = st.columns(2)
        with col1:
            user_lat = st.number_input("위도", value=37.4979, format="%.4f", key="user_lat")
        with col2:
            user_lon = st.number_input("경도", value=127.0276, format="%.4f", key="user_lon")

        st.session_state.user_location = [user_lat, user_lon]
    else:
        st.session_state.user_location = None

    st.divider()

    # 통계
    st.caption("📊 서비스 통계")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("도서관", "150+")
    with col_b:
        st.metric("프로그램", "50+")

# 메인 영역
if page == "🏠 홈":
    st.title("📚 우리동네 도서관 컨시어지")

    st.markdown("""
    ### 도서관 찾기, 이제 물어보기만 하세요!

    서울시 모든 도서관 정보를 AI가 분석해서
    당신에게 딱 맞는 도서관, 책, 프로그램을 추천해드립니다.
    """)

    st.divider()

    # 빠른 검색
    st.subheader("💬 AI에게 물어보세요")

    col1, col2 = st.columns([4, 1])

    with col1:
        quick_query = st.text_input(
            "질문 입력",
            placeholder="예: 아이랑 주말에 갈만한 도서관 추천해줘",
            label_visibility="collapsed"
        )

    with col2:
        search_btn = st.button("🔍 검색", type="primary", use_container_width=True)

    if search_btn and quick_query:
        with st.spinner("AI가 검색 중..."):
            try:
                payload = {
                    "message": quick_query,
                    "location": st.session_state.user_location
                }

                response = httpx.post(
                    f"{SERVER_URL}/api/v1/chat/message",
                    json=payload,
                    timeout=30.0
                )

                data = response.json()

                if data["success"]:
                    st.success("✅ 응답 생성 완료")
                    st.markdown(data["response"])

                    if data.get("follow_up_questions"):
                        st.markdown("**💡 이런 것도 물어보세요:**")
                        for q in data["follow_up_questions"]:
                            st.write(f"- {q}")
                else:
                    st.error("응답 생성 실패")

            except Exception as e:
                st.error(f"에러: {e}")

    st.divider()

    # 인기 기능
    st.subheader("🔥 인기 기능")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("**🗺️ 도서관 찾기**")
        st.write("내 주변 도서관을 지도에서 확인하세요")
        if st.button("바로가기", key="goto_search"):
            st.switch_page("pages/1_🗺️_도서관_찾기.py")

    with col2:
        st.info("**📖 인기 도서**")
        st.write("서울도서관 인기 대출 100선")
        if st.button("바로가기", key="goto_books"):
            st.switch_page("pages/2_📖_도서_검색.py")

    with col3:
        st.info("**🎓 강좌/행사**")
        st.write("다양한 프로그램에 참여하세요")
        if st.button("바로가기", key="goto_programs"):
            st.switch_page("pages/3_🎓_강좌_행사.py")

    st.divider()

    # 통계 대시보드
    st.subheader("📊 서울시 도서관 현황")

    try:
        response = httpx.get(f"{SERVER_URL}/api/v1/library/stats", timeout=5.0)
        stats = response.json().get("stats", {})

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("전체 도서관", f"{stats.get('total_libraries', 0)}개")
        with col2:
            st.metric("공공도서관", f"{stats.get('by_type', {}).get('공공', 0)}개")
        with col3:
            st.metric("작은도서관", f"{stats.get('by_type', {}).get('작은', 0)}개")
        with col4:
            st.metric("학교도서관", f"{stats.get('by_type', {}).get('학교', 0)}개")

    except:
        st.warning("통계 정보를 불러올 수 없습니다")

elif page == "💬 AI 챗봇":
    # AI 챗봇 페이지는 별도 파일로 구현
    st.switch_page("pages/4_💬_AI_챗봇.py")

# 기타 페이지들도 switch_page로 라우팅
```

**체크리스트:**
- [ ] 메인 화면 레이아웃
- [ ] 사이드바 메뉴
- [ ] 위치 설정 UI
- [ ] 빠른 검색 기능
- [ ] 통계 대시보드

---

### Task 6.2: 도서관 찾기 페이지 (1.5h)

**새 파일 생성:**
```python
# streamlit_app/pages/1_🗺️_도서관_찾기.py
import streamlit as st
import httpx
import folium
from streamlit_folium import folium_static

st.set_page_config(page_title="도서관 찾기", page_icon="🗺️", layout="wide")

SERVER_URL = "http://localhost:8000"

st.title("🗺️ 도서관 찾기")

# 검색 필터
with st.expander("🔍 검색 필터", expanded=True):
    col1, col2, col3 = st.columns(3)

    with col1:
        library_types = st.multiselect(
            "도서관 종류",
            ["공공", "작은", "학교", "장애인", "스마트"],
            default=["공공", "작은"]
        )

    with col2:
        # 자치구 목록 가져오기
        try:
            response = httpx.get(f"{SERVER_URL}/api/v1/library/districts", timeout=5.0)
            districts = ["전체"] + response.json().get("districts", [])
        except:
            districts = ["전체"]

        selected_district = st.selectbox("자치구", districts)

    with col3:
        max_distance = st.slider(
            "최대 거리 (km)",
            min_value=0.5,
            max_value=10.0,
            value=3.0,
            step=0.5
        )

    # 추가 필터
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        has_parking = st.checkbox("주차 가능")
    with col_b:
        has_children = st.checkbox("어린이 시설")
    with col_c:
        open_weekend = st.checkbox("주말 운영")

# 검색어
search_query = st.text_input(
    "검색어 입력",
    placeholder="예: 조용한 도서관, 스터디룸 있는 곳"
)

# 검색 버튼
if st.button("🔍 검색", type="primary"):

    if not search_query:
        st.warning("검색어를 입력하세요")
    else:
        with st.spinner("검색 중..."):
            try:
                # API 호출
                payload = {
                    "query": search_query,
                    "latitude": st.session_state.get("user_location", [None, None])[0],
                    "longitude": st.session_state.get("user_location", [None, None])[1],
                    "max_distance_km": max_distance,
                    "limit": 20
                }

                response = httpx.post(
                    f"{SERVER_URL}/api/v1/library/search",
                    json=payload,
                    timeout=10.0
                )

                data = response.json()

                if data["success"] and data["total"] > 0:
                    st.success(f"✅ {data['total']}개의 도서관을 찾았습니다")

                    libraries = data["libraries"]

                    # 지도 표시
                    if st.session_state.get("user_location"):
                        user_loc = st.session_state.user_location

                        m = folium.Map(location=user_loc, zoom_start=13)

                        # 사용자 위치
                        folium.Marker(
                            location=user_loc,
                            popup="내 위치",
                            tooltip="내 위치",
                            icon=folium.Icon(color="red", icon="home", prefix="fa")
                        ).add_to(m)

                        # 도서관 마커
                        for lib in libraries:
                            location = lib.get("metadata", {}).get("location")
                            if location and None not in location:
                                folium.Marker(
                                    location=location,
                                    popup=f"{lib['name']}<br>{lib.get('distance_km', '')}km",
                                    tooltip=lib['name'],
                                    icon=folium.Icon(color="blue", icon="book", prefix="fa")
                                ).add_to(m)

                        folium_static(m, width=1200, height=500)

                    st.divider()

                    # 도서관 리스트
                    for idx, lib in enumerate(libraries, 1):
                        with st.container():
                            col1, col2 = st.columns([3, 1])

                            with col1:
                                st.markdown(f"### {idx}. {lib['name']}")
                                metadata = lib.get("metadata", {})

                                st.write(f"**종류:** {metadata.get('library_type', 'N/A')}")
                                st.write(f"**자치구:** {metadata.get('district', 'N/A')}")

                                if lib.get("distance_km"):
                                    st.write(f"**거리:** {lib['distance_km']:.2f}km")

                            with col2:
                                if st.button("상세보기", key=f"detail_{lib['id']}"):
                                    st.info("상세 페이지 준비 중")

                            st.divider()

                else:
                    st.warning("검색 결과가 없습니다")

            except Exception as e:
                st.error(f"검색 실패: {e}")
```

**체크리스트:**
- [ ] 검색 필터 UI
- [ ] 지도 표시 (Folium)
- [ ] 도서관 리스트 렌더링
- [ ] API 연동

---

### Task 6.3: AI 챗봇 페이지 (1.5h)

**새 파일 생성:**
```python
# streamlit_app/pages/4_💬_AI_챗봇.py
import streamlit as st
import httpx
from datetime import datetime

st.set_page_config(page_title="AI 챗봇", page_icon="💬", layout="wide")

SERVER_URL = "http://localhost:8000"

st.title("💬 AI 도서관 친구")
st.caption("도서관에 대해 무엇이든 물어보세요!")

# 세션 초기화
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = None

# 채팅 기록 표시
chat_container = st.container()

with chat_container:
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

            # AI 응답에 후속 질문 표시
            if msg["role"] == "assistant" and msg.get("follow_ups"):
                with st.expander("💡 이런 것도 물어보세요"):
                    for q in msg["follow_ups"]:
                        if st.button(q, key=f"followup_{hash(q)}_{msg.get('timestamp')}"):
                            # 후속 질문 클릭 시 입력창에 자동 입력
                            st.session_state.follow_up_clicked = q

# 입력창
user_input = st.chat_input("도서관에 대해 무엇이든 물어보세요...")

# 후속 질문 클릭 처리
if "follow_up_clicked" in st.session_state:
    user_input = st.session_state.follow_up_clicked
    del st.session_state.follow_up_clicked

if user_input:
    # 사용자 메시지 추가
    timestamp = datetime.now().isoformat()
    st.session_state.chat_messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": timestamp
    })

    # 화면에 즉시 표시
    with chat_container:
        with st.chat_message("user"):
            st.markdown(user_input)

    # AI 응답 생성
    with chat_container:
        with st.chat_message("assistant"):
            with st.spinner("생각 중..."):
                try:
                    payload = {
                        "message": user_input,
                        "session_id": st.session_state.session_id,
                        "location": st.session_state.get("user_location"),
                        "chat_history": [
                            {"role": msg["role"], "content": msg["content"]}
                            for msg in st.session_state.chat_messages[:-1]  # 마지막 메시지 제외
                        ]
                    }

                    response = httpx.post(
                        f"{SERVER_URL}/api/v1/chat/message",
                        json=payload,
                        timeout=30.0
                    )

                    data = response.json()

                    if data["success"]:
                        # 세션 ID 저장
                        st.session_state.session_id = data["session_id"]

                        # AI 응답 표시
                        st.markdown(data["response"])

                        # 후속 질문 저장
                        follow_ups = data.get("follow_up_questions", [])

                        if follow_ups:
                            with st.expander("💡 이런 것도 물어보세요"):
                                for q in follow_ups:
                                    st.button(q, key=f"followup_{hash(q)}_{datetime.now().timestamp()}")

                        # 메시지 기록에 추가
                        st.session_state.chat_messages.append({
                            "role": "assistant",
                            "content": data["response"],
                            "follow_ups": follow_ups,
                            "timestamp": datetime.now().isoformat()
                        })

                    else:
                        error_msg = "죄송합니다. 응답을 생성하지 못했습니다."
                        st.error(error_msg)

                        st.session_state.chat_messages.append({
                            "role": "assistant",
                            "content": error_msg,
                            "timestamp": datetime.now().isoformat()
                        })

                except Exception as e:
                    error_msg = f"에러가 발생했습니다: {str(e)}"
                    st.error(error_msg)

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": error_msg,
                        "timestamp": datetime.now().isoformat()
                    })

    # 화면 새로고침
    st.rerun()

# 사이드바: 대화 초기화
with st.sidebar:
    if st.button("🔄 대화 초기화"):
        st.session_state.chat_messages = []
        st.session_state.session_id = None
        st.rerun()

    # 예시 질문
    st.subheader("💡 예시 질문")

    example_questions = [
        "강남구 도서관 추천해줘",
        "아이랑 갈만한 도서관",
        "주차 가능한 도서관",
        "주말에 운영하는 곳",
        "프로그래밍 배울 수 있는 강좌",
        "인기 도서 알려줘"
    ]

    for q in example_questions:
        if st.button(q, key=f"example_{hash(q)}", use_container_width=True):
            st.session_state.follow_up_clicked = q
            st.rerun()
```

**체크리스트:**
- [ ] 채팅 인터페이스 구현
- [ ] 메시지 히스토리 관리
- [ ] 후속 질문 버튼
- [ ] 세션 관리
- [ ] 예시 질문

---

### ✅ Task 6.4: Day 6 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day6.py
import streamlit as st

st.set_page_config(page_title="Day 6 점검", page_icon="✅", layout="wide")
st.title("✅ Day 6: Streamlit UI 점검")

# 1. 페이지 구조 확인
st.header("1️⃣ 페이지 구조 확인")

pages = {
    "main.py": "메인 화면",
    "pages/1_🗺️_도서관_찾기.py": "도서관 찾기",
    "pages/2_📖_도서_검색.py": "도서 검색",
    "pages/3_🎓_강좌_행사.py": "강좌/행사",
    "pages/4_💬_AI_챗봇.py": "AI 챗봇"
}

from pathlib import Path

project_root = Path(__file__).parent.parent / "streamlit_app"

for file_path, name in pages.items():
    full_path = project_root / file_path
    if full_path.exists():
        st.success(f"✅ {name}: {file_path}")
    else:
        st.error(f"❌ {name} 없음: {file_path}")

# 2. 컴포넌트 확인
st.header("2️⃣ UI 컴포넌트 확인")

st.info("""
다음 화면들을 직접 확인하세요:

1. **메인 화면** (`main.py`)
   - [ ] 사이드바 메뉴
   - [ ] 위치 설정 UI
   - [ ] 빠른 검색
   - [ ] 통계 대시보드

2. **도서관 찾기** (`pages/1_🗺️_도서관_찾기.py`)
   - [ ] 검색 필터
   - [ ] 지도 표시 (Folium)
   - [ ] 도서관 리스트

3. **AI 챗봇** (`pages/4_💬_AI_챗봇.py`)
   - [ ] 채팅 인터페이스
   - [ ] 메시지 히스토리
   - [ ] 후속 질문 버튼
""")

# 3. 실행 방법
st.header("3️⃣ 실행 방법")

st.code("""
# Streamlit 앱 실행
streamlit run streamlit_app/main.py
""", language="bash")

st.info("브라우저에서 http://localhost:8501 접속")

# 4. 체크리스트
st.header("4️⃣ Day 6 완료 체크리스트")

checklist = [
    "main.py 메인 화면 구현",
    "사이드바 메뉴 구현",
    "위치 설정 UI",
    "도서관 찾기 페이지",
    "Folium 지도 통합",
    "AI 챗봇 페이지",
    "채팅 인터페이스",
    "후속 질문 기능",
    "API 연동 완료",
    "모든 페이지 동작 확인"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 6 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 6 완료!

    **완료 항목:**
    - Streamlit UI 5개 페이지 구현
    - 지도 기반 도서관 검색
    - AI 챗봇 인터페이스
    - API 통합

    **다음 단계:**
    Day 7 - 통합 테스트, 배포 준비, 문서화
    """)
```

**실행:**
```bash
streamlit run streamlit_checks/check_day6.py
```

**체크리스트:**
- [ ] 모든 페이지 파일 존재
- [ ] 메인 화면 동작
- [ ] 도서관 찾기 동작 (지도 포함)
- [ ] AI 챗봇 동작
- [ ] API 연동 성공
- [ ] 모든 체크리스트 완료

---

## 🗓️ Day 7: 통합 테스트, 배포 준비, 문서화

### Task 7.1: E2E 테스트 시나리오 (2h)

**테스트 스크립트 생성:**
```python
# tests/e2e/test_full_workflow.py
import pytest
import asyncio
import httpx

SERVER_URL = "http://localhost:8000"

@pytest.mark.e2e
@pytest.mark.asyncio
async def test_scenario_library_search_to_chat():
    """시나리오: 도서관 검색 → 챗봇 질문"""

    # 1. 도서관 검색
    search_payload = {
        "query": "강남구 어린이 도서관",
        "latitude": 37.4979,
        "longitude": 127.0276,
        "max_distance_km": 3.0,
        "limit": 5
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{SERVER_URL}/api/v1/library/search",
            json=search_payload,
            timeout=10.0
        )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert data["total"] > 0

    print(f"✅ Step 1: 도서관 검색 - {data['total']}개 발견")

    # 2. 챗봇 질문
    chat_payload = {
        "message": "첫 번째 도서관의 프로그램 알려줘",
        "location": [37.4979, 127.0276]
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{SERVER_URL}/api/v1/chat/message",
            json=chat_payload,
            timeout=30.0
        )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert len(data["response"]) > 0

    print(f"✅ Step 2: 챗봇 응답 생성")
    print(f"   응답 길이: {len(data['response'])} 자")


@pytest.mark.e2e
def test_scenario_full_user_journey():
    """시나리오: 전체 사용자 여정"""

    # 1. 서버 헬스체크
    response = httpx.get(f"{SERVER_URL}/api/v1/health", timeout=5.0)
    assert response.status_code == 200
    print("✅ Step 1: 서버 정상")

    # 2. 자치구 목록 조회
    response = httpx.get(f"{SERVER_URL}/api/v1/library/districts", timeout=5.0)
    assert response.status_code == 200
    districts = response.json()["districts"]
    assert len(districts) == 25
    print(f"✅ Step 2: 자치구 목록 - {len(districts)}개")

    # 3. 인기 도서 조회
    response = httpx.get(f"{SERVER_URL}/api/v1/book/popular", timeout=5.0)
    assert response.status_code == 200
    print("✅ Step 3: 인기 도서 조회")

    # 4. 프로그램 검색
    response = httpx.get(
        f"{SERVER_URL}/api/v1/program/programs",
        params={"limit": 10},
        timeout=5.0
    )
    assert response.status_code == 200
    print("✅ Step 4: 프로그램 검색")

    print("\n🎉 전체 사용자 여정 테스트 통과!")


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_performance_benchmarks():
    """성능 벤치마크"""
    import time

    # 1. 검색 응답 시간
    start = time.time()

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{SERVER_URL}/api/v1/library/search",
            json={
                "query": "도서관",
                "latitude": 37.5,
                "longitude": 127.0,
                "limit": 10
            },
            timeout=10.0
        )

    search_time = time.time() - start

    assert response.status_code == 200
    assert search_time < 2.0, f"검색 시간 {search_time:.2f}초 (목표: <2초)"

    print(f"✅ 검색 응답 시간: {search_time:.2f}초")

    # 2. 챗봇 응답 시간
    start = time.time()

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{SERVER_URL}/api/v1/chat/message",
            json={"message": "강남구 도서관 추천해줘"},
            timeout=30.0
        )

    chat_time = time.time() - start

    assert response.status_code == 200
    assert chat_time < 10.0, f"챗봇 시간 {chat_time:.2f}초 (목표: <10초)"

    print(f"✅ 챗봇 응답 시간: {chat_time:.2f}초")
```

**실행:**
```bash
# 서버 먼저 실행
cd fastapi_server
python main.py &

# E2E 테스트 실행
pytest tests/e2e/ -v -s -m e2e
```

**체크리스트:**
- [ ] E2E 테스트 시나리오 작성
- [ ] 사용자 여정 테스트 통과
- [ ] 성능 벤치마크 통과
- [ ] 모든 API 통합 테스트 통과

---

### Task 7.2: Docker 배포 준비 (1.5h)

**Docker 파일 수정:**
```dockerfile
# Dockerfile.server
FROM python:3.10-slim

WORKDIR /app

# 의존성 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 소스 복사
COPY fastapi_server/ ./fastapi_server/
COPY data/ ./data/

# 환경변수
ENV PYTHONPATH=/app

# 포트 노출
EXPOSE 8000

# 실행
CMD ["uvicorn", "fastapi_server.main:app", "--host", "0.0.0.0", "--port", "8000"]


# Dockerfile.client
FROM python:3.10-slim

WORKDIR /app

# 의존성 설치
COPY requirements-client.txt .
RUN pip install --no-cache-dir -r requirements-client.txt

# 소스 복사
COPY streamlit_app/ ./streamlit_app/

# 포트 노출
EXPOSE 8501

# 실행
CMD ["streamlit", "run", "streamlit_app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**docker-compose.yml 수정:**
```yaml
version: '3.8'

services:
  fastapi:
    build:
      context: .
      dockerfile: Dockerfile.server
    container_name: library-concierge-api
    ports:
      - "8000:8000"
    environment:
      - AOAI_ENDPOINT=${AOAI_ENDPOINT}
      - AOAI_API_KEY=${AOAI_API_KEY}
      - AOAI_DEPLOY_GPT4O=${AOAI_DEPLOY_GPT4O}
      - AOAI_DEPLOY_GPT4O_MINI=${AOAI_DEPLOY_GPT4O_MINI}
      - AOAI_DEPLOY_EMBED_3_LARGE=${AOAI_DEPLOY_EMBED_3_LARGE}
      - SEOUL_API_KEY=${SEOUL_API_KEY}
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    restart: unless-stopped

  streamlit:
    build:
      context: .
      dockerfile: Dockerfile.client
    container_name: library-concierge-ui
    ports:
      - "8501:8501"
    environment:
      - SERVER_URL=http://fastapi:8000
    depends_on:
      - fastapi
    restart: unless-stopped
```

**실행 테스트:**
```bash
# Docker Compose 빌드 및 실행
docker-compose up --build

# 테스트
curl http://localhost:8000/api/v1/health
open http://localhost:8501
```

**체크리스트:**
- [ ] Dockerfile 작성
- [ ] docker-compose.yml 설정
- [ ] Docker 빌드 성공
- [ ] 컨테이너 실행 성공
- [ ] API/UI 접근 확인

---

### Task 7.3: 문서 최종 업데이트 (1.5h)

**README.md 업데이트:**
```markdown
# 우리동네 도서관 컨시어지 📚

서울시민을 위한 AI 기반 도서관 정보 통합 서비스

## 빠른 시작

### Docker로 실행 (권장)

\`\`\`bash
# 1. 환경변수 설정
cp .env.example .env
# .env 파일 편집 (Azure OpenAI, Seoul API 키 입력)

# 2. Docker Compose 실행
docker-compose up --build

# 3. 브라우저 접속
# - UI: http://localhost:8501
# - API: http://localhost:8000/docs
\`\`\`

### 로컬 개발 환경

\`\`\`bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate

# 의존성 설치
pip install -r requirements.txt
pip install -r requirements-client.txt

# Vector DB 구축
python scripts/collect_data.py
python scripts/process_data.py
python scripts/build_vector_db.py

# 서버 실행 (Terminal 1)
cd fastapi_server
python main.py

# 클라이언트 실행 (Terminal 2)
cd streamlit_app
streamlit run main.py
\`\`\`

## 주요 기능

- 🤖 **AI 챗봇**: 자연어로 도서관 정보 질의응답
- 🗺️ **위치 기반 검색**: 내 주변 도서관 찾기
- 📚 **도서 검색**: 인기 대출, 신간 도서 정보
- 🎓 **강좌/행사**: 도서관 프로그램 검색

## 기술 스택

- **AI/ML**: Azure OpenAI, LangChain, LangGraph, FAISS
- **Backend**: FastAPI, Pydantic
- **Frontend**: Streamlit, Folium
- **Data**: Seoul Open API (15개 API)

## 프로젝트 구조

[프로젝트 구조는 DETAILED_TASKS.md 참조]

## 개발 가이드

자세한 개발 가이드는 [CLAUDE.md](CLAUDE.md) 참조

## 라이선스

MIT License
```

**CLAUDE.md 업데이트:**
(Day 5-7 내용 추가)

**체크리스트:**
- [ ] README.md 업데이트
- [ ] CLAUDE.md 업데이트
- [ ] API 명세서 작성
- [ ] 배포 가이드 작성

---

### ✅ Task 7.4: 최종 점검 (1h)

**최종 점검 체크리스트:**

```markdown
## 🎯 1주일 개발 최종 체크리스트

### Day 1: 환경 설정 + API 연동
- [ ] Seoul Open API 15개 연동
- [ ] API 클라이언트 구현
- [ ] 테스트 성공

### Day 2: 데이터 수집 + 전처리
- [ ] 데이터 수집 자동화
- [ ] 전처리 파이프라인
- [ ] 3,000+ 문서 청크 생성

### Day 3: Vector DB + RAG
- [ ] FAISS Vector DB 구축
- [ ] RAG 하이브리드 검색
- [ ] 위치 기반 검색
- [ ] 평균 검색 시간 < 500ms

### Day 4: Multi-Agent 시스템
- [ ] 4개 Agent 구현
- [ ] LangGraph Workflow
- [ ] E2E 테스트 통과

### Day 5: FastAPI 백엔드
- [ ] 10+ API 엔드포인트
- [ ] Workflow 연동
- [ ] Swagger UI

### Day 6: Streamlit UI
- [ ] 5개 페이지 구현
- [ ] 지도 통합
- [ ] AI 챗봇 UI

### Day 7: 배포 + 문서
- [ ] Docker 배포
- [ ] E2E 테스트
- [ ] 문서화 완료

## 성능 목표 달성 여부
- [ ] 검색 응답 시간 < 2초
- [ ] 챗봇 응답 시간 < 5초
- [ ] 검색 정확도 > 85%

## 완료!
```

---

## 🎉 프로젝트 완료

7일간의 개발을 완료했습니다!

**최종 산출물:**
- ✅ Seoul Open API 15개 연동
- ✅ FAISS Vector DB (3,000+ 문서)
- ✅ Multi-Agent 시스템 (4개 Agent)
- ✅ FastAPI 백엔드 (10+ API)
- ✅ Streamlit UI (5개 페이지)
- ✅ Docker 배포 가능
- ✅ 완전한 문서화

**다음 단계 (Phase 2):**
- 개인화 및 추천 시스템
- 실시간 대출 연동
- 커뮤니티 기능
- 모바일 앱
