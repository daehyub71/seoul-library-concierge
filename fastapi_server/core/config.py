"""
설정 관리 모듈

Pydantic Settings를 사용하여 환경 변수 기반 설정 관리
"""

from pydantic_settings import BaseSettings
from typing import Optional, List
from functools import lru_cache


class Settings(BaseSettings):
    """애플리케이션 설정"""

    # Azure OpenAI Configuration (회사 표준 네이밍)
    AOAI_ENDPOINT: str
    AOAI_API_KEY: str
    AOAI_API_VERSION: str = "2024-02-15-preview"
    AOAI_DEPLOY_GPT4O: str = "gpt-4o"
    AOAI_DEPLOY_GPT4O_MINI: str = "gpt-4o-mini"
    AOAI_DEPLOY_EMBED_3_LARGE: str = "text-embedding-3-large"
    AOAI_DEPLOY_EMBED_3_SMALL: str = "text-embedding-3-small"
    AOAI_DEPLOY_EMBED_ADA: str = "text-embedding-ada-002"

    # Seoul Open API
    SEOUL_API_KEY: str
    SEOUL_API_BASE_URL: str = "http://openapi.seoul.go.kr:8088"

    # LangSmith (Optional)
    LANGCHAIN_TRACING_V2: bool = False
    LANGCHAIN_ENDPOINT: str = "https://api.smith.langchain.com"
    LANGCHAIN_API_KEY: Optional[str] = None
    LANGCHAIN_PROJECT: str = "seoul-library-concierge"

    # LangFuse (Optional)
    LANGFUSE_PUBLIC_KEY: Optional[str] = None
    LANGFUSE_SECRET_KEY: Optional[str] = None
    LANGFUSE_HOST: str = "https://cloud.langfuse.com"

    # Application Settings
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"
    DEBUG: bool = True

    # FastAPI Server
    FASTAPI_HOST: str = "0.0.0.0"
    FASTAPI_PORT: int = 8000
    FASTAPI_RELOAD: bool = True

    # Streamlit
    STREAMLIT_SERVER_PORT: int = 8501
    STREAMLIT_SERVER_ADDRESS: str = "0.0.0.0"

    # Vector Database
    VECTOR_DB_PATH: str = "./data/vector_db"
    EMBEDDING_DIMENSION: int = 3072
    FAISS_INDEX_TYPE: str = "IVF"

    # RAG Settings
    RAG_TOP_K: int = 5
    RAG_SIMILARITY_THRESHOLD: float = 0.7
    RAG_LOCATION_RADIUS_KM: float = 5.0

    # Redis (Optional)
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None

    # Database
    DATABASE_URL: str = "sqlite:///./data/sessions.db"

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:8501", "http://localhost:3000"]
    CLIENT_URL: str = "http://localhost:8501"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
        extra = "ignore"  # 추가 필드 무시 (이전 변수명 허용)


@lru_cache()
def get_settings() -> Settings:
    """설정 인스턴스 반환 (캐싱)"""
    return Settings()
