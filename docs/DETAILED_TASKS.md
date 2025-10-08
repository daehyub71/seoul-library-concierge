# 우리동네 도서관 컨시어지 - 상세 Task 분할

## 📁 권장 프로젝트 구조

```
seoul-library-concierge/
├── fastapi_server/                 # 백엔드 서버
│   ├── __init__.py
│   ├── main.py                     # FastAPI 앱 진입점
│   │
│   ├── api/                        # API 라우터
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── router.py           # 메인 라우터
│   │       ├── health.py           # 헬스체크
│   │       ├── library.py          # 도서관 검색 API
│   │       ├── book.py             # 도서 검색 API
│   │       ├── program.py          # 강좌/행사 API
│   │       └── chat.py             # 챗봇 API
│   │
│   ├── core/                       # 핵심 비즈니스 로직
│   │   ├── __init__.py
│   │   ├── config.py               # 설정 관리
│   │   ├── logging_config.py       # 로깅 설정
│   │   │
│   │   ├── agents/                 # Multi-Agent 시스템
│   │   │   ├── __init__.py
│   │   │   ├── interfaces.py       # Agent 인터페이스
│   │   │   ├── base.py             # BaseAgent
│   │   │   └── library_agents.py   # 도서관 특화 Agent 구현
│   │   │       ├── QueryAnalyzer
│   │   │       ├── LibraryRetriever
│   │   │       ├── ContentProcessor
│   │   │       └── ResponseGenerator
│   │   │
│   │   ├── workflow/               # LangGraph 워크플로우
│   │   │   ├── __init__.py
│   │   │   ├── state.py            # State 정의
│   │   │   ├── nodes.py            # 워크플로우 노드
│   │   │   └── library_workflow.py # 도서관 워크플로우
│   │   │
│   │   └── services/               # 비즈니스 서비스
│   │       ├── __init__.py
│   │       ├── rag_service.py      # RAG 검색 서비스
│   │       └── session_service.py  # 세션 관리
│   │
│   ├── services/                   # 외부 서비스 연동
│   │   ├── __init__.py
│   │   ├── seoul_api_client.py     # Seoul Open API 클라이언트
│   │   ├── data_collector.py       # 데이터 수집
│   │   ├── data_processor.py       # 데이터 전처리
│   │   └── vector_store.py         # Vector DB 관리
│   │
│   ├── models/                     # 데이터 모델
│   │   ├── __init__.py
│   │   ├── schemas.py              # 공통 스키마
│   │   ├── library.py              # 도서관 모델
│   │   ├── book.py                 # 도서 모델
│   │   ├── program.py              # 프로그램 모델
│   │   └── chat.py                 # 채팅 모델
│   │
│   └── utils/                      # 유틸리티
│       ├── __init__.py
│       ├── logging.py
│       ├── geo.py                  # 지리 계산 (Haversine)
│       └── text.py                 # 텍스트 처리
│
├── streamlit_app/                  # 프론트엔드
│   ├── __init__.py
│   ├── main.py                     # 메인 앱 (홈)
│   │
│   ├── pages/                      # 멀티페이지
│   │   ├── __init__.py
│   │   ├── 1_🗺️_도서관_찾기.py
│   │   ├── 2_📖_도서_검색.py
│   │   ├── 3_🎓_강좌_행사.py
│   │   ├── 4_💬_AI_챗봇.py
│   │   └── 9_🔧_관리자.py         # 관리자 전용 (데이터 점검)
│   │
│   ├── components/                 # 재사용 컴포넌트
│   │   ├── __init__.py
│   │   ├── library_card.py         # 도서관 카드
│   │   ├── book_card.py            # 도서 카드
│   │   ├── program_card.py         # 프로그램 카드
│   │   ├── map_viewer.py           # 지도 뷰어
│   │   ├── chat_interface.py       # 채팅 인터페이스
│   │   └── filter_panel.py         # 필터 패널
│   │
│   ├── services/                   # API 클라이언트
│   │   ├── __init__.py
│   │   └── api_client.py           # FastAPI 호출
│   │
│   └── utils/                      # 유틸리티
│       ├── __init__.py
│       ├── session.py              # 세션 관리
│       ├── formatting.py           # 포맷팅
│       └── validation.py           # 입력 검증
│
├── data/                           # 데이터 디렉토리
│   ├── raw/                        # 원본 데이터
│   │   ├── libraries_raw.json
│   │   ├── books_raw.json
│   │   └── programs_raw.json
│   │
│   ├── processed/                  # 전처리된 데이터
│   │   ├── libraries_processed.json
│   │   ├── documents_chunks.json
│   │   └── metadata.json
│   │
│   ├── vector_db/                  # Vector Database
│   │   ├── index.faiss
│   │   └── docstore.pkl
│   │
│   └── sessions.db                 # SQLite 세션 DB
│
├── tests/                          # 테스트
│   ├── __init__.py
│   ├── conftest.py                 # pytest 설정
│   │
│   ├── unit/                       # 단위 테스트
│   │   ├── test_agents.py
│   │   ├── test_vector_store.py
│   │   ├── test_seoul_api.py
│   │   └── test_rag_service.py
│   │
│   ├── integration/                # 통합 테스트
│   │   ├── test_api_endpoints.py
│   │   └── test_workflow.py
│   │
│   └── e2e/                        # E2E 테스트
│       └── test_user_scenarios.py
│
├── scripts/                        # 유틸리티 스크립트
│   ├── build_vector_db.py          # Vector DB 구축
│   ├── collect_data.py             # 데이터 수집
│   ├── test_seoul_api.py           # API 테스트
│   └── check_data_quality.py       # 데이터 품질 점검
│
├── streamlit_checks/               # 🔍 Streamlit 점검 앱
│   ├── check_day1.py               # Day 1 점검
│   ├── check_day2.py               # Day 2 점검
│   ├── check_day3.py               # Day 3 점검
│   ├── check_day4.py               # Day 4 점검
│   ├── check_day5.py               # Day 5 점검
│   └── check_day6.py               # Day 6 점검
│
├── docs/                           # 문서
│   ├── PROJECT_PLAN.md             # 개발 계획서
│   ├── DETAILED_TASKS.md           # 상세 Task (현재 파일)
│   ├── API_SPEC.md                 # API 명세서
│   └── DEPLOYMENT.md               # 배포 가이드
│
├── logs/                           # 로그
│   └── app.log
│
├── .env.example                    # 환경변수 템플릿
├── .env                            # 환경변수 (gitignore)
├── .gitignore
├── requirements.txt                # 서버 의존성
├── requirements-client.txt         # 클라이언트 의존성
├── requirements-dev.txt            # 개발 의존성
├── docker-compose.yml
├── Dockerfile.server
├── Dockerfile.client
├── pytest.ini                      # pytest 설정
├── CLAUDE.md                       # Claude Code 가이드
└── README.md
```

---

## 🗓️ Day 1: 프로젝트 초기 설정 + Seoul Open API 연동

### Task 1.1: 프로젝트 환경 설정 (1h)

**실행 단계:**
```bash
# 1. 프로젝트 복제 및 이름 변경
cd /Users/sunchulkim/src
cp -r gov-info-assistant seoul-library-concierge
cd seoul-library-concierge

# 2. Git 초기화
rm -rf .git
git init
git add .
git commit -m "Initial commit: Project structure"

# 3. 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 4. 기본 의존성 설치
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-client.txt
pip install -r requirements-dev.txt
```

**파일 수정:**
- `README.md` - 프로젝트명 변경
- `fastapi_server/main.py` - 앱 이름 수정
- `streamlit_app/main.py` - 타이틀 수정

**체크리스트:**
- [ ] 가상환경 활성화 확인
- [ ] 의존성 설치 완료 (에러 없음)
- [ ] Python 버전 확인 (>= 3.9)

---

### Task 1.2: 환경변수 설정 (30m)

**실행 단계:**
```bash
# 1. .env 파일 생성
cp .env.example .env

# 2. .env 파일 편집 (필수 항목)
# AOAI_ENDPOINT=https://your-instance.openai.azure.com/
# AOAI_API_KEY=your-api-key
# AOAI_DEPLOY_GPT4O=gpt-4o
# AOAI_DEPLOY_GPT4O_MINI=gpt-4o-mini
# AOAI_DEPLOY_EMBED_3_LARGE=text-embedding-3-large
# SEOUL_API_KEY=your-seoul-api-key  # 추가
```

**새 파일 생성:**
```python
# fastapi_server/core/config.py 수정
class Settings(BaseSettings):
    # 기존 필드들...

    # Seoul Open API 설정 추가
    SEOUL_API_KEY: str
    SEOUL_API_BASE_URL: str = "http://openapi.seoul.go.kr:8088"
```

**체크리스트:**
- [ ] Azure OpenAI 키 등록
- [ ] Seoul Open API 키 발급 및 등록
- [ ] Settings 클래스에 새 필드 추가

---

### Task 1.3: Seoul Open API 클라이언트 기본 구조 (1.5h)

**새 파일 생성:**
```python
# fastapi_server/services/seoul_api_client.py
import httpx
from typing import List, Dict, Any, Optional
from fastapi_server.core.config import get_settings

class SeoulOpenAPIClient:
    """Seoul Open API 클라이언트"""

    def __init__(self):
        self.settings = get_settings()
        self.api_key = self.settings.SEOUL_API_KEY
        self.base_url = self.settings.SEOUL_API_BASE_URL
        self.client = httpx.AsyncClient(timeout=30.0)

    async def _request(
        self,
        service_name: str,
        start_idx: int = 1,
        end_idx: int = 1000
    ) -> Dict[str, Any]:
        """공통 API 요청 메서드"""
        url = f"{self.base_url}/{self.api_key}/json/{service_name}/{start_idx}/{end_idx}"

        try:
            response = await self.client.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"API Error: {service_name} - {e}")
            raise

    async def get_public_libraries(self) -> List[Dict]:
        """서울시 공공도서관 현황정보"""
        data = await self._request("SeoulPublicLibraryInfo")
        return data.get("SeoulPublicLibraryInfo", {}).get("row", [])

    async def get_small_libraries(self) -> List[Dict]:
        """서울시 작은도서관 현황정보"""
        data = await self._request("SeoulSmallLibraryInfo")
        return data.get("SeoulSmallLibraryInfo", {}).get("row", [])

    # TODO: 나머지 13개 API 메서드 추가
    # - get_disabled_libraries()
    # - get_school_libraries()
    # - get_book_stores()
    # - get_library_programs()
    # - get_new_books()
    # - get_popular_books()
    # - get_library_collections()
    # - get_smart_library_collections()
    # - get_library_schedules()
    # - get_toy_libraries()
    # - get_member_statistics()
    # - get_operating_hours()
    # - get_seoul_card_facilities()

    async def close(self):
        """클라이언트 종료"""
        await self.client.aclose()
```

**테스트 스크립트 생성:**
```python
# scripts/test_seoul_api.py
import asyncio
from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient

async def main():
    client = SeoulOpenAPIClient()

    try:
        # 공공도서관 테스트
        print("🔍 공공도서관 조회 중...")
        libraries = await client.get_public_libraries()
        print(f"✅ 공공도서관: {len(libraries)}개")
        if libraries:
            print(f"   예시: {libraries[0].get('LBRRY_NAME', 'N/A')}")

        # 작은도서관 테스트
        print("\n🔍 작은도서관 조회 중...")
        small_libs = await client.get_small_libraries()
        print(f"✅ 작은도서관: {len(small_libs)}개")
        if small_libs:
            print(f"   예시: {small_libs[0].get('LBRRY_NAME', 'N/A')}")

    except Exception as e:
        print(f"❌ 에러 발생: {e}")
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
```

**실행:**
```bash
python scripts/test_seoul_api.py
```

**체크리스트:**
- [ ] SeoulOpenAPIClient 클래스 생성
- [ ] 2개 이상 API 메서드 구현
- [ ] 테스트 스크립트 실행 성공

---

### ✅ Task 1.4: Day 1 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day1.py
import streamlit as st
import asyncio
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient
from fastapi_server.core.config import get_settings

st.set_page_config(page_title="Day 1 점검", page_icon="✅", layout="wide")

st.title("✅ Day 1: 환경 설정 및 API 연동 점검")

# 1. 환경변수 점검
st.header("1️⃣ 환경변수 점검")

try:
    settings = get_settings()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Azure OpenAI")
        if settings.AOAI_ENDPOINT:
            st.success(f"✅ AOAI_ENDPOINT: {settings.AOAI_ENDPOINT[:30]}...")
        else:
            st.error("❌ AOAI_ENDPOINT 미설정")

        if settings.AOAI_API_KEY:
            st.success(f"✅ AOAI_API_KEY: {settings.AOAI_API_KEY[:10]}...")
        else:
            st.error("❌ AOAI_API_KEY 미설정")

    with col2:
        st.subheader("Seoul Open API")
        if hasattr(settings, 'SEOUL_API_KEY') and settings.SEOUL_API_KEY:
            st.success(f"✅ SEOUL_API_KEY: {settings.SEOUL_API_KEY[:10]}...")
        else:
            st.error("❌ SEOUL_API_KEY 미설정")

except Exception as e:
    st.error(f"❌ 환경변수 로드 실패: {e}")

# 2. Seoul Open API 연동 테스트
st.header("2️⃣ Seoul Open API 연동 테스트")

if st.button("🔍 API 테스트 실행", type="primary"):

    async def test_apis():
        client = SeoulOpenAPIClient()
        results = {}

        try:
            # 공공도서관
            with st.spinner("공공도서관 조회 중..."):
                libraries = await client.get_public_libraries()
                results['public'] = libraries
                st.success(f"✅ 공공도서관: {len(libraries)}개")

            # 작은도서관
            with st.spinner("작은도서관 조회 중..."):
                small_libs = await client.get_small_libraries()
                results['small'] = small_libs
                st.success(f"✅ 작은도서관: {len(small_libs)}개")

            return results

        except Exception as e:
            st.error(f"❌ API 호출 실패: {e}")
            return None
        finally:
            await client.close()

    # 비동기 실행
    results = asyncio.run(test_apis())

    if results:
        st.success("🎉 API 연동 성공!")

        # 상세 데이터 표시
        tab1, tab2 = st.tabs(["공공도서관", "작은도서관"])

        with tab1:
            if results.get('public'):
                st.subheader(f"공공도서관 샘플 데이터 (총 {len(results['public'])}개)")
                st.json(results['public'][0] if results['public'] else {})

        with tab2:
            if results.get('small'):
                st.subheader(f"작은도서관 샘플 데이터 (총 {len(results['small'])}개)")
                st.json(results['small'][0] if results['small'] else {})

# 3. 체크리스트
st.header("3️⃣ Day 1 완료 체크리스트")

checklist = [
    "프로젝트 복제 및 이름 변경",
    "가상환경 생성 및 활성화",
    "의존성 설치 완료",
    "환경변수 설정 (.env)",
    "Azure OpenAI 키 등록",
    "Seoul Open API 키 발급",
    "SeoulOpenAPIClient 클래스 구현",
    "2개 이상 API 메서드 테스트 성공"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 1 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 1 완료!

    **완료 항목:**
    - 프로젝트 환경 설정
    - Seoul Open API 연동
    - API 클라이언트 기본 구조

    **다음 단계:**
    Day 2 - 데이터 수집 및 전처리 파이프라인 구축
    """)
```

**실행:**
```bash
streamlit run streamlit_checks/check_day1.py
```

**체크리스트:**
- [ ] Streamlit 점검 앱 실행 성공
- [ ] 환경변수 모두 ✅ 표시
- [ ] API 테스트 성공
- [ ] 모든 체크리스트 항목 완료

---

## 🗓️ Day 2: 데이터 수집 및 전처리

### Task 2.1: 15개 Seoul API 메서드 완성 (2h)

**파일 수정:**
```python
# fastapi_server/services/seoul_api_client.py에 추가

async def get_disabled_libraries(self) -> List[Dict]:
    """서울시 장애인 도서관 현황정보"""
    data = await self._request("SeoulDisabledLibraryInfo")
    return data.get("SeoulDisabledLibraryInfo", {}).get("row", [])

async def get_school_libraries(self) -> List[Dict]:
    """서울시 학교도서관 현황"""
    data = await self._request("SeoulSchoolLibraryInfo")
    return data.get("SeoulSchoolLibraryInfo", {}).get("row", [])

async def get_book_stores(self) -> List[Dict]:
    """서울시 책방(서점) 현황"""
    data = await self._request("SeoulBookStoreInfo")
    return data.get("SeoulBookStoreInfo", {}).get("row", [])

async def get_library_programs(self) -> List[Dict]:
    """서울도서관 강좌정보"""
    data = await self._request("SeoulLibraryProgramInfo")
    return data.get("SeoulLibraryProgramInfo", {}).get("row", [])

async def get_new_books(self) -> List[Dict]:
    """서울도서관 새로 들어온 도서"""
    data = await self._request("SeoulLibraryNewBookInfo")
    return data.get("SeoulLibraryNewBookInfo", {}).get("row", [])

async def get_popular_books(self) -> List[Dict]:
    """서울도서관 인기대출 도서 100선"""
    data = await self._request("SeoulLibraryPopularBookInfo")
    return data.get("SeoulLibraryPopularBookInfo", {}).get("row", [])

async def get_library_collections(self) -> List[Dict]:
    """서울도서관 소장자료 현황"""
    data = await self._request("SeoulLibraryCollectionInfo")
    return data.get("SeoulLibraryCollectionInfo", {}).get("row", [])

async def get_smart_library_collections(self) -> List[Dict]:
    """서울도서관 스마트도서관 소장자료"""
    data = await self._request("SeoulSmartLibraryCollectionInfo")
    return data.get("SeoulSmartLibraryCollectionInfo", {}).get("row", [])

async def get_library_schedules(self) -> List[Dict]:
    """서울도서관 일정 정보"""
    data = await self._request("SeoulLibraryScheduleInfo")
    return data.get("SeoulLibraryScheduleInfo", {}).get("row", [])

async def get_toy_libraries(self) -> List[Dict]:
    """서울시 장난감 도서관 운영 현황"""
    data = await self._request("SeoulToyLibraryInfo")
    return data.get("SeoulToyLibraryInfo", {}).get("row", [])

async def get_member_statistics(self) -> List[Dict]:
    """서울도서관 연령대별 회원수 현황"""
    data = await self._request("SeoulLibraryMemberStatistics")
    return data.get("SeoulLibraryMemberStatistics", {}).get("row", [])

async def get_operating_hours(self) -> List[Dict]:
    """서울시 도서관 이용시간 및 휴관일"""
    data = await self._request("SeoulLibraryOperatingHours")
    return data.get("SeoulLibraryOperatingHours", {}).get("row", [])

async def get_seoul_card_facilities(self) -> List[Dict]:
    """서울시민카드 연계시설 정보"""
    data = await self._request("SeoulCardFacilityInfo")
    return data.get("SeoulCardFacilityInfo", {}).get("row", [])

async def collect_all_data(self) -> Dict[str, List[Dict]]:
    """모든 데이터 수집 (병렬 처리)"""
    import asyncio

    tasks = {
        'public_libraries': self.get_public_libraries(),
        'small_libraries': self.get_small_libraries(),
        'disabled_libraries': self.get_disabled_libraries(),
        'school_libraries': self.get_school_libraries(),
        'book_stores': self.get_book_stores(),
        'programs': self.get_library_programs(),
        'new_books': self.get_new_books(),
        'popular_books': self.get_popular_books(),
        'collections': self.get_library_collections(),
        'smart_collections': self.get_smart_library_collections(),
        'schedules': self.get_library_schedules(),
        'toy_libraries': self.get_toy_libraries(),
        'member_stats': self.get_member_statistics(),
        'operating_hours': self.get_operating_hours(),
        'seoul_card': self.get_seoul_card_facilities()
    }

    # 병렬 실행
    results = await asyncio.gather(*tasks.values(), return_exceptions=True)

    # 결과 매핑
    data = {}
    for key, result in zip(tasks.keys(), results):
        if isinstance(result, Exception):
            print(f"❌ {key} 수집 실패: {result}")
            data[key] = []
        else:
            data[key] = result
            print(f"✅ {key}: {len(result)}개")

    return data
```

**체크리스트:**
- [ ] 15개 API 메서드 모두 구현
- [ ] `collect_all_data()` 병렬 처리 구현
- [ ] 에러 핸들링 추가

---

### Task 2.2: 데이터 수집 스크립트 (1h)

**새 파일 생성:**
```python
# scripts/collect_data.py
import asyncio
import json
from pathlib import Path
from datetime import datetime
from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient

async def main():
    """데이터 수집 메인 함수"""

    print("📊 서울시 도서관 데이터 수집 시작...")
    print(f"⏰ 시작 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    client = SeoulOpenAPIClient()

    try:
        # 전체 데이터 수집
        all_data = await client.collect_all_data()

        # 통계 출력
        print("\n📈 수집 결과:")
        total_count = 0
        for category, items in all_data.items():
            count = len(items)
            total_count += count
            print(f"   {category}: {count}개")

        print(f"\n✅ 총 {total_count}개 항목 수집 완료")

        # 데이터 저장
        data_dir = Path("data/raw")
        data_dir.mkdir(parents=True, exist_ok=True)

        output_file = data_dir / f"seoul_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_data, f, ensure_ascii=False, indent=2)

        print(f"\n💾 데이터 저장 완료: {output_file}")

        # 최신 데이터로 심볼릭 링크 (또는 복사)
        latest_file = data_dir / "latest.json"
        with open(latest_file, 'w', encoding='utf-8') as f:
            json.dump(all_data, f, ensure_ascii=False, indent=2)

        print(f"💾 최신 데이터: {latest_file}")

        return all_data

    except Exception as e:
        print(f"\n❌ 에러 발생: {e}")
        raise
    finally:
        await client.close()
        print(f"\n⏰ 종료 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    asyncio.run(main())
```

**실행:**
```bash
python scripts/collect_data.py
```

**체크리스트:**
- [ ] 데이터 수집 스크립트 실행 성공
- [ ] `data/raw/latest.json` 파일 생성
- [ ] 모든 카테고리 데이터 수집 확인

---

### Task 2.3: 데이터 모델 정의 (1h)

**새 파일 생성:**
```python
# fastapi_server/models/library.py
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class LibraryType(str, Enum):
    PUBLIC = "공공"
    SMALL = "작은"
    SCHOOL = "학교"
    DISABLED = "장애인"
    SMART = "스마트"
    TOY = "장난감"

class Library(BaseModel):
    """도서관 모델"""
    id: str = Field(..., description="도서관 ID")
    name: str = Field(..., description="도서관명")
    type: LibraryType = Field(..., description="도서관 종류")

    # 위치 정보
    address: str = Field(..., description="주소")
    district: str = Field(..., description="자치구")
    latitude: Optional[float] = Field(None, description="위도")
    longitude: Optional[float] = Field(None, description="경도")

    # 연락처
    phone: Optional[str] = Field(None, description="전화번호")
    website: Optional[str] = Field(None, description="웹사이트")

    # 운영 정보
    open_hours: Optional[Dict[str, str]] = Field(default_factory=dict, description="운영시간")
    closed_days: Optional[List[str]] = Field(default_factory=list, description="휴관일")

    # 시설 정보
    facilities: Optional[List[str]] = Field(default_factory=list, description="편의시설")
    has_parking: bool = Field(False, description="주차 가능 여부")
    has_children_section: bool = Field(False, description="어린이 시설 여부")

    # 소장 정보
    collections_count: Optional[int] = Field(None, description="소장 도서 수")

    # 메타데이터
    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict, description="원본 데이터")
    created_at: datetime = Field(default_factory=datetime.now)

    class Config:
        use_enum_values = True


# fastapi_server/models/book.py
class Book(BaseModel):
    """도서 모델"""
    id: str
    title: str
    author: Optional[str] = None
    publisher: Optional[str] = None
    published_date: Optional[str] = None
    isbn: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    cover_image: Optional[str] = None

    # 대출 정보
    is_popular: bool = False  # 인기 도서 여부
    is_new: bool = False  # 신간 여부

    # 소장 도서관
    libraries: List[str] = Field(default_factory=list)

    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict)


# fastapi_server/models/program.py
class Program(BaseModel):
    """강좌/프로그램 모델"""
    id: str
    title: str
    library_id: Optional[str] = None
    library_name: Optional[str] = None

    # 프로그램 정보
    category: Optional[str] = None  # 독서, 문화, IT 등
    target_audience: Optional[str] = None  # 어린이, 청소년, 성인 등
    description: Optional[str] = None

    # 일정 정보
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    schedule: Optional[str] = None  # "매주 수요일 19:00"

    # 신청 정보
    capacity: Optional[int] = None
    registration_status: Optional[str] = None  # 모집중, 마감, 대기
    registration_url: Optional[str] = None

    raw_data: Optional[Dict[str, Any]] = Field(default_factory=dict)
```

**체크리스트:**
- [ ] Library 모델 정의
- [ ] Book 모델 정의
- [ ] Program 모델 정의
- [ ] Enum 타입 정의

---

### Task 2.4: 데이터 전처리 구현 (2h)

**새 파일 생성:**
```python
# fastapi_server/services/data_processor.py
from typing import List, Dict, Any
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import re
import json

from fastapi_server.models.library import Library, LibraryType

class LibraryDataProcessor:
    """도서관 데이터 전처리"""

    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def process_raw_data(self, raw_data: Dict[str, List[Dict]]) -> Dict[str, Any]:
        """원본 데이터 전처리"""

        processed = {
            'libraries': [],
            'books': [],
            'programs': [],
            'documents': []
        }

        # 1. 도서관 데이터 처리
        libraries = []

        # 공공도서관
        for item in raw_data.get('public_libraries', []):
            lib = self._parse_library(item, LibraryType.PUBLIC)
            if lib:
                libraries.append(lib)

        # 작은도서관
        for item in raw_data.get('small_libraries', []):
            lib = self._parse_library(item, LibraryType.SMALL)
            if lib:
                libraries.append(lib)

        # 장애인도서관
        for item in raw_data.get('disabled_libraries', []):
            lib = self._parse_library(item, LibraryType.DISABLED)
            if lib:
                libraries.append(lib)

        # 학교도서관
        for item in raw_data.get('school_libraries', []):
            lib = self._parse_library(item, LibraryType.SCHOOL)
            if lib:
                libraries.append(lib)

        processed['libraries'] = libraries

        # 2. Document 청크 생성
        documents = []
        for lib in libraries:
            docs = self._library_to_documents(lib)
            documents.extend(docs)

        processed['documents'] = documents

        print(f"✅ 전처리 완료:")
        print(f"   도서관: {len(libraries)}개")
        print(f"   문서 청크: {len(documents)}개")

        return processed

    def _parse_library(self, raw: Dict, lib_type: LibraryType) -> Optional[Library]:
        """원본 데이터 → Library 모델 변환"""
        try:
            # 필드명은 실제 API 응답에 맞춰 조정 필요
            return Library(
                id=f"{lib_type.value}_{raw.get('LBRRY_SEQ_NO', raw.get('CODE', ''))}",
                name=raw.get('LBRRY_NAME', raw.get('NAME', '')),
                type=lib_type,
                address=raw.get('ADRES', raw.get('ADDRESS', '')),
                district=self._extract_district(raw.get('ADRES', '')),
                latitude=self._parse_float(raw.get('XCNTS', raw.get('LAT'))),
                longitude=self._parse_float(raw.get('YDNTS', raw.get('LON'))),
                phone=raw.get('TEL_NO', raw.get('PHONE')),
                website=raw.get('HMPG_URL', raw.get('HOMEPAGE')),
                facilities=self._parse_facilities(raw),
                has_parking="주차" in str(raw),
                has_children_section="어린이" in str(raw),
                collections_count=self._parse_int(raw.get('BOOK_CO')),
                raw_data=raw
            )
        except Exception as e:
            print(f"⚠️  도서관 파싱 실패: {e}")
            return None

    def _extract_district(self, address: str) -> str:
        """주소에서 자치구 추출"""
        if not address:
            return ""

        districts = [
            "강남구", "강동구", "강북구", "강서구", "관악구",
            "광진구", "구로구", "금천구", "노원구", "도봉구",
            "동대문구", "동작구", "마포구", "서대문구", "서초구",
            "성동구", "성북구", "송파구", "양천구", "영등포구",
            "용산구", "은평구", "종로구", "중구", "중랑구"
        ]

        for district in districts:
            if district in address:
                return district

        return ""

    def _parse_facilities(self, raw: Dict) -> List[str]:
        """시설 정보 파싱"""
        facilities = []

        # 키워드 기반 시설 추출
        content = json.dumps(raw, ensure_ascii=False)

        keywords = {
            "주차": "주차장",
            "어린이": "어린이열람실",
            "장애인": "장애인편의시설",
            "수유": "수유실",
            "카페": "카페",
            "스터디": "스터디룸"
        }

        for keyword, facility in keywords.items():
            if keyword in content:
                facilities.append(facility)

        return facilities

    def _library_to_documents(self, library: Library) -> List[Document]:
        """Library → LangChain Document 청크"""

        # 텍스트 생성
        text = f"""
도서관명: {library.name}
종류: {library.type}
위치: {library.address} ({library.district})
전화: {library.phone or 'N/A'}

특징:
{self._generate_features(library)}

시설:
{', '.join(library.facilities) if library.facilities else '기본 시설'}

소장 도서: {library.collections_count or '정보 없음'}권
        """.strip()

        # 청킹
        chunks = self.text_splitter.create_documents(
            texts=[text],
            metadatas=[{
                "library_id": library.id,
                "library_name": library.name,
                "library_type": library.type,
                "district": library.district,
                "location": [library.latitude, library.longitude] if library.latitude else None,
                "has_parking": library.has_parking,
                "has_children_section": library.has_children_section,
                "source": "library_info"
            }]
        )

        return chunks

    def _generate_features(self, library: Library) -> str:
        """도서관 특징 텍스트 생성"""
        features = []

        if library.has_parking:
            features.append("- 주차 가능")
        if library.has_children_section:
            features.append("- 어린이 전용 공간")
        if library.collections_count and library.collections_count > 10000:
            features.append(f"- 풍부한 소장 자료 ({library.collections_count:,}권)")

        return "\n".join(features) if features else "- 기본 도서관 시설"

    def _parse_float(self, value: Any) -> Optional[float]:
        """안전한 float 변환"""
        try:
            return float(value) if value else None
        except:
            return None

    def _parse_int(self, value: Any) -> Optional[int]:
        """안전한 int 변환"""
        try:
            return int(value) if value else None
        except:
            return None

    def _clean_text(self, text: str) -> str:
        """텍스트 정제"""
        if not text:
            return ""

        # HTML 태그 제거
        text = re.sub(r'<[^>]+>', '', text)

        # 연속된 공백 제거
        text = re.sub(r'\s+', ' ', text)

        return text.strip()

    def save_processed_data(self, processed_data: Dict, output_path: str):
        """전처리된 데이터 저장"""
        from pathlib import Path

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Library 객체를 dict로 변환
        save_data = {
            'libraries': [lib.dict() for lib in processed_data['libraries']],
            'documents': [
                {
                    'page_content': doc.page_content,
                    'metadata': doc.metadata
                }
                for doc in processed_data['documents']
            ]
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(save_data, f, ensure_ascii=False, indent=2)

        print(f"💾 전처리 데이터 저장: {output_path}")
```

**전처리 스크립트:**
```python
# scripts/process_data.py
import json
from pathlib import Path
from fastapi_server.services.data_processor import LibraryDataProcessor

def main():
    print("🔄 데이터 전처리 시작...")

    # 1. 원본 데이터 로드
    raw_file = Path("data/raw/latest.json")

    if not raw_file.exists():
        print(f"❌ 원본 데이터 없음: {raw_file}")
        print("   먼저 'python scripts/collect_data.py'를 실행하세요.")
        return

    with open(raw_file, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)

    # 2. 전처리
    processor = LibraryDataProcessor()
    processed_data = processor.process_raw_data(raw_data)

    # 3. 저장
    processor.save_processed_data(
        processed_data,
        "data/processed/libraries_processed.json"
    )

    print("\n✅ 전처리 완료!")

if __name__ == "__main__":
    main()
```

**실행:**
```bash
python scripts/process_data.py
```

**체크리스트:**
- [ ] LibraryDataProcessor 클래스 구현
- [ ] Library 파싱 로직 완성
- [ ] Document 청킹 구현
- [ ] 전처리 스크립트 실행 성공
- [ ] `data/processed/libraries_processed.json` 생성

---

### ✅ Task 2.5: Day 2 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day2.py
import streamlit as st
import json
import pandas as pd
from pathlib import Path
import sys

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

st.set_page_config(page_title="Day 2 점검", page_icon="✅", layout="wide")
st.title("✅ Day 2: 데이터 수집 및 전처리 점검")

# 1. 원본 데이터 확인
st.header("1️⃣ 원본 데이터 수집 확인")

raw_file = Path("data/raw/latest.json")

if raw_file.exists():
    with open(raw_file, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)

    st.success(f"✅ 원본 데이터 파일 존재: {raw_file}")

    # 카테고리별 통계
    st.subheader("카테고리별 데이터 수")

    stats = {}
    for category, items in raw_data.items():
        count = len(items) if isinstance(items, list) else 0
        stats[category] = count

    df_stats = pd.DataFrame([
        {"카테고리": k, "개수": v}
        for k, v in stats.items()
    ])

    col1, col2 = st.columns([2, 1])

    with col1:
        st.dataframe(df_stats, use_container_width=True)

    with col2:
        st.metric("총 카테고리 수", len(stats))
        st.metric("총 데이터 수", sum(stats.values()))

    # 샘플 데이터
    st.subheader("샘플 데이터")
    category = st.selectbox("카테고리 선택", list(raw_data.keys()))

    if raw_data[category]:
        st.json(raw_data[category][0])
    else:
        st.warning(f"{category}에 데이터가 없습니다.")

else:
    st.error(f"❌ 원본 데이터 파일 없음: {raw_file}")
    st.info("'python scripts/collect_data.py'를 먼저 실행하세요.")

# 2. 전처리 데이터 확인
st.header("2️⃣ 전처리 데이터 확인")

processed_file = Path("data/processed/libraries_processed.json")

if processed_file.exists():
    with open(processed_file, 'r', encoding='utf-8') as f:
        processed_data = json.load(f)

    st.success(f"✅ 전처리 데이터 존재: {processed_file}")

    # 통계
    num_libraries = len(processed_data.get('libraries', []))
    num_documents = len(processed_data.get('documents', []))

    col1, col2 = st.columns(2)
    with col1:
        st.metric("도서관 수", num_libraries)
    with col2:
        st.metric("문서 청크 수", num_documents)

    # 도서관 데이터 테이블
    if processed_data.get('libraries'):
        st.subheader("도서관 목록")

        libraries_df = pd.DataFrame([
            {
                "이름": lib['name'],
                "종류": lib['type'],
                "자치구": lib['district'],
                "주소": lib['address'],
                "주차": "✅" if lib.get('has_parking') else "❌",
                "어린이": "✅" if lib.get('has_children_section') else "❌",
                "소장도서": lib.get('collections_count', 'N/A')
            }
            for lib in processed_data['libraries'][:50]  # 처음 50개만
        ])

        st.dataframe(libraries_df, use_container_width=True)

    # 문서 청크 샘플
    if processed_data.get('documents'):
        st.subheader("문서 청크 샘플")

        doc_idx = st.slider("문서 인덱스", 0, min(len(processed_data['documents'])-1, 100), 0)
        doc = processed_data['documents'][doc_idx]

        col1, col2 = st.columns([2, 1])

        with col1:
            st.text_area("문서 내용", doc['page_content'], height=200)

        with col2:
            st.json(doc['metadata'])

    # 자치구별 분포
    st.subheader("자치구별 도서관 분포")

    district_count = {}
    for lib in processed_data['libraries']:
        district = lib.get('district', '기타')
        district_count[district] = district_count.get(district, 0) + 1

    df_district = pd.DataFrame([
        {"자치구": k, "도서관 수": v}
        for k, v in sorted(district_count.items(), key=lambda x: x[1], reverse=True)
    ])

    st.bar_chart(df_district.set_index("자치구"))

else:
    st.error(f"❌ 전처리 데이터 없음: {processed_file}")
    st.info("'python scripts/process_data.py'를 실행하세요.")

# 3. 데이터 품질 점검
st.header("3️⃣ 데이터 품질 점검")

if processed_file.exists():
    quality_checks = []

    # 필수 필드 확인
    missing_coords = sum(
        1 for lib in processed_data['libraries']
        if not lib.get('latitude') or not lib.get('longitude')
    )

    quality_checks.append({
        "항목": "좌표 누락",
        "상태": "⚠️" if missing_coords > 0 else "✅",
        "값": f"{missing_coords}개"
    })

    # 자치구 누락
    missing_district = sum(
        1 for lib in processed_data['libraries']
        if not lib.get('district')
    )

    quality_checks.append({
        "항목": "자치구 누락",
        "상태": "⚠️" if missing_district > 0 else "✅",
        "값": f"{missing_district}개"
    })

    # 문서 청크 크기
    avg_chunk_size = sum(
        len(doc['page_content'])
        for doc in processed_data['documents']
    ) / len(processed_data['documents']) if processed_data['documents'] else 0

    quality_checks.append({
        "항목": "평균 청크 크기",
        "상태": "✅" if 200 <= avg_chunk_size <= 600 else "⚠️",
        "값": f"{avg_chunk_size:.0f} 자"
    })

    df_quality = pd.DataFrame(quality_checks)
    st.dataframe(df_quality, use_container_width=True)

# 4. 체크리스트
st.header("4️⃣ Day 2 완료 체크리스트")

checklist = [
    "15개 Seoul API 메서드 구현 완료",
    "데이터 수집 스크립트 실행 성공",
    "data/raw/latest.json 생성",
    "Library, Book, Program 모델 정의",
    "LibraryDataProcessor 구현",
    "데이터 전처리 스크립트 실행",
    "data/processed/libraries_processed.json 생성",
    "3,000개 이상 문서 청크 생성",
    "자치구별 분포 확인"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 2 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 2 완료!

    **완료 항목:**
    - 15개 Seoul Open API 연동
    - 데이터 수집 자동화
    - 데이터 모델 정의
    - 전처리 파이프라인 구축

    **다음 단계:**
    Day 3 - Vector DB 구축 및 RAG 시스템
    """)
```

**실행:**
```bash
streamlit run streamlit_checks/check_day2.py
```

**체크리스트:**
- [ ] 원본 데이터 통계 표시
- [ ] 전처리 데이터 테이블 표시
- [ ] 자치구별 분포 차트
- [ ] 데이터 품질 점검 통과
- [ ] 모든 체크리스트 항목 완료

---

## 🗓️ Day 3: Vector DB 구축 + RAG 시스템

### Task 3.1: Vector Store 구현 (1.5h)

**새 파일 생성:**
```python
# fastapi_server/services/vector_store.py
from typing import List, Optional, Dict, Any, Tuple
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from pathlib import Path
import pickle

from fastapi_server.core.config import get_settings

class LibraryVectorStore:
    """도서관 Vector Store 관리"""

    def __init__(self):
        self.settings = get_settings()
        self.embeddings = self._create_embeddings()
        self.vector_store: Optional[FAISS] = None

    def _create_embeddings(self) -> AzureOpenAIEmbeddings:
        """Azure OpenAI Embeddings 생성"""
        return AzureOpenAIEmbeddings(
            azure_endpoint=self.settings.AOAI_ENDPOINT,
            api_key=self.settings.AOAI_API_KEY,
            azure_deployment=self.settings.AOAI_DEPLOY_EMBED_3_LARGE,
            api_version=self.settings.AOAI_API_VERSION,
            chunk_size=16  # 배치 크기
        )

    def build_from_documents(
        self,
        documents: List[Document],
        show_progress: bool = True
    ) -> None:
        """Document 리스트로부터 Vector Store 생성"""

        if not documents:
            raise ValueError("문서 리스트가 비어있습니다")

        print(f"📊 Vector Store 구축 시작...")
        print(f"   문서 수: {len(documents)}개")
        print(f"   임베딩 모델: {self.settings.AOAI_DEPLOY_EMBED_3_LARGE}")

        if show_progress:
            # 배치로 나눠서 진행 상황 표시
            batch_size = 100
            all_vectors = []

            for i in range(0, len(documents), batch_size):
                batch = documents[i:i+batch_size]
                print(f"   진행: {i+len(batch)}/{len(documents)} ({(i+len(batch))/len(documents)*100:.1f}%)")

                if i == 0:
                    # 첫 배치로 초기화
                    self.vector_store = FAISS.from_documents(
                        documents=batch,
                        embedding=self.embeddings
                    )
                else:
                    # 나머지 배치 추가
                    self.vector_store.add_documents(batch)
        else:
            # 한 번에 처리
            self.vector_store = FAISS.from_documents(
                documents=documents,
                embedding=self.embeddings
            )

        print("✅ Vector Store 구축 완료!")

    def save(self, path: str) -> None:
        """Vector Store 저장"""
        if not self.vector_store:
            raise ValueError("Vector Store가 초기화되지 않았습니다")

        save_path = Path(path)
        save_path.mkdir(parents=True, exist_ok=True)

        self.vector_store.save_local(str(save_path))
        print(f"💾 Vector Store 저장: {save_path}")

    def load(self, path: str) -> None:
        """Vector Store 로드"""
        load_path = Path(path)

        if not load_path.exists():
            raise FileNotFoundError(f"Vector Store 경로 없음: {load_path}")

        self.vector_store = FAISS.load_local(
            str(load_path),
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        print(f"📂 Vector Store 로드: {load_path}")

    def similarity_search(
        self,
        query: str,
        k: int = 5,
        filter: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> List[Document]:
        """유사도 검색"""
        if not self.vector_store:
            raise ValueError("Vector Store가 로드되지 않았습니다")

        return self.vector_store.similarity_search(
            query=query,
            k=k,
            filter=filter,
            **kwargs
        )

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
        filter: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Document, float]]:
        """유사도 검색 (점수 포함)"""
        if not self.vector_store:
            raise ValueError("Vector Store가 로드되지 않았습니다")

        return self.vector_store.similarity_search_with_score(
            query=query,
            k=k,
            filter=filter
        )

    def get_stats(self) -> Dict[str, Any]:
        """Vector Store 통계"""
        if not self.vector_store:
            return {"status": "not_loaded"}

        return {
            "status": "loaded",
            "index_size": self.vector_store.index.ntotal,
            "dimension": self.vector_store.index.d
        }
```

**체크리스트:**
- [ ] LibraryVectorStore 클래스 구현
- [ ] Azure OpenAI Embeddings 설정
- [ ] 배치 처리 로직 추가
- [ ] 저장/로드 기능 구현

---

### Task 3.2: Vector DB 구축 스크립트 (1h)

**새 파일 생성:**
```python
# scripts/build_vector_db.py
import json
import asyncio
from pathlib import Path
from langchain.schema import Document

from fastapi_server.services.vector_store import LibraryVectorStore

def load_processed_data() -> list[Document]:
    """전처리된 데이터를 Document 리스트로 로드"""

    processed_file = Path("data/processed/libraries_processed.json")

    if not processed_file.exists():
        raise FileNotFoundError(
            f"전처리 데이터 없음: {processed_file}\n"
            "먼저 'python scripts/process_data.py'를 실행하세요."
        )

    with open(processed_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # JSON → Document 객체 변환
    documents = [
        Document(
            page_content=doc['page_content'],
            metadata=doc['metadata']
        )
        for doc in data.get('documents', [])
    ]

    print(f"📂 전처리 데이터 로드: {len(documents)}개 문서")

    return documents

def main():
    print("🚀 Vector Database 구축 시작...\n")

    # 1. 전처리 데이터 로드
    try:
        documents = load_processed_data()
    except FileNotFoundError as e:
        print(f"❌ {e}")
        return

    if not documents:
        print("❌ 문서가 없습니다")
        return

    # 2. Vector Store 생성
    vector_store = LibraryVectorStore()

    try:
        vector_store.build_from_documents(documents, show_progress=True)
    except Exception as e:
        print(f"❌ Vector Store 구축 실패: {e}")
        return

    # 3. 저장
    output_path = "data/vector_db/libraries"

    try:
        vector_store.save(output_path)
    except Exception as e:
        print(f"❌ 저장 실패: {e}")
        return

    # 4. 검증 (테스트 검색)
    print("\n🔍 검증: 테스트 검색 실행...")

    test_queries = [
        "강남구 도서관",
        "어린이 책이 많은 곳",
        "주차 가능한 도서관"
    ]

    for query in test_queries:
        results = vector_store.similarity_search(query, k=3)
        print(f"\n   Query: '{query}'")
        print(f"   결과: {len(results)}개")
        if results:
            print(f"   Top 1: {results[0].metadata.get('library_name', 'N/A')}")

    # 5. 통계
    stats = vector_store.get_stats()
    print(f"\n📊 Vector Store 통계:")
    print(f"   인덱스 크기: {stats['index_size']}개")
    print(f"   차원: {stats['dimension']}차원")

    print("\n✅ Vector Database 구축 완료!")
    print(f"   저장 위치: {output_path}")

if __name__ == "__main__":
    main()
```

**실행:**
```bash
python scripts/build_vector_db.py
```

**체크리스트:**
- [ ] Vector DB 구축 스크립트 실행
- [ ] `data/vector_db/libraries/` 디렉토리 생성
- [ ] 테스트 검색 성공
- [ ] 통계 정보 확인

---

### Task 3.3: RAG Service 구현 (2h)

**새 파일 생성:**
```python
# fastapi_server/core/services/rag_service.py
from typing import List, Dict, Any, Optional, Tuple
from collections import defaultdict
from langchain.schema import Document
import asyncio

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.models.library import Library

class LibraryRAGService:
    """도서관 RAG 검색 서비스"""

    def __init__(self, vector_store: LibraryVectorStore):
        self.vector_store = vector_store

    async def hybrid_search(
        self,
        query: str,
        keywords: Optional[List[str]] = None,
        filters: Optional[Dict[str, Any]] = None,
        k: int = 10
    ) -> List[Document]:
        """하이브리드 검색 (Vector + Keyword)"""

        # 1. Vector Search
        vector_results = self.vector_store.similarity_search_with_score(
            query=query,
            k=k * 2,  # 오버페칭
            filter=filters
        )

        # 2. Keyword Search (메타데이터 기반)
        keyword_results = []
        if keywords:
            for keyword in keywords:
                kw_results = self.vector_store.similarity_search(
                    query=keyword,
                    k=k,
                    filter=filters
                )
                keyword_results.extend(kw_results)

        # 3. RRF (Reciprocal Rank Fusion)
        merged_results = self._reciprocal_rank_fusion(
            vector_results,
            keyword_results,
            k=k
        )

        return merged_results

    def _reciprocal_rank_fusion(
        self,
        vector_results: List[Tuple[Document, float]],
        keyword_results: List[Document],
        k: int = 10,
        rrf_k: int = 60
    ) -> List[Document]:
        """RRF 알고리즘으로 결과 병합"""

        scores = defaultdict(float)
        doc_map = {}

        # Vector 결과 점수
        for rank, (doc, score) in enumerate(vector_results):
            doc_id = self._get_doc_id(doc)
            scores[doc_id] += 1 / (rank + rrf_k)
            doc_map[doc_id] = doc

        # Keyword 결과 점수
        for rank, doc in enumerate(keyword_results):
            doc_id = self._get_doc_id(doc)
            scores[doc_id] += 1 / (rank + rrf_k)
            doc_map[doc_id] = doc

        # 정렬 및 Top-K
        ranked_ids = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)[:k]

        return [doc_map[doc_id] for doc_id in ranked_ids]

    def _get_doc_id(self, doc: Document) -> str:
        """Document ID 추출"""
        return doc.metadata.get('library_id', id(doc))

    async def search_with_location(
        self,
        query: str,
        user_location: Tuple[float, float],
        max_distance_km: float = 5.0,
        k: int = 5
    ) -> List[Dict[str, Any]]:
        """위치 기반 검색"""

        # 1. 하이브리드 검색 (오버페칭)
        candidates = await self.hybrid_search(query, k=k * 3)

        # 2. 거리 계산 및 필터링
        results = []
        for doc in candidates:
            location = doc.metadata.get('location')
            if not location or None in location:
                continue

            distance_km = self._calculate_distance(
                user_location,
                tuple(location)
            )

            if distance_km <= max_distance_km:
                results.append({
                    'document': doc,
                    'distance_km': distance_km,
                    'library_id': doc.metadata.get('library_id'),
                    'library_name': doc.metadata.get('library_name')
                })

        # 3. 거리와 관련성 점수로 재순위화
        for result in results:
            distance_score = max(0, 1 - result['distance_km'] / max_distance_km)
            # relevance_score는 vector search의 유사도
            result['final_score'] = distance_score * 0.4 + 0.6  # 단순화

        # 4. 정렬
        results.sort(key=lambda x: x['final_score'], reverse=True)

        return results[:k]

    def _calculate_distance(
        self,
        loc1: Tuple[float, float],
        loc2: Tuple[float, float]
    ) -> float:
        """Haversine 거리 계산 (km)"""
        from math import radians, sin, cos, sqrt, atan2

        lat1, lon1 = map(radians, loc1)
        lat2, lon2 = map(radians, loc2)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))

        return 6371 * c  # 지구 반지름 6371km
```

**RAG 서비스 테스트:**
```python
# tests/unit/test_rag_service.py
import pytest
from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

@pytest.fixture
def vector_store():
    store = LibraryVectorStore()
    store.load("data/vector_db/libraries")
    return store

@pytest.fixture
def rag_service(vector_store):
    return LibraryRAGService(vector_store)

@pytest.mark.asyncio
async def test_hybrid_search(rag_service):
    results = await rag_service.hybrid_search(
        query="강남구 도서관",
        k=5
    )

    assert len(results) > 0
    assert all(isinstance(doc, Document) for doc in results)

@pytest.mark.asyncio
async def test_location_search(rag_service):
    # 강남역 좌표
    results = await rag_service.search_with_location(
        query="어린이 도서관",
        user_location=(37.4979, 127.0276),
        max_distance_km=3.0,
        k=5
    )

    assert len(results) > 0
    assert all(r['distance_km'] <= 3.0 for r in results)
```

**실행:**
```bash
pytest tests/unit/test_rag_service.py -v
```

**체크리스트:**
- [ ] LibraryRAGService 구현
- [ ] 하이브리드 검색 구현
- [ ] RRF 알고리즘 구현
- [ ] 위치 기반 검색 구현
- [ ] Haversine 거리 계산
- [ ] 단위 테스트 통과

---

### ✅ Task 3.4: Day 3 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day3.py
import streamlit as st
import asyncio
from pathlib import Path
import sys

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

st.set_page_config(page_title="Day 3 점검", page_icon="✅", layout="wide")
st.title("✅ Day 3: Vector DB 및 RAG 시스템 점검")

# 1. Vector Store 확인
st.header("1️⃣ Vector Store 확인")

vector_db_path = Path("data/vector_db/libraries")

if vector_db_path.exists():
    st.success(f"✅ Vector DB 존재: {vector_db_path}")

    try:
        vector_store = LibraryVectorStore()
        vector_store.load(str(vector_db_path))

        stats = vector_store.get_stats()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("인덱스 크기", f"{stats['index_size']:,}개")
        with col2:
            st.metric("임베딩 차원", f"{stats['dimension']}차원")

        st.success("✅ Vector Store 로드 성공")

    except Exception as e:
        st.error(f"❌ Vector Store 로드 실패: {e}")
        vector_store = None

else:
    st.error(f"❌ Vector DB 없음: {vector_db_path}")
    st.info("'python scripts/build_vector_db.py'를 실행하세요.")
    vector_store = None

# 2. 유사도 검색 테스트
if vector_store:
    st.header("2️⃣ 유사도 검색 테스트")

    col1, col2 = st.columns([3, 1])

    with col1:
        test_query = st.text_input(
            "검색어 입력",
            value="강남구 어린이 도서관",
            placeholder="예: 강남구 어린이 도서관"
        )

    with col2:
        k = st.number_input("결과 수", min_value=1, max_value=20, value=5)

    if st.button("🔍 검색", type="primary"):
        with st.spinner("검색 중..."):
            results = vector_store.similarity_search_with_score(
                query=test_query,
                k=k
            )

        st.success(f"✅ {len(results)}개 결과 발견")

        for idx, (doc, score) in enumerate(results, 1):
            with st.expander(f"{idx}. {doc.metadata.get('library_name', 'N/A')} (유사도: {score:.4f})"):
                col_a, col_b = st.columns([2, 1])

                with col_a:
                    st.markdown("**문서 내용:**")
                    st.text(doc.page_content[:300] + "...")

                with col_b:
                    st.markdown("**메타데이터:**")
                    st.json(doc.metadata)

# 3. RAG 서비스 테스트
if vector_store:
    st.header("3️⃣ RAG 하이브리드 검색 테스트")

    rag_service = LibraryRAGService(vector_store)

    col1, col2 = st.columns([2, 1])

    with col1:
        rag_query = st.text_input(
            "RAG 검색어",
            value="주차 가능하고 어린이 시설 있는 도서관",
            key="rag_query"
        )

    with col2:
        rag_k = st.number_input("결과 수", min_value=1, max_value=20, value=5, key="rag_k")

    keywords = st.text_input(
        "추가 키워드 (쉼표로 구분)",
        placeholder="예: 주차, 어린이, 그림책"
    )

    if st.button("🔍 RAG 검색", type="primary"):

        async def run_rag_search():
            keyword_list = [k.strip() for k in keywords.split(",")] if keywords else None

            results = await rag_service.hybrid_search(
                query=rag_query,
                keywords=keyword_list,
                k=rag_k
            )

            return results

        with st.spinner("RAG 검색 중..."):
            rag_results = asyncio.run(run_rag_search())

        st.success(f"✅ {len(rag_results)}개 결과 (하이브리드 검색)")

        for idx, doc in enumerate(rag_results, 1):
            with st.expander(f"{idx}. {doc.metadata.get('library_name', 'N/A')}"):
                st.text(doc.page_content[:200])
                st.json(doc.metadata)

# 4. 위치 기반 검색 테스트
if vector_store:
    st.header("4️⃣ 위치 기반 검색 테스트")

    rag_service = LibraryRAGService(vector_store)

    col1, col2, col3 = st.columns(3)

    with col1:
        lat = st.number_input("위도", value=37.4979, format="%.4f")
    with col2:
        lon = st.number_input("경도", value=127.0276, format="%.4f")
    with col3:
        max_dist = st.number_input("최대 거리 (km)", min_value=0.5, max_value=10.0, value=3.0, step=0.5)

    loc_query = st.text_input(
        "검색어",
        value="조용한 도서관",
        key="loc_query"
    )

    if st.button("📍 위치 검색", type="primary"):

        async def run_location_search():
            results = await rag_service.search_with_location(
                query=loc_query,
                user_location=(lat, lon),
                max_distance_km=max_dist,
                k=10
            )
            return results

        with st.spinner("위치 기반 검색 중..."):
            loc_results = asyncio.run(run_location_search())

        st.success(f"✅ {len(loc_results)}개 결과 (반경 {max_dist}km 이내)")

        if loc_results:
            import pandas as pd

            df = pd.DataFrame([
                {
                    "도서관": r['library_name'],
                    "거리 (km)": f"{r['distance_km']:.2f}",
                    "점수": f"{r['final_score']:.3f}"
                }
                for r in loc_results
            ])

            st.dataframe(df, use_container_width=True)

            # 지도 표시
            try:
                import folium
                from streamlit_folium import folium_static

                m = folium.Map(location=[lat, lon], zoom_start=14)

                # 사용자 위치
                folium.Marker(
                    location=[lat, lon],
                    popup="내 위치",
                    icon=folium.Icon(color="red", icon="home")
                ).add_to(m)

                # 도서관 위치
                for r in loc_results[:5]:
                    doc = r['document']
                    loc = doc.metadata.get('location')
                    if loc and None not in loc:
                        folium.Marker(
                            location=loc,
                            popup=f"{r['library_name']}<br>{r['distance_km']:.2f}km",
                            tooltip=r['library_name'],
                            icon=folium.Icon(color="blue", icon="book")
                        ).add_to(m)

                folium_static(m, width=800, height=500)

            except ImportError:
                st.warning("지도 표시를 위해 'folium', 'streamlit-folium'을 설치하세요.")

# 5. 성능 벤치마크
if vector_store:
    st.header("5️⃣ 성능 벤치마크")

    if st.button("⚡ 벤치마크 실행"):
        import time

        queries = [
            "강남구 도서관",
            "어린이 책",
            "주차 가능",
            "주말 운영",
            "프로그래밍 강좌"
        ]

        times = []

        progress_bar = st.progress(0)

        for idx, query in enumerate(queries):
            start = time.time()
            results = vector_store.similarity_search(query, k=10)
            elapsed = time.time() - start

            times.append(elapsed)
            progress_bar.progress((idx + 1) / len(queries))

        progress_bar.empty()

        avg_time = sum(times) / len(times)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("평균 검색 시간", f"{avg_time*1000:.1f}ms")
        with col2:
            st.metric("최소 시간", f"{min(times)*1000:.1f}ms")
        with col3:
            st.metric("최대 시간", f"{max(times)*1000:.1f}ms")

        if avg_time < 0.2:
            st.success("✅ 우수한 성능 (목표: <200ms)")
        elif avg_time < 0.5:
            st.info("✅ 양호한 성능 (목표: <500ms)")
        else:
            st.warning("⚠️  성능 개선 필요")

# 6. 체크리스트
st.header("6️⃣ Day 3 완료 체크리스트")

checklist = [
    "LibraryVectorStore 클래스 구현",
    "Vector DB 구축 스크립트 실행",
    "data/vector_db/libraries/ 생성",
    "Vector Store 로드 성공",
    "유사도 검색 테스트 통과",
    "LibraryRAGService 구현",
    "하이브리드 검색 구현",
    "위치 기반 검색 구현",
    "평균 검색 시간 < 500ms",
    "단위 테스트 작성"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 3 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 3 완료!

    **완료 항목:**
    - FAISS Vector DB 구축
    - RAG 하이브리드 검색 시스템
    - 위치 기반 검색
    - 성능 벤치마크

    **다음 단계:**
    Day 4 - Multi-Agent 시스템 구현
    """)
```

**실행:**
```bash
streamlit run streamlit_checks/check_day3.py
```

**체크리스트:**
- [ ] Vector Store 로드 성공
- [ ] 유사도 검색 동작
- [ ] RAG 하이브리드 검색 동작
- [ ] 위치 기반 검색 및 지도 표시
- [ ] 성능 벤치마크 < 500ms
- [ ] 모든 체크리스트 완료

---

## 🗓️ Day 4: Multi-Agent 시스템 구현

### Task 4.1: Agent 인터페이스 재정의 (1h)

**파일 수정:**
```python
# fastapi_server/core/agents/library_agents.py
from typing import List, Dict, Any, Optional
from langchain_openai import AzureChatOpenAI
import json

from fastapi_server.core.agents.interfaces import (
    ICitizenQueryAnalyzer, QueryAnalysisInput, QueryAnalysisOutput,
    IPolicyDocumentRetriever, DocumentRetrievalInput, DocumentRetrievalOutput,
    ICitizenFriendlyProcessor, ContentProcessingInput, ContentProcessingOutput,
    IInteractiveResponseGenerator, ResponseGenerationInput, ResponseGenerationOutput,
    AgentResult
)
from fastapi_server.models.schemas import DifficultyLevel
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.config import get_settings

# 1. QueryAnalyzer 구현
class LibraryQueryAnalyzer(ICitizenQueryAnalyzer):
    """도서관 특화 질의 분석 Agent"""

    def __init__(self):
        super().__init__(name="LibraryQueryAnalyzer")
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O_MINI,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.1
        )

    async def initialize(self, config: Dict[str, Any]) -> bool:
        self.config = config
        self.initialized = True
        return True

    async def analyze_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]] = None
    ) -> QueryAnalysisOutput:
        """질의 분석"""

        prompt = f"""
당신은 도서관 검색 전문가입니다. 사용자의 질문을 분석하여 JSON 형식으로 출력하세요.

사용자 질문: "{query}"

다음 정보를 추출하세요:

1. intent (의도):
   - library_search: 도서관 찾기
   - book_search: 책 찾기
   - program_search: 강좌/프로그램 찾기
   - general_question: 일반 질문

2. entities (개체):
   - target_audience: ["어린이", "청소년", "성인", "시니어"] 중 해당하는 것
   - time_constraint: ["주말", "평일", "저녁", "오전", "오후"] 등
   - purpose: ["독서", "공부", "프로그램참여", "방문"] 등
   - location: 언급된 자치구나 지역명

3. keywords: 핵심 키워드 리스트

4. filters (필터 조건):
   - library_type: ["공공", "작은", "학교", "장애인"] 등
   - has_parking: true/false
   - has_children_section: true/false
   - open_weekend: true/false

5. confidence: 분석 신뢰도 (0.0-1.0)

JSON 형식으로만 출력하세요.
"""

        response = await self.llm.ainvoke(prompt)
        result = json.loads(response.content)

        return QueryAnalysisOutput(
            processed_query=query,
            intent=result.get('intent', 'library_search'),
            category=result.get('entities', {}).get('location', [None])[0],
            keywords=result.get('keywords', []),
            entities=result.get('entities', {}),
            confidence=result.get('confidence', 0.8)
        )

    async def extract_keywords(self, query: str) -> List[str]:
        # 간단 구현
        return query.split()

    async def classify_category(self, query: str) -> Optional[str]:
        return None

    async def detect_intent(self, query: str) -> str:
        return "library_search"

    async def extract_entities(self, query: str) -> Dict[str, List[str]]:
        return {}

    def validate_input(self, input_data: QueryAnalysisInput) -> bool:
        return bool(input_data.query and len(input_data.query.strip()) >= 2)


# 2. LibraryRetriever 구현
class LibraryRetriever(IPolicyDocumentRetriever):
    """도서관 정보 검색 Agent"""

    def __init__(self, rag_service: LibraryRAGService):
        super().__init__(name="LibraryRetriever")
        self.rag_service = rag_service

    async def initialize(self, config: Dict[str, Any]) -> bool:
        self.config = config
        self.initialized = True
        return True

    async def search_documents(
        self,
        query: str,
        keywords: List[str] = None,
        max_results: int = 5
    ) -> DocumentRetrievalOutput:
        """문서 검색"""

        results = await self.rag_service.hybrid_search(
            query=query,
            keywords=keywords,
            k=max_results
        )

        # Document → DocumentResult 변환
        from fastapi_server.models.schemas import DocumentResult, DifficultyLevel

        documents = []
        for doc in results:
            doc_result = DocumentResult(
                id=doc.metadata.get('library_id', ''),
                title=doc.metadata.get('library_name', ''),
                content=doc.page_content,
                category=doc.metadata.get('library_type', ''),
                published_date="",
                difficulty=DifficultyLevel.BEGINNER,
                score=0.8,
                highlights=[],
                metadata=doc.metadata
            )
            documents.append(doc_result)

        return DocumentRetrievalOutput(
            documents=documents,
            total_count=len(documents),
            search_strategy="hybrid"
        )

    async def hybrid_search(
        self,
        query: str,
        keywords: List[str],
        category: Optional[str] = None
    ) -> DocumentRetrievalOutput:
        return await self.search_documents(query, keywords)

    async def filter_by_category(
        self,
        documents: List,
        category: str
    ) -> List:
        return documents

    async def rank_documents(self, documents: List, query: str) -> List:
        return documents

    async def get_similar_documents(self, document_id: str, limit: int = 3) -> List:
        return []

    def validate_input(self, input_data: DocumentRetrievalInput) -> bool:
        return bool(input_data.processed_query)


# 3. ContentProcessor 구현
class LibraryContentProcessor(ICitizenFriendlyProcessor):
    """시민 친화적 변환 Agent"""

    def __init__(self):
        super().__init__(name="LibraryContentProcessor")
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.3
        )

    async def initialize(self, config: Dict[str, Any]) -> bool:
        self.config = config
        self.initialized = True
        return True

    async def simplify_language(
        self,
        content: str,
        target_difficulty: DifficultyLevel = DifficultyLevel.BEGINNER
    ) -> str:
        """시민 친화적 언어로 변환"""

        prompt = f"""
다음 도서관 정보를 일반 시민이 이해하기 쉽게 변환하세요:

원본:
{content}

요구사항:
- 친근한 말투 사용 ("~해요", "~있어요")
- 핵심 정보 강조
- 불필요한 공문서 용어 제거
- 실용적인 팁 추가

변환된 텍스트만 출력하세요.
"""

        response = await self.llm.ainvoke(prompt)
        return response.content

    async def extract_key_points(self, content: str, max_points: int = 5) -> List[str]:
        """핵심 포인트 추출"""

        prompt = f"""
다음 내용에서 핵심 정보 {max_points}개를 추출하세요:

{content}

JSON 배열 형식으로 출력: ["포인트1", "포인트2", ...]
"""

        response = await self.llm.ainvoke(prompt)
        return json.loads(response.content)

    async def create_step_guide(self, content: str) -> List[str]:
        """단계별 가이드 생성"""
        return [
            "도서관 위치 확인",
            "운영시간 확인",
            "방문 또는 전화 문의"
        ]

    async def explain_terminology(self, content: str) -> Dict[str, str]:
        """전문 용어 설명"""
        return {
            "열람실": "책을 읽거나 공부할 수 있는 공간",
            "소장자료": "도서관이 보유한 책과 자료"
        }

    async def adjust_difficulty(self, content: str, current: DifficultyLevel, target: DifficultyLevel) -> str:
        return content

    async def calculate_readability(self, content: str) -> float:
        return 0.85

    def validate_input(self, input_data: ContentProcessingInput) -> bool:
        return bool(input_data.documents and input_data.user_query)


# 4. ResponseGenerator 구현
class LibraryResponseGenerator(IInteractiveResponseGenerator):
    """대화형 응답 생성 Agent"""

    def __init__(self):
        super().__init__(name="LibraryResponseGenerator")
        settings = get_settings()

        self.llm = AzureChatOpenAI(
            azure_endpoint=settings.AOAI_ENDPOINT,
            api_key=settings.AOAI_API_KEY,
            azure_deployment=settings.AOAI_DEPLOY_GPT4O,
            api_version=settings.AOAI_API_VERSION,
            temperature=0.7
        )

    async def initialize(self, config: Dict[str, Any]) -> bool:
        self.config = config
        self.initialized = True
        return True

    async def generate_response(
        self,
        query: str,
        content: str,
        chat_history: List = None
    ) -> str:
        """최종 응답 생성"""

        prompt = f"""
당신은 친근한 도서관 안내 AI입니다.

사용자 질문: {query}

도서관 정보:
{content}

요구사항:
- 친근하고 도움이 되는 톤
- 이모지 활용 (적절하게)
- 명확한 구조 (헤딩, 리스트)
- 실용적인 팁 제공
- 구체적인 액션 제안

응답을 생성하세요.
"""

        response = await self.llm.ainvoke(prompt)
        return response.content

    async def suggest_follow_ups(self, query: str, response: str) -> List[str]:
        """후속 질문 제안"""

        prompt = f"""
사용자가 물어볼만한 후속 질문 3-5개를 제안하세요:

원래 질문: {query}
응답: {response}

JSON 배열로 출력: ["질문1", "질문2", ...]
"""

        result = await self.llm.ainvoke(prompt)
        return json.loads(result.content)

    async def find_related_info(self, query: str, current_content: str) -> List[Dict[str, str]]:
        """관련 정보 링크"""
        return [
            {"title": "도서관 프로그램 보기", "url": "/programs"},
            {"title": "인기 도서 목록", "url": "/books/popular"}
        ]

    async def calculate_confidence(self, query: str, response: str, source_documents: List) -> float:
        return 0.85

    async def personalize_response(self, response: str, user_profile: Dict) -> str:
        return response

    async def format_response(self, content: str, style: str = "conversational") -> str:
        return content

    def validate_input(self, input_data: ResponseGenerationInput) -> bool:
        return bool(input_data.user_query and input_data.processed_content)
```

**체크리스트:**
- [ ] 4개 Agent 클래스 구현
- [ ] LLM 통합 (Azure OpenAI)
- [ ] 각 Agent의 핵심 메서드 구현
- [ ] Agent 초기화 성공

---

### Task 4.2: LangGraph Workflow 구현 (2h)

**새 파일 생성:**
```python
# fastapi_server/core/workflow/library_workflow.py
from typing import Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from fastapi_server.core.workflow.state import AgentStateDict
from fastapi_server.core.agents.library_agents import (
    LibraryQueryAnalyzer,
    LibraryRetriever,
    LibraryContentProcessor,
    LibraryResponseGenerator
)
from fastapi_server.core.agents.interfaces import (
    QueryAnalysisInput,
    DocumentRetrievalInput,
    ContentProcessingInput,
    ResponseGenerationInput
)
from fastapi_server.core.logging_config import get_logger

logger = get_logger(__name__)


class LibraryWorkflowBuilder:
    """도서관 컨시어지 워크플로우 빌더"""

    def __init__(
        self,
        query_analyzer: LibraryQueryAnalyzer,
        retriever: LibraryRetriever,
        processor: LibraryContentProcessor,
        generator: LibraryResponseGenerator
    ):
        self.query_analyzer = query_analyzer
        self.retriever = retriever
        self.processor = processor
        self.generator = generator

    def build_graph(self) -> StateGraph:
        """LangGraph 구축"""

        graph = StateGraph(AgentStateDict)

        # 노드 추가
        graph.add_node("query_analysis", self._query_analysis_node)
        graph.add_node("library_retrieval", self._library_retrieval_node)
        graph.add_node("content_processing", self._content_processing_node)
        graph.add_node("response_generation", self._response_generation_node)

        # 시작점
        graph.set_entry_point("query_analysis")

        # 조건부 엣지
        graph.add_conditional_edges(
            "query_analysis",
            self._route_after_analysis,
            {
                "library_retrieval": "library_retrieval",
                "error": END
            }
        )

        graph.add_conditional_edges(
            "library_retrieval",
            self._route_after_retrieval,
            {
                "content_processing": "content_processing",
                "error": END
            }
        )

        graph.add_edge("content_processing", "response_generation")
        graph.add_edge("response_generation", END)

        return graph

    async def _query_analysis_node(self, state: AgentStateDict) -> AgentStateDict:
        """질의 분석 노드"""

        logger.info("Query analysis started", extra={"query": state["user_query"]})

        input_data = QueryAnalysisInput(
            query=state["user_query"],
            session_id=state["session_id"],
            context=state.get("context", {})
        )

        result = await self.query_analyzer.process(input_data)

        if result.is_success():
            output = result.get_data()
            return {
                **state,
                "processed_query": output.processed_query,
                "query_intent": output.intent,
                "query_category": output.category,
                "query_keywords": output.keywords,
                "query_entities": output.entities,
                "query_confidence": output.confidence,
                "current_step": "query_analysis"
            }
        else:
            return {
                **state,
                "current_step": "error",
                "error_message": result.get_error()
            }

    async def _library_retrieval_node(self, state: AgentStateDict) -> AgentStateDict:
        """도서관 검색 노드"""

        logger.info("Library retrieval started")

        input_data = DocumentRetrievalInput(
            processed_query=state.get("processed_query", state["user_query"]),
            keywords=state.get("query_keywords", []),
            category=state.get("query_category"),
            max_results=10
        )

        result = await self.retriever.process(input_data)

        if result.is_success():
            output = result.get_data()

            # DocumentResult → dict 변환
            search_results = [
                {
                    "id": doc.id,
                    "title": doc.title,
                    "content": doc.content,
                    "category": doc.category,
                    "score": doc.score,
                    "metadata": doc.metadata
                }
                for doc in output.documents
            ]

            return {
                **state,
                "search_results": search_results,
                "total_results_count": output.total_count,
                "search_strategy": output.search_strategy,
                "current_step": "library_retrieval"
            }
        else:
            return {
                **state,
                "current_step": "error",
                "error_message": result.get_error()
            }

    async def _content_processing_node(self, state: AgentStateDict) -> AgentStateDict:
        """내용 처리 노드"""

        logger.info("Content processing started")

        # dict → DocumentResult 변환
        from fastapi_server.models.schemas import DocumentResult, DifficultyLevel

        documents = [
            DocumentResult(
                id=doc["id"],
                title=doc["title"],
                content=doc["content"],
                category=doc["category"],
                published_date="",
                difficulty=DifficultyLevel.BEGINNER,
                score=doc["score"],
                metadata=doc.get("metadata", {})
            )
            for doc in state.get("search_results", [])
        ]

        input_data = ContentProcessingInput(
            documents=documents,
            user_query=state["user_query"],
            target_difficulty=DifficultyLevel.BEGINNER
        )

        result = await self.processor.process(input_data)

        if result.is_success():
            output = result.get_data()

            return {
                **state,
                "simplified_content": output.simplified_content,
                "key_points": output.key_points,
                "step_by_step_guide": output.step_by_step_guide,
                "terminology_explanations": output.terminology_explanations,
                "readability_score": output.readability_score,
                "current_step": "content_processing"
            }
        else:
            return {
                **state,
                "current_step": "error",
                "error_message": result.get_error()
            }

    async def _response_generation_node(self, state: AgentStateDict) -> AgentStateDict:
        """응답 생성 노드"""

        logger.info("Response generation started")

        from fastapi_server.core.agents.interfaces import ContentProcessingOutput

        processed_content = ContentProcessingOutput(
            simplified_content=state.get("simplified_content", ""),
            key_points=state.get("key_points", []),
            step_by_step_guide=state.get("step_by_step_guide", []),
            terminology_explanations=state.get("terminology_explanations", {}),
            readability_score=state.get("readability_score", 0.0)
        )

        input_data = ResponseGenerationInput(
            user_query=state["user_query"],
            processed_content=processed_content,
            chat_history=[],
            include_suggestions=True
        )

        result = await self.generator.process(input_data)

        if result.is_success():
            output = result.get_data()

            return {
                **state,
                "final_response": output.main_response,
                "follow_up_questions": output.follow_up_questions,
                "related_links": output.related_links,
                "confidence_score": output.confidence_score,
                "current_step": "completed"
            }
        else:
            return {
                **state,
                "current_step": "error",
                "error_message": result.get_error()
            }

    def _route_after_analysis(self, state: AgentStateDict) -> str:
        """분석 후 라우팅"""

        if state.get("error_message"):
            return "error"

        confidence = state.get("query_confidence", 0.0)

        if confidence < 0.7:
            logger.warning(f"Low confidence: {confidence}")
            # 일단 진행 (재질문 기능은 Phase 2)

        return "library_retrieval"

    def _route_after_retrieval(self, state: AgentStateDict) -> str:
        """검색 후 라우팅"""

        if state.get("error_message"):
            return "error"

        count = state.get("total_results_count", 0)

        if count == 0:
            logger.warning("No results found")
            return "error"

        return "content_processing"

    def create_workflow(self):
        """실행 가능한 워크플로우 생성"""

        graph = self.build_graph()
        checkpointer = MemorySaver()
        workflow = graph.compile(checkpointer=checkpointer)

        logger.info("Workflow created successfully")

        return workflow
```

**체크리스트:**
- [ ] LibraryWorkflowBuilder 구현
- [ ] 4개 노드 구현
- [ ] 조건부 엣지 구현
- [ ] State 전달 로직 확인

---

### Task 4.3: Workflow 테스트 (1h)

**테스트 파일 생성:**
```python
# tests/integration/test_library_workflow.py
import pytest
import asyncio

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.agents.library_agents import (
    LibraryQueryAnalyzer,
    LibraryRetriever,
    LibraryContentProcessor,
    LibraryResponseGenerator
)
from fastapi_server.core.workflow.library_workflow import LibraryWorkflowBuilder

@pytest.fixture
async def workflow():
    """워크플로우 픽스처"""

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

    # Workflow
    builder = LibraryWorkflowBuilder(
        query_analyzer,
        retriever,
        processor,
        generator
    )

    return builder.create_workflow()

@pytest.mark.asyncio
async def test_workflow_execution(workflow):
    """워크플로우 E2E 테스트"""

    initial_state = {
        "session_id": "test_123",
        "user_query": "강남구 어린이 도서관 추천해줘",
        "current_step": "query_analysis",
        "context": {},
        "chat_history": []
    }

    final_state = await workflow.ainvoke(initial_state)

    # 검증
    assert final_state["current_step"] == "completed"
    assert final_state["final_response"]
    assert len(final_state.get("search_results", [])) > 0
    assert final_state.get("simplified_content")

    print("\n✅ Workflow 테스트 성공!")
    print(f"응답: {final_state['final_response'][:200]}...")

@pytest.mark.asyncio
async def test_workflow_with_location(workflow):
    """위치 기반 워크플로우 테스트"""

    initial_state = {
        "session_id": "test_456",
        "user_query": "주차 가능한 도서관",
        "current_step": "query_analysis",
        "context": {
            "user_location": [37.4979, 127.0276]  # 강남역
        },
        "chat_history": []
    }

    final_state = await workflow.ainvoke(initial_state)

    assert final_state["current_step"] == "completed"
    assert "주차" in final_state["final_response"]

    print("\n✅ 위치 기반 워크플로우 테스트 성공!")
```

**실행:**
```bash
pytest tests/integration/test_library_workflow.py -v -s
```

**체크리스트:**
- [ ] Workflow 픽스처 생성
- [ ] E2E 테스트 통과
- [ ] 위치 기반 테스트 통과
- [ ] 최종 응답 생성 확인

---

### ✅ Task 4.4: Day 4 Streamlit 점검 (30m)

**새 파일 생성:**
```python
# streamlit_checks/check_day4.py
import streamlit as st
import asyncio
from pathlib import Path
import sys

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.agents.library_agents import (
    LibraryQueryAnalyzer,
    LibraryRetriever,
    LibraryContentProcessor,
    LibraryResponseGenerator
)
from fastapi_server.core.workflow.library_workflow import LibraryWorkflowBuilder

st.set_page_config(page_title="Day 4 점검", page_icon="✅", layout="wide")
st.title("✅ Day 4: Multi-Agent 시스템 점검")

# 1. Agent 초기화 확인
st.header("1️⃣ Agent 초기화 확인")

agents_status = {}

async def initialize_agents():
    """모든 Agent 초기화"""

    # Vector Store
    vector_store = LibraryVectorStore()
    vector_store.load("data/vector_db/libraries")

    rag_service = LibraryRAGService(vector_store)

    # Agents
    agents = {
        "QueryAnalyzer": LibraryQueryAnalyzer(),
        "LibraryRetriever": LibraryRetriever(rag_service),
        "ContentProcessor": LibraryContentProcessor(),
        "ResponseGenerator": LibraryResponseGenerator()
    }

    for name, agent in agents.items():
        try:
            await agent.initialize({})
            agents_status[name] = "✅ 초기화 성공"
        except Exception as e:
            agents_status[name] = f"❌ 실패: {e}"

    return agents, rag_service

if st.button("🔄 Agent 초기화", type="primary"):
    with st.spinner("초기화 중..."):
        agents, rag_service = asyncio.run(initialize_agents())
        st.session_state['agents'] = agents
        st.session_state['rag_service'] = rag_service

    for name, status in agents_status.items():
        if "✅" in status:
            st.success(f"{name}: {status}")
        else:
            st.error(f"{name}: {status}")

# 2. 개별 Agent 테스트
if 'agents' in st.session_state:
    st.header("2️⃣ 개별 Agent 테스트")

    agents = st.session_state['agents']

    # QueryAnalyzer 테스트
    with st.expander("🔍 QueryAnalyzer 테스트"):
        test_query = st.text_input(
            "테스트 질의",
            value="아이랑 주말에 갈만한 도서관",
            key="qa_test"
        )

        if st.button("분석", key="qa_btn"):
            async def test_analyzer():
                from fastapi_server.core.agents.interfaces import QueryAnalysisInput

                input_data = QueryAnalysisInput(
                    query=test_query,
                    session_id="test"
                )

                result = await agents["QueryAnalyzer"].process(input_data)
                return result

            with st.spinner("분석 중..."):
                result = asyncio.run(test_analyzer())

            if result.is_success():
                output = result.get_data()
                st.success("✅ 분석 성공")

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("의도", output.intent)
                    st.metric("신뢰도", f"{output.confidence:.2f}")

                with col2:
                    st.write("**키워드:**", output.keywords)
                    st.write("**엔티티:**", output.entities)
            else:
                st.error(f"❌ 실패: {result.get_error()}")

    # LibraryRetriever 테스트
    with st.expander("📚 LibraryRetriever 테스트"):
        search_query = st.text_input(
            "검색 질의",
            value="강남구 도서관",
            key="retriever_test"
        )

        if st.button("검색", key="retriever_btn"):
            async def test_retriever():
                from fastapi_server.core.agents.interfaces import DocumentRetrievalInput

                input_data = DocumentRetrievalInput(
                    processed_query=search_query,
                    keywords=search_query.split(),
                    max_results=5
                )

                result = await agents["LibraryRetriever"].process(input_data)
                return result

            with st.spinner("검색 중..."):
                result = asyncio.run(test_retriever())

            if result.is_success():
                output = result.get_data()
                st.success(f"✅ {output.total_count}개 결과")

                for doc in output.documents[:3]:
                    st.write(f"**{doc.title}**")
                    st.caption(doc.content[:200])
            else:
                st.error(f"❌ 실패: {result.get_error()}")

# 3. 전체 Workflow 테스트
if 'agents' in st.session_state and 'rag_service' in st.session_state:
    st.header("3️⃣ 전체 Workflow 테스트")

    workflow_query = st.text_area(
        "사용자 질문",
        value="주차 가능하고 어린이 시설 있는 도서관 추천해줘",
        height=100
    )

    if st.button("🚀 Workflow 실행", type="primary", key="workflow_btn"):

        async def run_workflow():
            agents = st.session_state['agents']

            builder = LibraryWorkflowBuilder(
                query_analyzer=agents["QueryAnalyzer"],
                retriever=agents["LibraryRetriever"],
                processor=agents["ContentProcessor"],
                generator=agents["ResponseGenerator"]
            )

            workflow = builder.create_workflow()

            initial_state = {
                "session_id": "streamlit_test",
                "user_query": workflow_query,
                "current_step": "query_analysis",
                "context": {},
                "chat_history": []
            }

            final_state = await workflow.ainvoke(initial_state)
            return final_state

        with st.spinner("AI가 검색하고 응답을 생성하는 중..."):
            try:
                final_state = asyncio.run(run_workflow())

                if final_state["current_step"] == "completed":
                    st.success("✅ Workflow 완료!")

                    # 최종 응답
                    st.markdown("### 🤖 AI 응답")
                    st.markdown(final_state["final_response"])

                    # 후속 질문
                    if final_state.get("follow_up_questions"):
                        st.markdown("### 💡 후속 질문")
                        for q in final_state["follow_up_questions"]:
                            st.write(f"- {q}")

                    # 상세 정보
                    with st.expander("🔍 Workflow 상세 정보"):
                        st.json({
                            "검색 결과 수": len(final_state.get("search_results", [])),
                            "핵심 포인트": final_state.get("key_points", []),
                            "가독성 점수": final_state.get("readability_score"),
                            "신뢰도 점수": final_state.get("confidence_score")
                        })

                else:
                    st.error(f"❌ Workflow 실패: {final_state.get('error_message')}")

            except Exception as e:
                st.error(f"❌ 에러: {e}")
                import traceback
                st.code(traceback.format_exc())

# 4. 체크리스트
st.header("4️⃣ Day 4 완료 체크리스트")

checklist = [
    "LibraryQueryAnalyzer 구현",
    "LibraryRetriever 구현",
    "LibraryContentProcessor 구현",
    "LibraryResponseGenerator 구현",
    "모든 Agent 초기화 성공",
    "LibraryWorkflowBuilder 구현",
    "LangGraph 워크플로우 구축",
    "4개 노드 연결",
    "조건부 엣지 구현",
    "E2E Workflow 테스트 성공"
]

for item in checklist:
    st.checkbox(item, key=f"check_{item}")

if st.button("📊 Day 4 완료 보고"):
    st.balloons()
    st.success("""
    ✅ Day 4 완료!

    **완료 항목:**
    - 4개 Multi-Agent 구현
    - LangGraph Workflow 구축
    - Agent 간 State 전달
    - E2E 테스트 성공

    **다음 단계:**
    Day 5 - FastAPI 백엔드 API 개발
    """)
```

**실행:**
```bash
streamlit run streamlit_checks/check_day4.py
```

**체크리스트:**
- [ ] Agent 초기화 모두 성공
- [ ] QueryAnalyzer 테스트 통과
- [ ] LibraryRetriever 테스트 통과
- [ ] Workflow E2E 테스트 성공
- [ ] AI 응답 생성 확인
- [ ] 모든 체크리스트 완료

---

문서가 너무 길어져서 Day 5-7은 다음 파일로 작성하겠습니다. 계속 진행할까요?