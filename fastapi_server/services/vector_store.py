from typing import List, Optional, Dict, Any, Tuple
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from pathlib import Path
import pickle

from fastapi_server.core.config import get_settings

class LibraryVectorStore:
    """도서관 Vector Store 관리"""

    def __init__(self):
        self.settings = get_settings()
        self.embeddings = self._create_embeddings()
        self.vector_store: Optional[FAISS] = None

    def _create_embeddings(self) -> AzureOpenAIEmbeddings:
        """Azure OpenAI Embeddings 생성"""
        return AzureOpenAIEmbeddings(
            azure_endpoint=self.settings.AOAI_ENDPOINT,
            api_key=self.settings.AOAI_API_KEY,
            azure_deployment=self.settings.AOAI_DEPLOY_EMBED_3_LARGE,
            api_version=self.settings.AOAI_API_VERSION,
            chunk_size=16  # 배치 크기
        )

    def build_from_documents(
        self,
        documents: List[Document],
        show_progress: bool = True
    ) -> None:
        """Document 리스트로부터 Vector Store 생성"""

        if not documents:
            raise ValueError("문서 리스트가 비어있습니다")

        print(f"📊 Vector Store 구축 시작...")
        print(f"   문서 수: {len(documents)}개")
        print(f"   임베딩 모델: {self.settings.AOAI_DEPLOY_EMBED_3_LARGE}")

        if show_progress:
            # 배치로 나눠서 진행 상황 표시
            batch_size = 100
            all_vectors = []

            for i in range(0, len(documents), batch_size):
                batch = documents[i:i+batch_size]
                print(f"   진행: {i+len(batch)}/{len(documents)} ({(i+len(batch))/len(documents)*100:.1f}%)")

                if i == 0:
                    # 첫 배치로 초기화
                    self.vector_store = FAISS.from_documents(
                        documents=batch,
                        embedding=self.embeddings
                    )
                else:
                    # 나머지 배치 추가
                    self.vector_store.add_documents(batch)
        else:
            # 한 번에 처리
            self.vector_store = FAISS.from_documents(
                documents=documents,
                embedding=self.embeddings
            )

        print("✅ Vector Store 구축 완료!")

    def save(self, path: str) -> None:
        """Vector Store 저장"""
        if not self.vector_store:
            raise ValueError("Vector Store가 초기화되지 않았습니다")

        save_path = Path(path)
        save_path.mkdir(parents=True, exist_ok=True)

        self.vector_store.save_local(str(save_path))
        print(f"💾 Vector Store 저장: {save_path}")

    def load(self, path: str) -> None:
        """Vector Store 로드"""
        load_path = Path(path)

        if not load_path.exists():
            raise FileNotFoundError(f"Vector Store 경로 없음: {load_path}")

        self.vector_store = FAISS.load_local(
            str(load_path),
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        print(f"📂 Vector Store 로드: {load_path}")

    def similarity_search(
        self,
        query: str,
        k: int = 5,
        filter: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> List[Document]:
        """유사도 검색"""
        if not self.vector_store:
            raise ValueError("Vector Store가 로드되지 않았습니다")

        return self.vector_store.similarity_search(
            query=query,
            k=k,
            filter=filter,
            **kwargs
        )

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
        filter: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Document, float]]:
        """유사도 검색 (점수 포함)"""
        if not self.vector_store:
            raise ValueError("Vector Store가 로드되지 않았습니다")

        return self.vector_store.similarity_search_with_score(
            query=query,
            k=k,
            filter=filter
        )

    def get_stats(self) -> Dict[str, Any]:
        """Vector Store 통계"""
        if not self.vector_store:
            return {"status": "not_loaded"}

        return {
            "status": "loaded",
            "index_size": self.vector_store.index.ntotal,
            "dimension": self.vector_store.index.d
        }
