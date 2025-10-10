from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from fastapi_server.core.config import get_settings
from fastapi_server.api.v1.router import api_router

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """애플리케이션 생명주기"""
    # 시작 시
    print("🚀 Seoul Library Concierge 시작")

    # Vector DB 로드 (백그라운드에서)
    # TODO: 초기화 로직

    yield

    # 종료 시
    print("🛑 Seoul Library Concierge 종료")


def create_app() -> FastAPI:
    """FastAPI 앱 생성"""

    app = FastAPI(
        title="우리동네 도서관 컨시어지 API",
        description="서울시민을 위한 AI 기반 도서관 검색 및 상담 서비스",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan
    )

    # CORS 설정
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:8501",
            "http://127.0.0.1:8501",
            settings.CLIENT_URL
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )

    # API 라우터 등록
    app.include_router(api_router, prefix="/api/v1")

    return app


app = create_app()


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "우리동네 도서관 컨시어지 API",
        "version": "0.1.0",
        "docs": "/docs",
        "health": "/api/v1/health"
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
