"""
Seoul Open API 연결 테스트 스크립트

15개 API 엔드포인트 연결 및 데이터 수집 테스트
"""

import asyncio
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient


async def test_individual_apis():
    """각 API 개별 테스트"""
    print("\n" + "="*60)
    print("Seoul Open API 개별 테스트")
    print("="*60 + "\n")

    client = SeoulOpenAPIClient()

    api_tests = [
        ("공공도서관", client.get_public_libraries),
        ("작은도서관", client.get_small_libraries),
        ("장애인도서관", client.get_disabled_libraries),
        ("학교도서관", client.get_school_libraries),
        ("책방(서점)", client.get_book_stores),
        ("도서관 강좌", client.get_library_programs),
        ("신간 도서", client.get_new_books),
        ("인기 도서", client.get_popular_books),
        ("소장자료", client.get_library_collections),
        ("스마트도서관 소장자료", client.get_smart_library_collections),
        ("도서관 일정", client.get_library_schedules),
        ("장난감 도서관", client.get_toy_libraries),
        ("회원 통계", client.get_member_statistics),
        ("운영 시간", client.get_operating_hours),
        ("서울시민카드 시설", client.get_seoul_card_facilities),
    ]

    success_count = 0
    fail_count = 0

    try:
        for name, api_func in api_tests:
            try:
                print(f"🔍 {name} 조회 중...", end=" ")
                data = await api_func()
                print(f"✅ {len(data)}개")
                if data:
                    print(f"   샘플: {list(data[0].keys())[:5]}...")
                success_count += 1
            except Exception as e:
                print(f"❌ 실패: {e}")
                fail_count += 1

    finally:
        await client.close()

    print("\n" + "="*60)
    print(f"테스트 결과: 성공 {success_count}개, 실패 {fail_count}개")
    print("="*60 + "\n")

    return success_count, fail_count


async def test_collect_all():
    """전체 데이터 수집 테스트"""
    print("\n" + "="*60)
    print("전체 데이터 수집 테스트 (병렬 처리)")
    print("="*60 + "\n")

    async with SeoulOpenAPIClient() as client:
        try:
            print("🔍 모든 API 데이터 수집 중...\n")
            all_data = await client.collect_all_data()

            print("\n📊 수집 결과:")
            total_count = 0
            for category, items in all_data.items():
                count = len(items)
                total_count += count
                status = "✅" if count > 0 else "⚠️"
                print(f"   {status} {category:30s}: {count:5d}개")

            print(f"\n✅ 총 {total_count}개 항목 수집 완료")
            return all_data

        except Exception as e:
            print(f"\n❌ 에러 발생: {e}")
            return None


async def main():
    """메인 함수"""
    print("\n" + "="*60)
    print("Seoul Open API 연결 테스트")
    print("="*60)

    # 1. 개별 API 테스트
    success, fail = await test_individual_apis()

    # 2. 전체 수집 테스트
    all_data = await test_collect_all()

    # 최종 결과
    print("\n" + "="*60)
    print("최종 결과")
    print("="*60)
    print(f"✅ 성공한 API: {success}개")
    print(f"❌ 실패한 API: {fail}개")
    if all_data:
        total = sum(len(items) for items in all_data.values())
        print(f"📊 총 수집 데이터: {total}개")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
