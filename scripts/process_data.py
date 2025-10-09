import json
from pathlib import Path
import sys
from datetime import datetime

# 프로젝트 루트를 sys.path에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def create_page_content(library: dict) -> str:
    """도서관 데이터로부터 검색 가능한 텍스트 생성"""

    parts = []

    # 기본 정보
    parts.append(f"도서관명: {library['name']}")
    parts.append(f"유형: {library['type']}")
    parts.append(f"지역: {library['district']}")
    parts.append(f"주소: {library['address']}")

    # 연락처
    if library.get('phone'):
        parts.append(f"전화: {library['phone']}")
    if library.get('website'):
        parts.append(f"홈페이지: {library['website']}")

    # 운영 시간
    if library.get('raw_data', {}).get('OP_TIME'):
        parts.append(f"운영시간: {library['raw_data']['OP_TIME']}")

    # 휴관일
    if library.get('raw_data', {}).get('FDRM_CLOSE_DATE'):
        parts.append(f"휴관일: {library['raw_data']['FDRM_CLOSE_DATE']}")

    # 시설 정보
    facilities = []
    if library.get('has_parking'):
        facilities.append("주차 가능")
    if library.get('has_children_section'):
        facilities.append("어린이실")
    if library.get('facilities'):
        facilities.extend(library['facilities'])

    if facilities:
        parts.append(f"시설: {', '.join(facilities)}")

    # 장서 수
    if library.get('collections_count'):
        parts.append(f"장서 수: {library['collections_count']}권")

    return "\n".join(parts)

def create_metadata(library: dict) -> dict:
    """메타데이터 생성"""

    metadata = {
        'library_id': library['id'],
        'library_name': library['name'],
        'type': library['type'],
        'district': library['district'],
        'address': library['address'],
        'location': [library['latitude'], library['longitude']],
        'phone': library.get('phone', ''),
        'website': library.get('website', ''),
        'has_parking': library.get('has_parking', False),
        'has_children_section': library.get('has_children_section', False),
    }

    # 운영 시간 정보
    if library.get('raw_data', {}).get('OP_TIME'):
        metadata['operating_hours'] = library['raw_data']['OP_TIME']

    # 휴관일 정보
    if library.get('raw_data', {}).get('FDRM_CLOSE_DATE'):
        metadata['closed_days'] = library['raw_data']['FDRM_CLOSE_DATE']

    return metadata

def main():
    print("🚀 데이터 전처리 시작...\n")

    # 1. 원본 데이터 로드
    raw_data_path = Path("data/processed/latest.json")

    if not raw_data_path.exists():
        print(f"❌ 원본 데이터 없음: {raw_data_path}")
        print("먼저 'python scripts/collect_data.py'를 실행하세요.")
        return

    with open(raw_data_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    libraries = data.get('libraries', [])
    print(f"📂 원본 데이터 로드: {len(libraries)}개 도서관")

    if not libraries:
        print("❌ 도서관 데이터가 없습니다")
        return

    # 2. Document 형식으로 변환
    documents = []

    for library in libraries:
        try:
            doc = {
                'page_content': create_page_content(library),
                'metadata': create_metadata(library)
            }
            documents.append(doc)
        except Exception as e:
            print(f"⚠️  {library.get('name', 'Unknown')} 처리 실패: {e}")
            continue

    print(f"✅ 전처리 완료: {len(documents)}개 문서 생성")

    # 3. 저장
    output_data = {
        'documents': documents,
        'metadata': {
            'total_documents': len(documents),
            'processed_at': datetime.now().isoformat(),
            'source_file': str(raw_data_path)
        }
    }

    output_path = Path("data/processed/libraries_processed.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"💾 저장 완료: {output_path}")

    # 4. 샘플 출력
    if documents:
        print(f"\n📄 샘플 Document (첫 번째):")
        sample = documents[0]
        print(f"   도서관: {sample['metadata']['library_name']}")
        print(f"   Content (일부):")
        content_preview = sample['page_content'][:200].replace('\n', '\n   ')
        print(f"   {content_preview}...")

if __name__ == "__main__":
    main()
