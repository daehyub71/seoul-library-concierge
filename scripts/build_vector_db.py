import json
import asyncio
from pathlib import Path
import sys

# 프로젝트 루트를 sys.path에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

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
