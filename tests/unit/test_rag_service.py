import pytest
from pathlib import Path
from langchain.schema import Document

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.core.services.rag_service import LibraryRAGService

@pytest.fixture
def vector_store():
    """Vector Store 픽스처"""
    store = LibraryVectorStore()

    # Vector DB가 존재하는지 확인
    vector_db_path = Path("data/vector_db/libraries")
    if not vector_db_path.exists():
        pytest.skip("Vector DB가 없습니다. 먼저 'python scripts/build_vector_db.py'를 실행하세요.")

    store.load(str(vector_db_path))
    return store

@pytest.fixture
def rag_service(vector_store):
    """RAG Service 픽스처"""
    return LibraryRAGService(vector_store)

@pytest.mark.asyncio
async def test_hybrid_search(rag_service):
    """하이브리드 검색 테스트"""
    results = await rag_service.hybrid_search(
        query="강남구 도서관",
        k=5
    )

    assert len(results) > 0
    assert all(isinstance(doc, Document) for doc in results)
    assert all(hasattr(doc, 'metadata') for doc in results)
    assert all(hasattr(doc, 'page_content') for doc in results)

@pytest.mark.asyncio
async def test_hybrid_search_with_keywords(rag_service):
    """키워드 포함 하이브리드 검색 테스트"""
    results = await rag_service.hybrid_search(
        query="도서관",
        keywords=["주차", "어린이"],
        k=5
    )

    assert len(results) > 0
    assert all(isinstance(doc, Document) for doc in results)

@pytest.mark.asyncio
async def test_location_search(rag_service):
    """위치 기반 검색 테스트"""
    # 강남역 좌표 (37.4979, 127.0276)
    results = await rag_service.search_with_location(
        query="어린이 도서관",
        user_location=(37.4979, 127.0276),
        max_distance_km=3.0,
        k=5
    )

    assert isinstance(results, list)

    if len(results) > 0:
        # 결과가 있는 경우 검증
        for result in results:
            assert 'document' in result
            assert 'distance_km' in result
            assert 'library_id' in result
            assert 'library_name' in result
            assert 'final_score' in result

            # 거리 제약 검증
            assert result['distance_km'] <= 3.0
            assert result['distance_km'] >= 0

def test_calculate_distance(rag_service):
    """Haversine 거리 계산 테스트"""
    # 서울시청 (37.5665, 126.9780)
    # 강남역 (37.4979, 127.0276)
    distance = rag_service._calculate_distance(
        (37.5665, 126.9780),
        (37.4979, 127.0276)
    )

    # 대략 7-8km 정도 예상
    assert 6.0 < distance < 9.0

def test_get_doc_id(rag_service):
    """Document ID 추출 테스트"""
    doc = Document(
        page_content="테스트 내용",
        metadata={'library_id': 'test_123'}
    )

    doc_id = rag_service._get_doc_id(doc)
    assert doc_id == 'test_123'

    # library_id가 없는 경우
    doc_no_id = Document(
        page_content="테스트 내용",
        metadata={}
    )

    doc_id_fallback = rag_service._get_doc_id(doc_no_id)
    assert isinstance(doc_id_fallback, int)  # id(doc) 반환

def test_reciprocal_rank_fusion(rag_service):
    """RRF 알고리즘 테스트"""
    # 테스트용 Document 생성
    docs = [
        Document(page_content=f"내용 {i}", metadata={'library_id': f'lib_{i}'})
        for i in range(5)
    ]

    vector_results = [(doc, 1.0 - i*0.1) for i, doc in enumerate(docs[:3])]
    keyword_results = docs[2:5]

    merged = rag_service._reciprocal_rank_fusion(
        vector_results,
        keyword_results,
        k=5
    )

    assert len(merged) <= 5
    assert all(isinstance(doc, Document) for doc in merged)
    # lib_2는 양쪽 결과에 모두 있으므로 높은 순위여야 함
    assert merged[0].metadata['library_id'] == 'lib_2'
