from fastapi import APIRouter

from fastapi_server.api.v1 import health, library, chat, program, book

api_router = APIRouter()

# 하위 라우터 등록
api_router.include_router(health.router, tags=["health"])
api_router.include_router(library.router, prefix="/library", tags=["library"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(program.router, prefix="/program", tags=["program"])
api_router.include_router(book.router, prefix="/book", tags=["book"])
