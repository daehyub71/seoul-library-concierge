# 🏛️ 서울 도서관 컨시어지 (Seoul Library Concierge)

서울시 도서관 정보를 통합하여 시민들에게 AI 기반 도서관 검색 서비스를 제공하는 웹 애플리케이션

## 📋 프로젝트 개요

서울시 열린 데이터 광장의 15개 도서관 관련 Open API를 통합하여:
- 🗺️ 위치 기반 도서관 검색
- 📖 도서 검색 및 추천
- 🎓 강좌/행사 정보 제공
- 💬 AI 챗봇을 통한 대화형 정보 검색

## 🏗️ 기술 스택

### Backend
- **FastAPI**: REST API 서버
- **LangChain/LangGraph**: Multi-Agent 시스템 및 워크플로우
- **Azure OpenAI**: GPT-4o, GPT-4o-mini, text-embedding-3-large
- **FAISS**: Vector Database (RAG 기반 검색)

### Frontend
- **Streamlit**: 웹 UI
- **Folium**: 지도 시각화
- **Plotly**: 데이터 시각화

### Data Sources
- Seoul Open API (15개 엔드포인트)

## 📁 프로젝트 구조

```
seoul-library-concierge/
├── fastapi_server/          # Backend FastAPI 서버
├── streamlit_app/           # Frontend Streamlit 앱
├── data/                    # 데이터 저장소
├── tests/                   # 테스트 코드
├── scripts/                 # 유틸리티 스크립트
├── streamlit_checks/        # 개발 단계별 점검 앱
└── docs/                    # 문서
```

## 🚀 빠른 시작

### 1. 환경 설정

```bash
# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
pip install -r requirements-client.txt
pip install -r requirements-dev.txt
```

### 2. 환경 변수 설정

```bash
# .env 파일 생성
cp .env.example .env

# .env 파일 편집하여 API 키 설정
# - AZURE_OPENAI_API_KEY
# - SEOUL_API_KEY
```

### 3. 데이터 수집 및 Vector DB 구축

```bash
# Seoul Open API에서 데이터 수집
python scripts/collect_data.py

# Vector Database 구축
python scripts/build_vector_db.py
```

### 4. 서버 실행

```bash
# FastAPI 서버 실행
cd fastapi_server
uvicorn main:app --reload --port 8000

# Streamlit 앱 실행 (새 터미널)
cd streamlit_app
streamlit run main.py
```

## 📚 개발 문서

- [PROJECT_PLAN.md](docs/PROJECT_PLAN.md): 전체 개발 계획서 (1주 + 확장 로드맵)
- [DETAILED_TASKS.md](docs/DETAILED_TASKS.md): 상세 Task 분할 (Day 1-4)
- [DETAILED_TASKS_DAY5_7.md](docs/DETAILED_TASKS_DAY5_7.md): 상세 Task 분할 (Day 5-7)
- [CLAUDE.md](CLAUDE.md): Claude Code 가이드

## 🧪 테스트

```bash
# 전체 테스트 실행
pytest

# 특정 마커만 실행
pytest -m unit          # 단위 테스트
pytest -m integration   # 통합 테스트
pytest -m e2e          # E2E 테스트

# 커버리지 확인
pytest --cov-report=html
open htmlcov/index.html
```

## 🔍 개발 단계별 점검

각 개발 단계마다 Streamlit 점검 앱을 제공합니다:

```bash
# Day 1 점검: API 연결 및 환경 설정
streamlit run streamlit_checks/check_day1.py

# Day 2 점검: 데이터 수집 상태
streamlit run streamlit_checks/check_day2.py

# Day 3 점검: Vector DB 및 RAG
streamlit run streamlit_checks/check_day3.py

# Day 4 점검: Multi-Agent 시스템
streamlit run streamlit_checks/check_day4.py

# Day 5 점검: API 엔드포인트
streamlit run streamlit_checks/check_day5.py

# Day 6 점검: UI 컴포넌트
streamlit run streamlit_checks/check_day6.py
```

## 🐳 Docker 배포

```bash
# Docker Compose로 실행
docker-compose up -d

# 개별 컨테이너 빌드
docker build -f Dockerfile.server -t seoul-library-api .
docker build -f Dockerfile.client -t seoul-library-ui .
```

## 📊 Multi-Agent 아키텍처

1. **LibraryQueryAnalyzer**: 사용자 질의 분석 및 의도 파악
2. **LibraryRetriever**: RAG 기반 도서관 정보 검색
3. **LibraryContentProcessor**: 시민 친화적 콘텐츠 변환
4. **LibraryResponseGenerator**: 대화형 응답 생성

## 📈 확장 계획

- **Phase 2**: 도서 예약 기능 (주 2)
- **Phase 3**: 사용자 선호도 기반 추천 (주 3-4)
- **Phase 4**: 다국어 지원 (주 5-8)
- **Phase 5**: 성능 최적화 (주 9-12)
- **Phase 6**: 모바일 앱 (주 13-20)

## 📝 라이선스

MIT License

## 👥 기여

서울시 공무원 프로젝트

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
