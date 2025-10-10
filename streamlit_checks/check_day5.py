import streamlit as st
import httpx
from pathlib import Path
import sys
import os

# 프로젝트 루트 경로 설정
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
os.chdir(project_root)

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
        python3 main.py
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
