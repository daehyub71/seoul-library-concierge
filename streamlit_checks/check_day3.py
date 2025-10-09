import streamlit as st
import asyncio
from pathlib import Path
import sys
import os

# 프로젝트 루트 설정
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 작업 디렉토리를 프로젝트 루트로 변경 (중요!)
os.chdir(project_root)

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

st.set_page_config(page_title="Day 3 점검", page_icon="✅", layout="wide")
st.title("✅ Day 3: Vector DB 및 RAG 시스템 점검")

# 디버깅 정보
with st.expander("🔧 디버깅 정보 (문제 발생 시 확인)"):
    st.write(f"**프로젝트 루트:** `{project_root}`")
    st.write(f"**현재 작업 디렉토리:** `{os.getcwd()}`")
    st.write(f"**Vector DB 경로:** `{project_root / 'data' / 'vector_db' / 'libraries'}`")

# 1. Vector Store 확인
st.header("1️⃣ Vector Store 확인")

# 프로젝트 루트 기준으로 절대 경로 사용
vector_db_path = project_root / "data" / "vector_db" / "libraries"

if vector_db_path.exists():
    st.success(f"✅ Vector DB 존재: {vector_db_path}")

    # 파일 목록 확인
    files = list(vector_db_path.glob("*"))
    if files:
        st.info(f"📁 파일 목록: {', '.join([f.name for f in files])}")

    try:
        with st.spinner("Vector Store 로드 중..."):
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
        with st.expander("상세 에러 메시지"):
            import traceback
            st.code(traceback.format_exc())
        vector_store = None

else:
    st.error(f"❌ Vector DB 없음: {vector_db_path}")
    st.info("'python scripts/build_vector_db.py'를 실행하세요.")

    # 디렉토리 존재 확인
    data_dir = project_root / "data"
    vector_db_dir = project_root / "data" / "vector_db"

    with st.expander("디렉토리 구조 확인"):
        st.write(f"- `data/` 존재: {data_dir.exists()}")
        st.write(f"- `data/vector_db/` 존재: {vector_db_dir.exists()}")
        st.write(f"- `data/vector_db/libraries/` 존재: {vector_db_path.exists()}")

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
            try:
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
                            content = doc.page_content
                            st.text(content[:300] + "..." if len(content) > 300 else content)

                        with col_b:
                            st.markdown("**메타데이터:**")
                            st.json(doc.metadata)

            except Exception as e:
                st.error(f"❌ 검색 실패: {e}")
                with st.expander("상세 에러 메시지"):
                    import traceback
                    st.code(traceback.format_exc())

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
            try:
                rag_results = asyncio.run(run_rag_search())

                st.success(f"✅ {len(rag_results)}개 결과 (하이브리드 검색)")

                for idx, doc in enumerate(rag_results, 1):
                    with st.expander(f"{idx}. {doc.metadata.get('library_name', 'N/A')}"):
                        content = doc.page_content
                        st.text(content[:200] + "..." if len(content) > 200 else content)
                        st.json(doc.metadata)

            except Exception as e:
                st.error(f"❌ RAG 검색 실패: {e}")
                with st.expander("상세 에러 메시지"):
                    import traceback
                    st.code(traceback.format_exc())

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
            try:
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
                else:
                    st.info("검색 결과가 없습니다. 검색 반경을 늘려보세요.")

            except Exception as e:
                st.error(f"❌ 위치 검색 실패: {e}")
                with st.expander("상세 에러 메시지"):
                    import traceback
                    st.code(traceback.format_exc())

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
        status_text = st.empty()

        try:
            for idx, query in enumerate(queries):
                status_text.text(f"검색 중: {query}")
                start = time.time()
                results = vector_store.similarity_search(query, k=10)
                elapsed = time.time() - start

                times.append(elapsed)
                progress_bar.progress((idx + 1) / len(queries))

            progress_bar.empty()
            status_text.empty()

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

        except Exception as e:
            st.error(f"❌ 벤치마크 실패: {e}")
            with st.expander("상세 에러 메시지"):
                import traceback
                st.code(traceback.format_exc())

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

completed_count = 0
for item in checklist:
    checked = st.checkbox(item, key=f"check_{item}")
    if checked:
        completed_count += 1

# 진행률 표시
progress = completed_count / len(checklist)
st.progress(progress)
st.write(f"완료: {completed_count}/{len(checklist)} ({progress*100:.0f}%)")

if st.button("📊 Day 3 완료 보고"):
    if completed_count == len(checklist):
        st.balloons()
        st.success("""
        ✅ Day 3 완료!

        **완료 항목:**
        - FAISS Vector DB 구축 (1,215개 도서관)
        - RAG 하이브리드 검색 시스템 (Vector + Keyword)
        - 위치 기반 검색 (Haversine 거리 계산)
        - 성능 벤치마크

        **다음 단계:**
        Day 4 - Multi-Agent 시스템 구현
        """)
    else:
        st.warning(f"아직 {len(checklist) - completed_count}개 항목이 남았습니다!")
        st.info("모든 체크리스트를 완료한 후 다시 시도해주세요.")

# Footer
st.divider()
if vector_store:
    stats = vector_store.get_stats()
    st.caption(f"""
📌 **프로젝트 정보**
- 프로젝트: 우리동네 도서관 컨시어지
- Vector DB 크기: {stats['index_size']:,}개 문서 (dimension: {stats['dimension']})
- 검색 방식: FAISS + Azure OpenAI Embeddings (text-embedding-3-large)
- 개발 도구: Claude Code (Vibe Coding)
    """)
else:
    st.caption("Vector Store를 먼저 로드해주세요.")
