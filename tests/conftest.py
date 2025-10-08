"""
Pytest configuration and shared fixtures
"""
import pytest
from typing import AsyncGenerator
from httpx import AsyncClient
from fastapi_server.main import app


@pytest.fixture
async def async_client() -> AsyncGenerator[AsyncClient, None]:
    """
    Async HTTP client for testing FastAPI endpoints
    """
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client


@pytest.fixture
def sample_library_data():
    """
    Sample library data for testing
    """
    return {
        "lbrry_name": "강남도서관",
        "adres": "서울특별시 강남구 개포로 613",
        "tel_no": "02-3415-7200",
        "fdrm_close_date": "매주 월요일, 법정공휴일",
        "weekday_oper_open_hmsc": "09:00",
        "weekday_oper_close_hmsc": "22:00",
        "latitude": 37.4934,
        "longitude": 127.0528,
    }


@pytest.fixture
def sample_query():
    """
    Sample user query for testing
    """
    return "강남구 근처에 늦은 시간까지 운영하는 도서관을 찾아줘"


@pytest.fixture
def sample_location():
    """
    Sample user location (Gangnam Station)
    """
    return {
        "latitude": 37.4979,
        "longitude": 127.0276,
    }
