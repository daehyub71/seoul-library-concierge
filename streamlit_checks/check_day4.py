import streamlit as st
import asyncio
from pathlib import Path
import sys
import os
import time

# 프로젝트 루트 설정
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 작업 디렉토리를 프로젝트 루트로 변경
os.chdir(project_root)

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService
from fastapi_server.core.workflow.library_workflow import LibraryWorkflow

st.set_page_config(page_title="Day 4 점검", page_icon="🤖", layout="wide")
st.title("🤖 Day 4: Multi-Agent 시스템 및 LangGraph Workflow 점검")

# 디버깅 정보
with st.expander("🔧 디버깅 정보"):
    st.write(f"**프로젝트 루트:** `{project_root}`")
    st.write(f"**현재 작업 디렉토리:** `{os.getcwd()}`")

# Vector Store 초기화
@st.cache_resource
def load_vector_store():
    """Vector Store 로드 (캐싱)"""
    try:
        vector_db_path = project_root / "data" / "vector_db" / "libraries"
        if not vector_db_path.exists():
            st.error(f"❌ Vector DB 없음: {vector_db_path}")
            return None

        vector_store = LibraryVectorStore()
        vector_store.load(str(vector_db_path))
        return vector_store
    except Exception as e:
        st.error(f"❌ Vector Store 로드 실패: {e}")
        return None

# RAG Service 및 Workflow 초기화
@st.cache_resource
def init_workflow(_vector_store):
    """Workflow 초기화 (캐싱)"""
    try:
        rag_service = LibraryRAGService(_vector_store)
        workflow = LibraryWorkflow(rag_service)
        return workflow
    except Exception as e:
        st.error(f"❌ Workflow 초기화 실패: {e}")
        return None

# 1. LangGraph 구조 시각화
st.header("1️⃣ LangGraph 구조 시각화")

vector_store = load_vector_store()

if vector_store:
    workflow = init_workflow(vector_store)

    if workflow:
        st.success("✅ Multi-Agent Workflow 로드 성공")

        # Mermaid 다이어그램
        st.subheader("📊 Workflow 다이어그램")
        mermaid_code = workflow.get_graph_visualization()
        st.code(mermaid_code, language="mermaid")

        # 그래프 구조 정보
        graph_dict = workflow.get_graph_dict()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🔵 Agent 노드")
            for node in graph_dict['nodes']:
                with st.container():
                    st.markdown(f"""
                    <div style="background-color: {node['color']}; padding: 10px; border-radius: 5px; margin-bottom: 10px;">
                        <strong>{node['name']}</strong><br>
                        {node['description']}
                    </div>
                    """, unsafe_allow_html=True)

        with col2:
            st.subheader("🔗 연결 관계")
            for edge in graph_dict['edges']:
                from_name = next(n['name'] for n in graph_dict['nodes'] if n['id'] == edge['from'])
                to_name = next(n['name'] for n in graph_dict['nodes'] if n['id'] == edge['to'])
                st.write(f"➡️  {from_name} → {to_name}")

# 2. Multi-Agent 실행 테스트
if vector_store and workflow:
    st.header("2️⃣ Multi-Agent 실행 테스트")

    # 테스트 쿼리 선택
    test_queries = [
        "강남구에 주차 가능한 어린이 도서관 알려줘",
        "주말에 열리는 도서관 찾아줘",
        "조용히 공부할 수 있는 곳 추천해줘",
        "서초구 근처 도서관 어디 있어?"
    ]

    query_option = st.selectbox(
        "테스트 질문 선택",
        ["직접 입력"] + test_queries
    )

    if query_option == "직접 입력":
        user_query = st.text_input("질문 입력", value="강남구 도서관 추천해줘")
    else:
        user_query = query_option

    # 위치 기반 검색 옵션
    use_location = st.checkbox("위치 기반 검색 사용")

    user_location = None
    max_distance = 5.0

    if use_location:
        col1, col2, col3 = st.columns(3)
        with col1:
            lat = st.number_input("위도", value=37.4979, format="%.4f")
        with col2:
            lon = st.number_input("경도", value=127.0276, format="%.4f")
        with col3:
            max_distance = st.number_input("반경 (km)", value=5.0, min_value=1.0, max_value=20.0)

        user_location = (lat, lon)

    if st.button("🚀 Multi-Agent 실행", type="primary"):
        st.subheader("⚙️ 실행 과정")

        # 프로그레스 바
        progress_bar = st.progress(0)
        status_text = st.empty()

        # 단계별 결과 표시 영역
        steps_container = st.container()

        async def run_workflow_with_display():
            """Workflow 실행 및 실시간 표시"""

            result = {}

            with st.spinner("Workflow 실행 중..."):
                # Workflow 실행
                start_time = time.time()

                try:
                    result = await workflow.run(
                        user_query=user_query,
                        user_location=user_location,
                        max_distance_km=max_distance
                    )
                    progress_bar.progress(100)

                except Exception as e:
                    st.error(f"❌ 실행 실패: {e}")
                    import traceback
                    st.code(traceback.format_exc())
                    return None

            return result

        # 비동기 실행
        result = asyncio.run(run_workflow_with_display())

        if result:
            st.success(f"✅ 실행 완료 (소요 시간: {result.get('execution_time', 0):.2f}초)")

            # 3. 실행 결과 표시
            st.header("3️⃣ 실행 결과")

            # 방문한 노드
            visited = result.get('visited_nodes', [])
            if visited:
                st.info(f"**방문한 노드:** {' → '.join(visited)}")

            # 탭으로 단계별 결과 표시
            tabs = st.tabs([
                "1️⃣ 질의 분석",
                "2️⃣ 검색 결과",
                "3️⃣ 가공된 컨텐츠",
                "4️⃣ 최종 응답"
            ])

            with tabs[0]:
                st.subheader("QueryAnalyzer 결과")
                col1, col2 = st.columns(2)

                with col1:
                    st.metric("의도 (Intent)", result.get('intent', 'N/A'))
                    st.metric("신뢰도", f"{result.get('confidence', 0):.2%}")

                with col2:
                    keywords = result.get('keywords', [])
                    if keywords:
                        st.write("**추출된 키워드:**")
                        st.write(", ".join(keywords))

                entities = result.get('entities', {})
                if entities:
                    st.write("**추출된 개체:**")
                    st.json(entities)

                filters = result.get('filters', {})
                if filters:
                    st.write("**검색 필터:**")
                    st.json(filters)

            with tabs[1]:
                st.subheader("LibraryRetriever 결과")

                doc_count = result.get('document_count', 0)
                search_strategy = result.get('search_strategy', 'N/A')

                st.metric("검색된 도서관 수", doc_count)
                st.info(f"검색 전략: **{search_strategy}**")

                documents = result.get('retrieved_documents', [])
                if documents:
                    for i, doc in enumerate(documents[:5], 1):
                        with st.expander(f"🏛️ {i}. {doc.metadata.get('library_name', 'N/A')}"):
                            st.text(doc.page_content[:300] + "...")
                            st.json(doc.metadata)

            with tabs[2]:
                st.subheader("ContentProcessor 결과")

                simplified = result.get('simplified_content', '')
                if simplified:
                    st.markdown("**시민 친화적 변환:**")
                    st.write(simplified)

                key_points = result.get('key_points', [])
                if key_points:
                    st.markdown("**핵심 포인트:**")
                    for point in key_points:
                        st.write(f"• {point}")

            with tabs[3]:
                st.subheader("ResponseGenerator 결과")

                final_response = result.get('final_response', '')
                if final_response:
                    st.markdown("**최종 응답:**")
                    st.markdown(final_response)

                confidence = result.get('response_confidence', 0)
                st.metric("응답 신뢰도", f"{confidence:.2%}")

                followups = result.get('suggested_followups', [])
                if followups:
                    st.markdown("**후속 질문 제안:**")
                    for i, q in enumerate(followups, 1):
                        st.write(f"{i}. {q}")

# 4. 성능 벤치마크
if vector_store and workflow:
    st.header("4️⃣ 성능 벤치마크")

    if st.button("⚡ 벤치마크 실행"):
        test_queries_bench = [
            "강남구 도서관",
            "어린이 시설",
            "주차 가능",
            "주말 운영",
            "조용한 곳"
        ]

        times = []
        progress = st.progress(0)
        status = st.empty()

        async def run_benchmark():
            for i, query in enumerate(test_queries_bench):
                status.text(f"테스트 중: {query}")
                start = time.time()

                try:
                    await workflow.run(user_query=query)
                    elapsed = time.time() - start
                    times.append(elapsed)
                except Exception as e:
                    st.warning(f"쿼리 '{query}' 실패: {e}")
                    times.append(0)

                progress.progress((i + 1) / len(test_queries_bench))

        asyncio.run(run_benchmark())

        progress.empty()
        status.empty()

        if times:
            avg_time = sum(times) / len(times)

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("평균 시간", f"{avg_time:.2f}초")
            with col2:
                st.metric("최소 시간", f"{min(times):.2f}초")
            with col3:
                st.metric("최대 시간", f"{max(times):.2f}초")

            if avg_time < 5:
                st.success("✅ 우수한 성능 (목표: <5초)")
            elif avg_time < 10:
                st.info("✅ 양호한 성능 (목표: <10초)")
            else:
                st.warning("⚠️  성능 개선 필요")

# 5. 체크리스트
st.header("5️⃣ Day 4 완료 체크리스트")

checklist = [
    "Multi-Agent 시스템 구현 (4개 Agent)",
    "LangGraph Workflow 구성",
    "Agent 간 상태 전달 구현",
    "QueryAnalyzer 작동",
    "LibraryRetriever 작동",
    "ContentProcessor 작동",
    "ResponseGenerator 작동",
    "Streamlit에서 그래프 시각화",
    "실행 과정 실시간 표시",
    "평균 응답 시간 < 10초"
]

completed_count = 0
for item in checklist:
    checked = st.checkbox(item, key=f"check_{item}")
    if checked:
        completed_count += 1

progress = completed_count / len(checklist)
st.progress(progress)
st.write(f"완료: {completed_count}/{len(checklist)} ({progress*100:.0f}%)")

if st.button("📊 Day 4 완료 보고"):
    if completed_count == len(checklist):
        st.balloons()
        st.success("""
        ✅ Day 4 완료!

        **완료 항목:**
        - Multi-Agent 시스템 구현 (4개 전문화된 Agent)
        - LangGraph 기반 Workflow
        - Streamlit에서 실시간 시각화
        - 성능 벤치마크

        **다음 단계:**
        Day 5 - FastAPI 통합 및 배포 준비
        """)
    else:
        st.warning(f"아직 {len(checklist) - completed_count}개 항목이 남았습니다!")

# Footer
st.divider()
if vector_store:
    stats = vector_store.get_stats()
    st.caption(f"""
📌 **프로젝트 정보**
- 프로젝트: 우리동네 도서관 컨시어지
- Multi-Agent: 4개 전문화된 AI Agent
- Workflow: LangGraph 기반 순차 실행
- Vector DB: {stats['index_size']:,}개 문서
- 개발 도구: Claude Code (Vibe Coding)
    """)
else:
    st.caption("Vector Store를 먼저 로드해주세요.")
