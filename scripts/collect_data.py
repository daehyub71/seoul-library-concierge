"""
데이터 수집 스크립트

Seoul Open API에서 15개 엔드포인트 데이터를 수집하여 저장
"""

import asyncio
import json
import sys
from pathlib import Path
from datetime import datetime

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi_server.services.seoul_api_client import SeoulOpenAPIClient


async def main():
    """데이터 수집 메인 함수"""

    print("="*60)
    print("📊 서울시 도서관 데이터 수집 시작")
    print("="*60)
    print(f"⏰ 시작 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    async with SeoulOpenAPIClient() as client:
        try:
            # 전체 데이터 수집
            print("🔍 Seoul Open API에서 데이터 수집 중...\n")
            all_data = await client.collect_all_data()

            # 통계 출력
            print("\n" + "="*60)
            print("📈 수집 결과")
            print("="*60)
            total_count = 0
            for category, items in all_data.items():
                count = len(items)
                total_count += count
                status = "✅" if count > 0 else "⚠️ "
                print(f"{status} {category:30s}: {count:5d}개")

            print("="*60)
            print(f"✅ 총 {total_count:,}개 항목 수집 완료\n")

            # 데이터 저장
            data_dir = Path("data/raw")
            data_dir.mkdir(parents=True, exist_ok=True)

            # 타임스탬프 파일 저장
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = data_dir / f"seoul_data_{timestamp}.json"

            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, ensure_ascii=False, indent=2)

            print(f"💾 데이터 저장 완료: {output_file}")

            # 최신 데이터로 복사 (latest.json)
            latest_file = data_dir / "latest.json"
            with open(latest_file, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, ensure_ascii=False, indent=2)

            print(f"💾 최신 데이터: {latest_file}")

            # 메타데이터 저장
            metadata = {
                "collected_at": datetime.now().isoformat(),
                "total_items": total_count,
                "categories": {cat: len(items) for cat, items in all_data.items()},
                "files": {
                    "timestamped": str(output_file),
                    "latest": str(latest_file)
                }
            }

            metadata_file = data_dir / "metadata.json"
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)

            print(f"💾 메타데이터: {metadata_file}")

            print("\n" + "="*60)
            print("✅ 데이터 수집 완료!")
            print("="*60)

            return all_data

        except Exception as e:
            print(f"\n❌ 에러 발생: {e}")
            import traceback
            traceback.print_exc()
            raise
        finally:
            print(f"\n⏰ 종료 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    asyncio.run(main())
