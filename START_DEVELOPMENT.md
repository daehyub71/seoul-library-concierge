# 🚀 서울 도서관 컨시어지 개발 시작 가이드

이 문서는 "우리동네 도서관 컨시어지" 프로젝트를 개발하기 위한 Claude Code 프롬프트입니다.

---

## 📌 프로젝트 개요

**프로젝트명:** 우리동네 도서관 컨시어지 (Seoul Library Concierge)
**개발 기간:** 7일 (Day 1-7)
**목표:** 서울시 도서관 Open API 15개를 통합하여 AI 기반 도서관 검색 서비스 구축

**핵심 기능:**
- 🗺️ 위치 기반 도서관 검색 (Haversine 거리 계산)
- 📖 도서 검색 및 추천
- 🎓 강좌/행사 정보 제공
- 💬 AI 챗봇 (Multi-Agent 시스템: LangChain + LangGraph)
- 🔍 RAG 기반 검색 (FAISS Vector DB + Azure OpenAI)

**기술 스택:**
- Backend: FastAPI + LangChain + LangGraph
- Frontend: Streamlit + Folium
- AI: Azure OpenAI (GPT-4o, text-embedding-3-large)
- Vector DB: FAISS
- Infrastructure: Docker

---

## 📂 현재 프로젝트 상태

### ✅ 완료된 작업
1. 프로젝트 디렉토리 구조 생성 완료
2. 문서 작성 완료
   - `docs/PROJECT_PLAN.md` - 전체 개발 계획서
   - `docs/DETAILED_TASKS.md` - Day 1-4 상세 Task
   - `docs/DETAILED_TASKS_DAY5_7.md` - Day 5-7 상세 Task
   - `CLAUDE.md` - 프로젝트 가이드 (한글)
   - `README.md` - 프로젝트 개요
3. 설정 파일 생성 완료
   - `.env.example`, `.gitignore`
   - `requirements.txt`, `requirements-client.txt`, `requirements-dev.txt`
   - `docker-compose.yml`, `Dockerfile.server`, `Dockerfile.client`
   - `pytest.ini`, `tests/conftest.py`
4. Git 저장소 초기화 및 커밋 완료

### ⏳ 진행해야 할 작업
- Day 1: 환경 설정 및 Seoul Open API 연동
- Day 2: 데이터 수집 및 전처리
- Day 3: Vector DB 구축 및 RAG 시스템
- Day 4: Multi-Agent 시스템 구현
- Day 5: FastAPI 백엔드 API 개발
- Day 6: Streamlit UI 개발
- Day 7: 테스트 및 배포

---

## 🎯 개발 시작 프롬프트

Claude에게 아래 프롬프트를 입력하여 개발을 시작하세요:

```
프로젝트: 서울 도서관 컨시어지 (Seoul Library Concierge)
위치: /Users/sunchulkim/src/seoul-library-concierge

[개발 요청]
docs/DETAILED_TASKS.md 문서를 참고하여 Day 1 개발을 시작해주세요.

Day 1 목표:
1. 환경 설정 (.env 파일 생성)
2. Seoul Open API 클라이언트 구현 (fastapi_server/services/seoul_api_client.py)
3. 설정 관리 (fastapi_server/core/config.py)
4. API 연결 테스트 스크립트 (scripts/test_seoul_api.py)
5. Day 1 점검 앱 (streamlit_checks/check_day1.py)

참고 문서:
- docs/DETAILED_TASKS.md (Day 1 상세 내용)
- CLAUDE.md (프로젝트 가이드)
- .env.example (환경 변수 템플릿)

작업 순서:
1. .env 파일 생성 (Azure OpenAI 및 Seoul API 설정)
2. fastapi_server/core/config.py 구현
3. fastapi_server/services/seoul_api_client.py 구현 (15개 API 메서드)
4. scripts/test_seoul_api.py 작성 (API 연결 테스트)
5. streamlit_checks/check_day1.py 작성 (Streamlit 점검 앱)
6. Day 1 완료 후 check_day1.py 실행하여 검증

주의사항:
- DETAILED_TASKS.md의 코드 예제를 참고하되, 실제 동작하는 코드로 작성
- 모든 비동기 함수는 async/await 사용
- Seoul Open API는 tenacity로 재시도 로직 구현
- 에러 처리 철저히 (try/except)
- 환경 변수 검증 (Pydantic Settings)

완료 후:
- streamlit run streamlit_checks/check_day1.py 실행하여 API 연결 확인
- 모든 15개 API 연결 성공 확인
- 다음 Day 2로 진행 여부 확인
```

---

## 📝 각 Day별 개발 프롬프트

### Day 2 프롬프트
```
Day 2 개발을 시작해주세요.

목표:
1. 데이터 수집 (scripts/collect_data.py)
2. 데이터 전처리 (fastapi_server/services/data_processor.py)
3. Day 2 점검 앱 (streamlit_checks/check_day2.py)

참고: docs/DETAILED_TASKS.md의 Day 2 섹션

작업:
1. scripts/collect_data.py - Seoul Open API 15개에서 데이터 수집
2. fastapi_server/services/data_collector.py - 병렬 데이터 수집 서비스
3. fastapi_server/services/data_processor.py - 데이터 정규화 및 전처리
4. streamlit_checks/check_day2.py - 수집된 데이터 점검

완료 조건:
- data/raw/*.json 파일 생성 확인
- data/processed/*.json 파일 생성 확인
- check_day2.py에서 데이터 통계 확인
```

### Day 3 프롬프트
```
Day 3 개발을 시작해주세요.

목표:
1. Vector DB 구축 (fastapi_server/services/vector_store.py)
2. RAG 서비스 구현 (fastapi_server/core/services/rag_service.py)
3. 지리 정보 유틸리티 (fastapi_server/utils/geo.py)
4. Day 3 점검 앱 (streamlit_checks/check_day3.py)

참고: docs/DETAILED_TASKS.md의 Day 3 섹션

작업:
1. fastapi_server/services/vector_store.py - FAISS Vector DB 관리
2. scripts/build_vector_db.py - Vector DB 구축 스크립트
3. fastapi_server/core/services/rag_service.py - 하이브리드 검색 (Vector + Keyword + RRF)
4. fastapi_server/utils/geo.py - Haversine 거리 계산
5. streamlit_checks/check_day3.py - Vector DB 및 검색 테스트

완료 조건:
- data/vector_db/index.faiss 파일 생성
- 검색 쿼리 테스트 성공
- 위치 기반 검색 테스트 성공
```

### Day 4 프롬프트
```
Day 4 개발을 시작해주세요.

목표:
1. Multi-Agent 시스템 구현
2. LangGraph 워크플로우 구축
3. Day 4 점검 앱

참고: docs/DETAILED_TASKS.md의 Day 4 섹션

작업:
1. fastapi_server/core/agents/interfaces.py - Agent 인터페이스 정의
2. fastapi_server/core/agents/base.py - BaseAgent 구현
3. fastapi_server/core/agents/library_agents.py - 4개 Agent 구현
   - LibraryQueryAnalyzer
   - LibraryRetriever
   - LibraryContentProcessor
   - LibraryResponseGenerator
4. fastapi_server/core/workflow/state.py - LangGraph State 정의
5. fastapi_server/core/workflow/library_workflow.py - 워크플로우 구현
6. streamlit_checks/check_day4.py - Agent 및 워크플로우 테스트

완료 조건:
- 4개 Agent 모두 동작 확인
- 전체 워크플로우 실행 성공
- check_day4.py에서 대화 시나리오 테스트 성공
```

### Day 5 프롬프트
```
Day 5 개발을 시작해주세요.

목표:
1. FastAPI 백엔드 API 개발
2. Day 5 점검 앱

참고: docs/DETAILED_TASKS_DAY5_7.md의 Day 5 섹션

작업:
1. fastapi_server/main.py - FastAPI 앱 초기화
2. fastapi_server/models/*.py - Pydantic 모델 정의
3. fastapi_server/api/v1/*.py - API 엔드포인트 구현
   - health.py - 헬스체크
   - library.py - 도서관 검색
   - book.py - 도서 검색
   - program.py - 강좌/행사 검색
   - chat.py - AI 챗봇
4. fastapi_server/api/v1/router.py - 라우터 통합
5. streamlit_checks/check_day5.py - API 엔드포인트 테스트

완료 조건:
- uvicorn main:app --reload 실행 성공
- http://localhost:8000/docs 접속 확인
- 모든 API 엔드포인트 테스트 성공
```

### Day 6 프롬프트
```
Day 6 개발을 시작해주세요.

목표:
1. Streamlit UI 개발
2. Day 6 점검 앱

참고: docs/DETAILED_TASKS_DAY5_7.md의 Day 6 섹션

작업:
1. streamlit_app/main.py - 메인 페이지 (홈)
2. streamlit_app/pages/*.py - 멀티페이지 구현
   - 1_🗺️_도서관_찾기.py - 지도 기반 검색
   - 2_📖_도서_검색.py - 도서 검색
   - 3_🎓_강좌_행사.py - 강좌/행사 정보
   - 4_💬_AI_챗봇.py - 챗봇 인터페이스
   - 9_🔧_관리자.py - 관리자 페이지
3. streamlit_app/components/*.py - 재사용 컴포넌트
4. streamlit_app/services/api_client.py - FastAPI 클라이언트
5. streamlit_checks/check_day6.py - UI 컴포넌트 점검

완료 조건:
- streamlit run streamlit_app/main.py 실행 성공
- 모든 페이지 정상 동작
- 지도 시각화 동작 확인
- 챗봇 대화 테스트 성공
```

### Day 7 프롬프트
```
Day 7 개발을 시작해주세요.

목표:
1. E2E 테스트 작성
2. Docker 배포
3. 최종 점검

참고: docs/DETAILED_TASKS_DAY5_7.md의 Day 7 섹션

작업:
1. tests/unit/*.py - 단위 테스트
2. tests/integration/*.py - 통합 테스트
3. tests/e2e/*.py - E2E 테스트
4. Docker 이미지 빌드 및 테스트
5. 최종 문서화

완료 조건:
- pytest 전체 테스트 통과
- docker-compose up 성공
- README.md 최종 업데이트
- 프로젝트 완성!
```

---

## 🔑 필수 환경 변수

개발 시작 전 `.env` 파일에 다음 값을 설정하세요:

```bash
# Azure OpenAI (필수)
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_GPT4O=gpt-4o
AZURE_OPENAI_DEPLOYMENT_GPT4O_MINI=gpt-4o-mini
AZURE_OPENAI_DEPLOYMENT_EMBEDDING=text-embedding-3-large

# Seoul Open API (필수)
SEOUL_API_KEY=your_seoul_api_key
SEOUL_API_BASE_URL=http://openapi.seoul.go.kr:8088
```

Seoul Open API 키 발급: http://data.seoul.go.kr

---

## 📊 개발 진행 체크리스트

### Day 1: 환경 설정 및 API 연동
- [ ] `.env` 파일 생성
- [ ] `fastapi_server/core/config.py` 구현
- [ ] `fastapi_server/services/seoul_api_client.py` 구현
- [ ] `scripts/test_seoul_api.py` 작성
- [ ] `streamlit_checks/check_day1.py` 작성
- [ ] 15개 API 연결 테스트 성공

### Day 2: 데이터 수집 및 전처리
- [ ] `scripts/collect_data.py` 구현
- [ ] `fastapi_server/services/data_collector.py` 구현
- [ ] `fastapi_server/services/data_processor.py` 구현
- [ ] `streamlit_checks/check_day2.py` 작성
- [ ] `data/raw/` 및 `data/processed/` 데이터 생성

### Day 3: Vector DB 및 RAG
- [ ] `fastapi_server/services/vector_store.py` 구현
- [ ] `scripts/build_vector_db.py` 작성
- [ ] `fastapi_server/core/services/rag_service.py` 구현
- [ ] `fastapi_server/utils/geo.py` 구현
- [ ] `streamlit_checks/check_day3.py` 작성
- [ ] FAISS Vector DB 구축 및 검색 테스트

### Day 4: Multi-Agent 시스템
- [ ] `fastapi_server/core/agents/interfaces.py` 구현
- [ ] `fastapi_server/core/agents/base.py` 구현
- [ ] `fastapi_server/core/agents/library_agents.py` 구현 (4개 Agent)
- [ ] `fastapi_server/core/workflow/state.py` 구현
- [ ] `fastapi_server/core/workflow/library_workflow.py` 구현
- [ ] `streamlit_checks/check_day4.py` 작성
- [ ] LangGraph 워크플로우 테스트 성공

### Day 5: FastAPI 백엔드
- [ ] `fastapi_server/main.py` 구현
- [ ] `fastapi_server/models/` 모델 정의
- [ ] `fastapi_server/api/v1/` 엔드포인트 구현
- [ ] `streamlit_checks/check_day5.py` 작성
- [ ] API 서버 실행 및 엔드포인트 테스트

### Day 6: Streamlit UI
- [ ] `streamlit_app/main.py` 구현
- [ ] `streamlit_app/pages/` 5개 페이지 구현
- [ ] `streamlit_app/components/` 컴포넌트 구현
- [ ] `streamlit_app/services/api_client.py` 구현
- [ ] `streamlit_checks/check_day6.py` 작성
- [ ] Streamlit 앱 실행 및 UI 테스트

### Day 7: 테스트 및 배포
- [ ] `tests/unit/` 단위 테스트 작성
- [ ] `tests/integration/` 통합 테스트 작성
- [ ] `tests/e2e/` E2E 테스트 작성
- [ ] Docker 이미지 빌드 및 배포 테스트
- [ ] 최종 문서화 및 README 업데이트
- [ ] 프로젝트 완성 🎉

---

## 💡 개발 팁

1. **단계별 점검**: 각 Day 완료 후 반드시 `streamlit_checks/check_day*.py`를 실행하여 검증
2. **문서 참고**: 막히면 `docs/DETAILED_TASKS.md` 및 `CLAUDE.md` 참고
3. **코드 예제**: DETAILED_TASKS.md에 모든 코드 예제가 있음
4. **오류 처리**: 모든 외부 API 호출은 try/except로 처리
5. **비동기 처리**: Seoul API 호출은 asyncio.gather()로 병렬 처리
6. **테스트 우선**: 기능 구현 후 바로 테스트 작성

---

## 🚀 개발 시작!

준비가 되었다면 위의 "Day 1 프롬프트"를 Claude에게 입력하여 개발을 시작하세요!

```bash
# 개발 시작 전 확인
cd /Users/sunchulkim/src/seoul-library-concierge
ls -la  # 프로젝트 구조 확인

# Day 1 시작!
# Claude에게 "Day 1 프롬프트" 입력
```

Good luck! 🍀
