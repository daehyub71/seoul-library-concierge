"""
Day 1 점검 앱

환경 설정 및 Seoul Open API 연동 점검
"""

import streamlit as st
import asyncio
import sys
from pathlib import Path
from datetime import datetime

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient
from fastapi_server.core.config import get_settings

st.set_page_config(
    page_title="Day 1 점검",
    page_icon="✅",
    layout="wide"
)

st.title("✅ Day 1: 환경 설정 및 API 연동 점검")
st.markdown("---")

# 1. 환경변수 점검
st.header("1️⃣ 환경변수 점검")

try:
    settings = get_settings()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🔵 Azure OpenAI")

        if settings.AZURE_OPENAI_ENDPOINT:
            st.success(f"✅ ENDPOINT: {settings.AZURE_OPENAI_ENDPOINT[:40]}...")
        else:
            st.error("❌ AZURE_OPENAI_ENDPOINT 미설정")

        if settings.AZURE_OPENAI_API_KEY:
            st.success(f"✅ API_KEY: {settings.AZURE_OPENAI_API_KEY[:10]}...")
        else:
            st.error("❌ AZURE_OPENAI_API_KEY 미설정")

        if settings.AZURE_OPENAI_DEPLOYMENT_GPT4O:
            st.success(f"✅ GPT-4O: {settings.AZURE_OPENAI_DEPLOYMENT_GPT4O}")
        else:
            st.warning("⚠️ GPT-4O 배포명 미설정")

        if settings.AZURE_OPENAI_DEPLOYMENT_EMBEDDING:
            st.success(f"✅ Embedding: {settings.AZURE_OPENAI_DEPLOYMENT_EMBEDDING}")
        else:
            st.warning("⚠️ Embedding 배포명 미설정")

    with col2:
        st.subheader("🟢 Seoul Open API")

        if settings.SEOUL_API_KEY:
            st.success(f"✅ SEOUL_API_KEY: {settings.SEOUL_API_KEY[:15]}...")
        else:
            st.error("❌ SEOUL_API_KEY 미설정")

        if settings.SEOUL_API_BASE_URL:
            st.success(f"✅ BASE_URL: {settings.SEOUL_API_BASE_URL}")
        else:
            st.error("❌ SEOUL_API_BASE_URL 미설정")

        st.info(f"📌 Environment: {settings.ENVIRONMENT}")
        st.info(f"📌 Log Level: {settings.LOG_LEVEL}")

except Exception as e:
    st.error(f"❌ 환경변수 로드 실패: {e}")
    st.stop()

st.markdown("---")

# 2. Seoul Open API 연동 테스트
st.header("2️⃣ Seoul Open API 연동 테스트")

st.markdown("""
15개 Seoul Open API 엔드포인트 연결 상태를 확인합니다.
- 공공도서관, 작은도서관, 장애인도서관 등 도서관 정보
- 신간/인기 도서 정보
- 강좌/프로그램 정보
""")

if st.button("🔍 API 테스트 실행", type="primary", use_container_width=True):

    progress_bar = st.progress(0)
    status_text = st.empty()

    async def test_apis():
        """API 테스트 실행"""
        client = SeoulOpenAPIClient()
        results = {}

        api_tests = [
            ("public_libraries", "공공도서관", client.get_public_libraries),
            ("small_libraries", "작은도서관", client.get_small_libraries),
            ("disabled_libraries", "장애인도서관", client.get_disabled_libraries),
            ("school_libraries", "학교도서관", client.get_school_libraries),
            ("book_stores", "책방(서점)", client.get_book_stores),
            ("programs", "도서관 강좌", client.get_library_programs),
            ("new_books", "신간 도서", client.get_new_books),
            ("popular_books", "인기 도서", client.get_popular_books),
            ("collections", "소장자료", client.get_library_collections),
            ("smart_collections", "스마트도서관 소장자료", client.get_smart_library_collections),
            ("schedules", "도서관 일정", client.get_library_schedules),
            ("toy_libraries", "장난감 도서관", client.get_toy_libraries),
            ("member_stats", "회원 통계", client.get_member_statistics),
            ("operating_hours", "운영 시간", client.get_operating_hours),
            ("seoul_card", "서울시민카드 시설", client.get_seoul_card_facilities),
        ]

        try:
            for idx, (key, name, api_func) in enumerate(api_tests):
                progress = (idx + 1) / len(api_tests)
                progress_bar.progress(progress)
                status_text.text(f"🔍 {name} 조회 중... ({idx + 1}/{len(api_tests)})")

                try:
                    data = await api_func()
                    results[key] = {
                        "name": name,
                        "success": True,
                        "count": len(data),
                        "data": data[:3] if data else [],  # 샘플 3개만 저장
                        "error": None
                    }
                except Exception as e:
                    results[key] = {
                        "name": name,
                        "success": False,
                        "count": 0,
                        "data": [],
                        "error": str(e)
                    }

            return results

        finally:
            await client.close()
            progress_bar.empty()
            status_text.empty()

    # 비동기 실행
    results = asyncio.run(test_apis())

    # 결과 표시
    st.markdown("---")
    st.subheader("📊 테스트 결과")

    success_count = sum(1 for r in results.values() if r["success"])
    total_count = len(results)
    total_items = sum(r["count"] for r in results.values())

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("성공한 API", f"{success_count} / {total_count}")
    with col2:
        st.metric("실패한 API", f"{total_count - success_count}")
    with col3:
        st.metric("총 수집 데이터", f"{total_items:,}개")

    # 성공률 계산
    success_rate = (success_count / total_count * 100) if total_count > 0 else 0

    if success_rate == 100:
        st.success(f"🎉 모든 API 연결 성공! ({success_count}/{total_count})")
    elif success_rate >= 80:
        st.warning(f"⚠️ 일부 API 연결 실패 ({success_count}/{total_count})")
    else:
        st.error(f"❌ 다수 API 연결 실패 ({success_count}/{total_count})")

    # 상세 결과
    st.markdown("---")
    st.subheader("📋 상세 결과")

    for key, result in results.items():
        with st.expander(
            f"{'✅' if result['success'] else '❌'} {result['name']} - {result['count']}개",
            expanded=not result['success']
        ):
            if result['success']:
                st.success(f"데이터 {result['count']}개 수집 성공")
                if result['data']:
                    st.json(result['data'][0])
            else:
                st.error(f"에러: {result['error']}")

    # 세션 상태에 저장
    st.session_state['api_test_results'] = results
    st.session_state['api_test_time'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

st.markdown("---")

# 3. 체크리스트
st.header("3️⃣ Day 1 완료 체크리스트")

checklist_items = [
    "프로젝트 복제 및 이름 변경",
    "가상환경 생성 및 활성화",
    "의존성 설치 완료 (requirements.txt)",
    "환경변수 설정 (.env 파일 생성)",
    "Azure OpenAI 키 등록",
    "Seoul Open API 키 발급 및 등록",
    "fastapi_server/core/config.py 구현",
    "fastapi_server/services/seoul_api_client.py 구현",
    "15개 API 메서드 모두 구현",
    "scripts/test_seoul_api.py 작성",
    "API 연결 테스트 성공 (최소 12개 이상)",
]

col1, col2 = st.columns(2)

for idx, item in enumerate(checklist_items):
    target_col = col1 if idx < len(checklist_items) // 2 else col2
    with target_col:
        st.checkbox(item, key=f"check_{idx}")

st.markdown("---")

# 4. 완료 보고
st.header("4️⃣ 완료 보고")

if st.button("🎯 Day 1 완료!", type="primary", use_container_width=True):
    st.balloons()

    st.success("""
    ### ✅ Day 1 완료!

    **완료 항목:**
    - ✅ 프로젝트 환경 설정
    - ✅ Azure OpenAI 설정
    - ✅ Seoul Open API 연동
    - ✅ API 클라이언트 기본 구조 (15개 메서드)
    - ✅ 테스트 스크립트 작성
    - ✅ Streamlit 점검 앱 작성

    **다음 단계:**
    📌 Day 2 - 데이터 수집 및 전처리 파이프라인 구축
    - 데이터 수집 스크립트 (`scripts/collect_data.py`)
    - 데이터 모델 정의 (`fastapi_server/models/`)
    - 데이터 전처리 파이프라인 (`fastapi_server/services/data_processor.py`)
    - Day 2 점검 앱 실행
    """)

    # 결과 요약
    if 'api_test_results' in st.session_state:
        results = st.session_state['api_test_results']
        test_time = st.session_state.get('api_test_time', 'N/A')

        st.info(f"""
        **테스트 결과 요약** (테스트 시간: {test_time})
        - 성공: {sum(1 for r in results.values() if r["success"])}개
        - 총 데이터: {sum(r["count"] for r in results.values()):,}개
        """)

st.markdown("---")

# Footer
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p>Seoul Library Concierge - Day 1 점검 앱</p>
    <p>환경 설정 및 API 연동 완료 여부를 확인하세요</p>
</div>
""", unsafe_allow_html=True)
