"""
데이터 전처리 프로세서

Seoul Open API 원본 데이터를 정제하여 모델로 변환하고 Document 청크 생성
"""

from typing import List, Dict, Any, Optional
import re
import json
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from fastapi_server.models.library import Library, LibraryType
from fastapi_server.models.book import Book
from fastapi_server.models.program import Program


class LibraryDataProcessor:
    """도서관 데이터 전처리"""

    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def process_raw_data(self, raw_data: Dict[str, List[Dict]]) -> Dict[str, Any]:
        """
        원본 데이터 전처리

        Args:
            raw_data: Seoul Open API 원본 데이터

        Returns:
            전처리된 데이터 (libraries, books, programs, documents)
        """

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

        # 장난감도서관
        for item in raw_data.get('toy_libraries', []):
            lib = self._parse_library(item, LibraryType.TOY)
            if lib:
                libraries.append(lib)

        # 서점
        for item in raw_data.get('book_stores', []):
            lib = self._parse_library(item, LibraryType.BOOK_STORE)
            if lib:
                libraries.append(lib)

        processed['libraries'] = [lib.model_dump(mode='json') for lib in libraries]

        # 2. 도서 데이터 처리
        books = []

        # 신간 도서
        for item in raw_data.get('new_books', []):
            book = self._parse_book(item, is_new=True)
            if book:
                books.append(book)

        # 인기 도서
        for item in raw_data.get('popular_books', []):
            book = self._parse_book(item, is_popular=True)
            if book:
                books.append(book)

        processed['books'] = [book.model_dump(mode='json') for book in books]

        # 3. 프로그램 데이터 처리
        programs = []
        for item in raw_data.get('programs', []):
            program = self._parse_program(item)
            if program:
                programs.append(program)

        processed['programs'] = [prog.model_dump(mode='json') for prog in programs]

        # 4. Document 청크 생성 (RAG용)
        documents = []
        for lib in libraries:
            docs = self._library_to_documents(lib)
            documents.extend(docs)

        processed['documents'] = [
            {"page_content": doc.page_content, "metadata": doc.metadata}
            for doc in documents
        ]

        print(f"✅ 전처리 완료:")
        print(f"   도서관: {len(libraries)}개")
        print(f"   도서: {len(books)}개")
        print(f"   프로그램: {len(programs)}개")
        print(f"   문서 청크: {len(documents)}개")

        return processed

    def _parse_library(self, raw: Dict, lib_type: LibraryType) -> Optional[Library]:
        """원본 데이터 → Library 모델 변환"""
        try:
            # 필드명은 실제 API 응답에 맞춰 조정
            lib_id = raw.get('LBRRY_SEQ_NO') or raw.get('CODE') or raw.get('FCLTY_NM', '')
            lib_name = raw.get('LBRRY_NAME') or raw.get('FCLTY_NM') or raw.get('NAME', '')

            if not lib_name:
                return None

            # 주소 추출 (여러 필드명 시도)
            address = (
                raw.get('ADRES') or
                raw.get('ADDRESS') or
                raw.get('FCLTY_LA') or
                raw.get('RDNMADR', '')
            )

            # 좌표 추출
            lat = self._parse_float(
                raw.get('XCNTS') or
                raw.get('LAT') or
                raw.get('WGS84_LAT') or
                raw.get('LA')
            )
            lon = self._parse_float(
                raw.get('YDNTS') or
                raw.get('LON') or
                raw.get('WGS84_LOT') or
                raw.get('LO')
            )

            return Library(
                id=f"{lib_type.value}_{lib_id}",
                name=lib_name,
                type=lib_type,
                address=address,
                district=self._extract_district(address),
                latitude=lat,
                longitude=lon,
                phone=raw.get('TEL_NO') or raw.get('PHONE') or raw.get('REPRSNT_TELNO'),
                website=raw.get('HMPG_URL') or raw.get('HOMEPAGE') or raw.get('HMPG_ADRES'),
                facilities=self._parse_facilities(raw),
                has_parking="주차" in str(raw),
                has_children_section="어린이" in str(raw),
                collections_count=self._parse_int(raw.get('BOOK_CO') or raw.get('BOOK_COUNT')),
                raw_data=raw
            )
        except Exception as e:
            print(f"⚠️  도서관 파싱 실패: {e}")
            return None

    def _parse_book(
        self,
        raw: Dict,
        is_new: bool = False,
        is_popular: bool = False
    ) -> Optional[Book]:
        """원본 데이터 → Book 모델 변환"""
        try:
            book_id = raw.get('BOOK_ID') or raw.get('ISBN') or raw.get('TITLE', '')
            title = raw.get('TITLE_NM') or raw.get('TITLE') or raw.get('BOOK_NM', '')

            if not title:
                return None

            return Book(
                id=str(book_id),
                title=title,
                author=raw.get('AUTHOR_NM') or raw.get('AUTHOR'),
                publisher=raw.get('PUBLISHER_NM') or raw.get('PUBLISHER'),
                published_date=raw.get('PUBLSHNG_DE') or raw.get('PUBLISH_DATE'),
                isbn=raw.get('ISBN'),
                category=raw.get('CLASS_NM') or raw.get('CATEGORY'),
                description=raw.get('BOOK_INTRCN') or raw.get('DESCRIPTION'),
                cover_image=raw.get('IMAGE_URL') or raw.get('COVER_IMAGE'),
                is_new=is_new,
                is_popular=is_popular,
                raw_data=raw
            )
        except Exception as e:
            print(f"⚠️  도서 파싱 실패: {e}")
            return None

    def _parse_program(self, raw: Dict) -> Optional[Program]:
        """원본 데이터 → Program 모델 변환"""
        try:
            prog_id = raw.get('PROGRAM_ID') or raw.get('LBRRY_SEQ_NO', '')
            title = raw.get('PROGRAM_NM') or raw.get('TITLE') or raw.get('LCTREHALL_NM', '')

            if not title:
                return None

            return Program(
                id=str(prog_id),
                title=title,
                library_id=raw.get('LBRRY_SEQ_NO'),
                library_name=raw.get('LBRRY_NAME'),
                category=raw.get('CATEGORY') or raw.get('EDUPRG_TY_NM'),
                target_audience=raw.get('TARGET') or raw.get('TRGET_NM'),
                description=raw.get('PROGRAM_CN') or raw.get('DESCRIPTION'),
                start_date=raw.get('EDCTN_BEGIN_DE'),
                end_date=raw.get('EDCTN_END_DE'),
                schedule=raw.get('SCHEDULE') or raw.get('TIME'),
                capacity=self._parse_int(raw.get('RCRIT_NMPR')),
                registration_status=raw.get('STATUS') or raw.get('REGISTER_STATUS'),
                registration_url=raw.get('URL') or raw.get('REGISTER_URL'),
                instructor=raw.get('INSTRUCTOR_NM') or raw.get('LECTURER'),
                fee=raw.get('PARTCPT_CT') or raw.get('FEE'),
                raw_data=raw
            )
        except Exception as e:
            print(f"⚠️  프로그램 파싱 실패: {e}")
            return None

    def _extract_district(self, address: str) -> str:
        """주소에서 서울시 자치구 추출"""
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
        content = json.dumps(raw, ensure_ascii=False).lower()

        keywords = {
            "주차": "주차장",
            "어린이": "어린이열람실",
            "장애인": "장애인편의시설",
            "수유": "수유실",
            "카페": "카페",
            "스터디": "스터디룸",
            "와이파이": "무료 WiFi",
            "열람실": "열람실"
        }

        for keyword, facility in keywords.items():
            if keyword in content and facility not in facilities:
                facilities.append(facility)

        return facilities

    def _library_to_documents(self, library: Library) -> List[Document]:
        """Library → LangChain Document 청크 (RAG용)"""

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
        if library.website:
            features.append(f"- 홈페이지: {library.website}")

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
            # 쉼표 제거 후 변환
            if isinstance(value, str):
                value = value.replace(',', '')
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

        # 특수문자 정리
        text = text.strip()

        return text


async def process_and_save(raw_data_path: str, output_dir: str = "data/processed"):
    """
    원본 데이터를 읽어서 전처리 후 저장

    Args:
        raw_data_path: 원본 데이터 JSON 파일 경로
        output_dir: 출력 디렉토리
    """
    import json
    from pathlib import Path
    from datetime import datetime

    # 원본 데이터 로드
    with open(raw_data_path, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)

    # 전처리
    processor = LibraryDataProcessor()
    processed_data = processor.process_raw_data(raw_data)

    # 저장
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    # 전체 데이터 저장
    output_file = output_path / f"processed_{timestamp}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(processed_data, f, ensure_ascii=False, indent=2)

    # 최신 데이터로 복사
    latest_file = output_path / "latest.json"
    with open(latest_file, 'w', encoding='utf-8') as f:
        json.dump(processed_data, f, ensure_ascii=False, indent=2)

    print(f"\n💾 전처리 데이터 저장: {output_file}")
    print(f"💾 최신 데이터: {latest_file}")

    return processed_data
