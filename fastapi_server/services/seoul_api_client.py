"""
Seoul Open API 클라이언트

서울시 공공 도서관 관련 Open API 호출 클라이언트
"""

import httpx
from typing import List, Dict, Any, Optional
from tenacity import retry, stop_after_attempt, wait_exponential
import logging

from fastapi_server.core.config import get_settings

logger = logging.getLogger(__name__)


class SeoulOpenAPIClient:
    """Seoul Open API 클라이언트"""

    def __init__(self):
        self.settings = get_settings()
        self.api_key = self.settings.SEOUL_API_KEY
        self.base_url = self.settings.SEOUL_API_BASE_URL
        self.client = httpx.AsyncClient(timeout=30.0)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        reraise=True
    )
    async def _request(
        self,
        service_name: str,
        start_idx: int = 1,
        end_idx: int = 1000
    ) -> Dict[str, Any]:
        """
        공통 API 요청 메서드

        Args:
            service_name: 서비스명 (예: SeoulPublicLibraryInfo)
            start_idx: 시작 인덱스
            end_idx: 종료 인덱스

        Returns:
            API 응답 데이터
        """
        url = f"{self.base_url}/{self.api_key}/json/{service_name}/{start_idx}/{end_idx}"

        try:
            response = await self.client.get(url)
            response.raise_for_status()
            data = response.json()

            # API 에러 체크
            if service_name in data:
                result = data[service_name].get("RESULT")
                if result and result.get("CODE") != "INFO-000":
                    error_msg = result.get("MESSAGE", "Unknown error")
                    logger.error(f"API Error: {service_name} - {error_msg}")
                    raise Exception(f"API Error: {error_msg}")

            return data
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP Error: {service_name} - {e}")
            raise
        except Exception as e:
            logger.error(f"API Error: {service_name} - {e}")
            raise

    async def get_public_libraries(self) -> List[Dict]:
        """서울시 공공도서관 현황정보"""
        data = await self._request("SeoulPublicLibraryInfo")
        return data.get("SeoulPublicLibraryInfo", {}).get("row", [])

    async def get_small_libraries(self) -> List[Dict]:
        """서울시 작은도서관 현황정보"""
        data = await self._request("SeoulSmallLibraryInfo")
        return data.get("SeoulSmallLibraryInfo", {}).get("row", [])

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
        """
        모든 데이터 수집 (병렬 처리)

        Returns:
            카테고리별 데이터 딕셔너리
        """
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
                logger.error(f"❌ {key} 수집 실패: {result}")
                data[key] = []
            else:
                data[key] = result
                logger.info(f"✅ {key}: {len(result)}개")

        return data

    async def close(self):
        """클라이언트 종료"""
        await self.client.aclose()

    async def __aenter__(self):
        """비동기 컨텍스트 매니저 진입"""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """비동기 컨텍스트 매니저 종료"""
        await self.close()
