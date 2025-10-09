from typing import List, Dict, Any, Optional, Tuple
from collections import defaultdict
from langchain.schema import Document
import asyncio

from fastapi_server.services.vector_store import LibraryVectorStore
from fastapi_server.models.library import Library

class LibraryRAGService:
    """도서관 RAG 검색 서비스"""

    def __init__(self, vector_store: LibraryVectorStore):
        self.vector_store = vector_store

    async def hybrid_search(
        self,
        query: str,
        keywords: Optional[List[str]] = None,
        filters: Optional[Dict[str, Any]] = None,
        k: int = 10
    ) -> List[Document]:
        """하이브리드 검색 (Vector + Keyword)"""

        # 1. Vector Search
        vector_results = self.vector_store.similarity_search_with_score(
            query=query,
            k=k * 2,  # 오버페칭
            filter=filters
        )

        # 2. Keyword Search (메타데이터 기반)
        keyword_results = []
        if keywords:
            for keyword in keywords:
                kw_results = self.vector_store.similarity_search(
                    query=keyword,
                    k=k,
                    filter=filters
                )
                keyword_results.extend(kw_results)

        # 3. RRF (Reciprocal Rank Fusion)
        merged_results = self._reciprocal_rank_fusion(
            vector_results,
            keyword_results,
            k=k
        )

        return merged_results

    def _reciprocal_rank_fusion(
        self,
        vector_results: List[Tuple[Document, float]],
        keyword_results: List[Document],
        k: int = 10,
        rrf_k: int = 60
    ) -> List[Document]:
        """RRF 알고리즘으로 결과 병합"""

        scores = defaultdict(float)
        doc_map = {}

        # Vector 결과 점수
        for rank, (doc, score) in enumerate(vector_results):
            doc_id = self._get_doc_id(doc)
            scores[doc_id] += 1 / (rank + rrf_k)
            doc_map[doc_id] = doc

        # Keyword 결과 점수
        for rank, doc in enumerate(keyword_results):
            doc_id = self._get_doc_id(doc)
            scores[doc_id] += 1 / (rank + rrf_k)
            doc_map[doc_id] = doc

        # 정렬 및 Top-K
        ranked_ids = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)[:k]

        return [doc_map[doc_id] for doc_id in ranked_ids]

    def _get_doc_id(self, doc: Document) -> str:
        """Document ID 추출"""
        return doc.metadata.get('library_id', id(doc))

    async def search_with_location(
        self,
        query: str,
        user_location: Tuple[float, float],
        max_distance_km: float = 5.0,
        k: int = 5
    ) -> List[Dict[str, Any]]:
        """위치 기반 검색"""

        # 1. 하이브리드 검색 (오버페칭)
        candidates = await self.hybrid_search(query, k=k * 3)

        # 2. 거리 계산 및 필터링
        results = []
        for doc in candidates:
            location = doc.metadata.get('location')
            if not location or None in location:
                continue

            distance_km = self._calculate_distance(
                user_location,
                tuple(location)
            )

            if distance_km <= max_distance_km:
                results.append({
                    'document': doc,
                    'distance_km': distance_km,
                    'library_id': doc.metadata.get('library_id'),
                    'library_name': doc.metadata.get('library_name')
                })

        # 3. 거리와 관련성 점수로 재순위화
        for result in results:
            distance_score = max(0, 1 - result['distance_km'] / max_distance_km)
            # relevance_score는 vector search의 유사도
            result['final_score'] = distance_score * 0.4 + 0.6  # 단순화

        # 4. 정렬
        results.sort(key=lambda x: x['final_score'], reverse=True)

        return results[:k]

    def _calculate_distance(
        self,
        loc1: Tuple[float, float],
        loc2: Tuple[float, float]
    ) -> float:
        """Haversine 거리 계산 (km)"""
        from math import radians, sin, cos, sqrt, atan2

        lat1, lon1 = map(radians, loc1)
        lat2, lon2 = map(radians, loc2)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))

        return 6371 * c  # 지구 반지름 6371km
