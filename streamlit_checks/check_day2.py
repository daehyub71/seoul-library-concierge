"""
Day 2 점검 앱

데이터 수집 및 전처리 상태 점검
"""

import streamlit as st
import asyncio
import sys
import json
from pathlib import Path
from datetime import datetime

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient
from fastapi_server.services.data_processor import LibraryDataProcessor

st.set_page_config(
    page_title="Day 2 점검",
    page_icon="✅",
    layout="wide"
)

st.title("✅ Day 2: 데이터 수집 및 전처리 점검")
st.markdown("---")

# 1. 데이터 수집 상태 확인
st.header("1️⃣ 데이터 수집 상태")

raw_data_dir = Path("data/raw")
latest_raw = raw_data_dir / "latest.json"

if latest_raw.exists():
    st.success(f"✅ 최신 원본 데이터 파일 존재: {latest_raw}")

    with open(latest_raw, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)

    # 통계 표시
    col1, col2, col3 = st.columns(3)

    total_items = sum(len(items) for items in raw_data.values())

    with col1:
        st.metric("총 카테고리", len(raw_data))
    with col2:
        st.metric("총 데이터", f"{total_items:,}개")
    with col3:
        metadata_file = raw_data_dir / "metadata.json"
        if metadata_file.exists():
            with open(metadata_file, 'r') as f:
                metadata = json.load(f)
                collected_at = metadata.get('collected_at', 'N/A')
                st.metric("수집 시간", collected_at[:19] if collected_at != 'N/A' else 'N/A')

    # 카테고리별 상세
    st.subheader("📊 카테고리별 데이터")

    categories_data = []
    for category, items in raw_data.items():
        categories_data.append({
            "카테고리": category,
            "데이터 수": len(items),
            "상태": "✅" if len(items) > 0 else "⚠️"
        })

    st.dataframe(categories_data, use_container_width=True)

    # 샘플 데이터 표시
    st.subheader("🔍 샘플 데이터")
    selected_category = st.selectbox(
        "카테고리 선택",
        options=list(raw_data.keys())
    )

    if selected_category and raw_data[selected_category]:
        st.json(raw_data[selected_category][0])

else:
    st.error("❌ 원본 데이터 파일이 없습니다. 먼저 데이터를 수집하세요.")
    st.code("python scripts/collect_data.py", language="bash")

st.markdown("---")

# 2. 데이터 수집 실행
st.header("2️⃣ 데이터 수집 실행")

st.markdown("""
Seoul Open API에서 15개 엔드포인트 데이터를 수집합니다.
""")

if st.button("🔄 데이터 수집 시작", type="primary", use_container_width=True):
    progress_bar = st.progress(0)
    status_text = st.empty()

    async def collect_data():
        async with SeoulOpenAPIClient() as client:
            status_text.text("🔍 Seoul Open API에서 데이터 수집 중...")
            progress_bar.progress(0.3)

            all_data = await client.collect_all_data()

            progress_bar.progress(0.7)
            status_text.text("💾 데이터 저장 중...")

            # 저장
            data_dir = Path("data/raw")
            data_dir.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = data_dir / f"seoul_data_{timestamp}.json"

            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, ensure_ascii=False, indent=2)

            latest_file = data_dir / "latest.json"
            with open(latest_file, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, ensure_ascii=False, indent=2)

            # 메타데이터
            total_count = sum(len(items) for items in all_data.values())
            metadata = {
                "collected_at": datetime.now().isoformat(),
                "total_items": total_count,
                "categories": {cat: len(items) for cat, items in all_data.items()}
            }

            metadata_file = data_dir / "metadata.json"
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)

            progress_bar.progress(1.0)
            status_text.text("✅ 데이터 수집 완료!")

            return all_data, total_count

    result, total = asyncio.run(collect_data())

    st.success(f"🎉 데이터 수집 완료! 총 {total:,}개 항목")
    st.info("페이지를 새로고침하여 최신 데이터를 확인하세요.")

st.markdown("---")

# 3. 데이터 전처리 상태
st.header("3️⃣ 데이터 전처리 상태")

processed_data_dir = Path("data/processed")
latest_processed = processed_data_dir / "latest.json"

if latest_processed.exists():
    st.success(f"✅ 전처리된 데이터 파일 존재: {latest_processed}")

    with open(latest_processed, 'r', encoding='utf-8') as f:
        processed_data = json.load(f)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("도서관", f"{len(processed_data.get('libraries', [])):,}개")
    with col2:
        st.metric("도서", f"{len(processed_data.get('books', [])):,}개")
    with col3:
        st.metric("프로그램", f"{len(processed_data.get('programs', [])):,}개")
    with col4:
        st.metric("문서 청크", f"{len(processed_data.get('documents', [])):,}개")

    # 샘플 표시
    tab1, tab2, tab3, tab4 = st.tabs(["도서관", "도서", "프로그램", "문서 청크"])

    with tab1:
        if processed_data.get('libraries'):
            st.json(processed_data['libraries'][0])

    with tab2:
        if processed_data.get('books'):
            st.json(processed_data['books'][0])

    with tab3:
        if processed_data.get('programs'):
            st.json(processed_data['programs'][0])

    with tab4:
        if processed_data.get('documents'):
            st.json(processed_data['documents'][0])

else:
    st.warning("⚠️ 전처리된 데이터가 없습니다. 전처리를 실행하세요.")

st.markdown("---")

# 4. 데이터 전처리 실행
st.header("4️⃣ 데이터 전처리 실행")

st.markdown("""
수집된 원본 데이터를 정제하여 구조화된 모델로 변환하고 RAG용 문서 청크를 생성합니다.
""")

if st.button("⚙️ 데이터 전처리 시작", type="primary", use_container_width=True):
    if not latest_raw.exists():
        st.error("❌ 원본 데이터가 없습니다. 먼저 데이터를 수집하세요.")
    else:
        with st.spinner("데이터 전처리 중..."):
            with open(latest_raw, 'r', encoding='utf-8') as f:
                raw_data = json.load(f)

            processor = LibraryDataProcessor()
            processed_data = processor.process_raw_data(raw_data)

            # 저장
            output_dir = Path("data/processed")
            output_dir.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = output_dir / f"processed_{timestamp}.json"

            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(processed_data, f, ensure_ascii=False, indent=2)

            latest_file = output_dir / "latest.json"
            with open(latest_file, 'w', encoding='utf-8') as f:
                json.dump(processed_data, f, ensure_ascii=False, indent=2)

        st.success("✅ 데이터 전처리 완료!")
        st.info("페이지를 새로고침하여 전처리 결과를 확인하세요.")

st.markdown("---")

# 5. 체크리스트
st.header("5️⃣ Day 2 완료 체크리스트")

checklist_items = [
    "15개 Seoul API 메서드 모두 구현 확인",
    "데이터 수집 스크립트 작성 (scripts/collect_data.py)",
    "데이터 수집 실행 성공",
    "data/raw/latest.json 파일 생성 확인",
    "Library 모델 정의 (fastapi_server/models/library.py)",
    "Book 모델 정의 (fastapi_server/models/book.py)",
    "Program 모델 정의 (fastapi_server/models/program.py)",
    "데이터 전처리 파이프라인 구현 (data_processor.py)",
    "데이터 전처리 실행 성공",
    "data/processed/latest.json 파일 생성 확인",
    "문서 청크 생성 확인 (RAG용)",
]

col1, col2 = st.columns(2)

for idx, item in enumerate(checklist_items):
    target_col = col1 if idx < len(checklist_items) // 2 else col2
    with target_col:
        st.checkbox(item, key=f"check_{idx}")

st.markdown("---")

# 6. 완료 보고
st.header("6️⃣ 완료 보고")

if st.button("🎯 Day 2 완료!", type="primary", use_container_width=True):
    st.balloons()

    st.success("""
    ### ✅ Day 2 완료!

    **완료 항목:**
    - ✅ Seoul Open API 데이터 수집 (15개 엔드포인트)
    - ✅ 데이터 모델 정의 (Library, Book, Program)
    - ✅ 데이터 전처리 파이프라인
    - ✅ RAG용 문서 청크 생성

    **수집 데이터:**
    """)

    if latest_raw.exists():
        with open(latest_raw, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        total = sum(len(items) for items in raw_data.values())
        st.info(f"📊 원본 데이터: {total:,}개")

    if latest_processed.exists():
        with open(latest_processed, 'r', encoding='utf-8') as f:
            processed_data = json.load(f)
        st.info(f"""
        📊 전처리 데이터:
        - 도서관: {len(processed_data.get('libraries', [])):,}개
        - 도서: {len(processed_data.get('books', [])):,}개
        - 프로그램: {len(processed_data.get('programs', [])):,}개
        - 문서 청크: {len(processed_data.get('documents', [])):,}개
        """)

    st.success("""
    **다음 단계:**
    📌 Day 3 - Vector DB 구축 및 RAG 시스템
    - Vector Store 구현
    - Embedding 생성 및 저장
    - RAG 서비스 구현
    - 하이브리드 검색 (Vector + Keyword)
    - Day 3 점검 앱 실행
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p>Seoul Library Concierge - Day 2 점검 앱</p>
    <p>데이터 수집 및 전처리 완료 여부를 확인하세요</p>
</div>
""", unsafe_allow_html=True)
