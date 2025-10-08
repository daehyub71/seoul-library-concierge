# 우리동네 도서관 컨시어지 개발 계획서

## 📋 프로젝트 개요

**프로젝트명:** 우리동네 도서관 컨시어지
**영문명:** Seoul Library Concierge
**개발 기간:** 1주일 (1인 개발)
**역할:** 서울시 공무원
**목적:** 서울시민이 도서관을 더 쉽고 편리하게 이용할 수 있도록 AI 기반 맞춤형 도서관 생활 도우미 서비스 제공

---

## 🎯 프로젝트 비전

**"도서관 찾기, 이제 물어보기만 하세요"**

복잡한 검색 없이 대화만으로 내 상황과 취향에 맞는 도서관, 책, 프로그램을 추천받는 서울시민 맞춤형 도서관 생활 플랫폼

---

## 💡 핵심 가치 제안

### 시민 관점
- 🎯 **맞춤형 추천**: "지금 나에게 필요한" 도서관/책/강좌 추천
- 🗣️ **대화형 인터페이스**: 복잡한 검색 대신 자연어로 질문
- 📍 **위치 기반 서비스**: 내 주변에서 지금 이용 가능한 곳만 추천
- 🔍 **통합 검색**: 공공/작은/학교/장애인 도서관을 한 번에

### 서울시 관점
- 📈 **도서관 이용률 증대**: 접근성 개선으로 시민 참여 확대
- 💾 **데이터 기반 운영**: 시민 질의 분석으로 정책 인사이트 확보
- 🌐 **디지털 공공서비스 강화**: AI 기술 활용 모범 사례
- 💰 **효율적 예산 집행**: 수요 기반 도서 구매 및 강좌 개설

---

## 🔧 기술 스택

### AI/ML
- **Azure OpenAI**: GPT-4o (대화), GPT-4o-mini (분석), text-embedding-3-large (임베딩)
- **LangChain**: LLM 프레임워크
- **LangGraph**: Multi-Agent 워크플로우 오케스트레이션
- **FAISS**: Vector Database (의미적 검색)

### Backend
- **FastAPI**: REST API 서버
- **Pydantic**: 데이터 검증 및 직렬화
- **SQLAlchemy**: ORM (세션 관리)
- **SQLite**: 세션 데이터베이스
- **httpx/aiohttp**: 비동기 HTTP 클라이언트 (Open API 연동)

### Frontend
- **Streamlit**: 웹 인터페이스
- **Folium/Pydeck**: 지도 시각화
- **Plotly**: 데이터 시각화

### Infrastructure
- **Docker**: 컨테이너화
- **pytest**: 테스트 프레임워크
- **structlog**: 구조화된 로깅

---

## 📊 데이터 소스 (서울 열린데이터 광장 Open API)

### 15개 API 활용 계획

#### 1. 도서관 위치/시설 정보 (5개)
| API | 활용 방식 |
|-----|----------|
| 서울시 공공도서관 현황정보 | 메인 도서관 검색, 위치 기반 추천 |
| 서울시 작은도서관 현황정보 | 동네 작은도서관 추천, "조용한 곳" 요청 시 우선 추천 |
| 서울시 장애인 도서관 현황정보 | 접근성 검색, 특수 자료 안내 |
| 서울시 학교별 학교도서관 현황 | 주말/방학 개방 도서관 안내 |
| 서울시 책방(서점) 현황정보 | "책 문화 여행" 코스 제안 시 연계 |

#### 2. 도서 콘텐츠 정보 (4개)
| API | 활용 방식 |
|-----|----------|
| 서울도서관 소장자료 현황정보 | 도서관별 특화 자료 분석 |
| 서울도서관 새로 들어온 도서정보 | "신간 추천" 기능 |
| 서울도서관 인기대출 도서목록 100선 정보 | 트렌드 기반 도서 추천 |
| 서울도서관 스마트도서관 소장자료 현황 | 무인 도서관 안내 |

#### 3. 프로그램/행사 정보 (2개)
| API | 활용 방식 |
|-----|----------|
| 서울도서관 강좌정보 | 관심사 기반 강좌 추천 |
| 서울도서관 일정 정보 | 행사 캘린더, 알림 서비스 |

#### 4. 운영 정보 (2개)
| API | 활용 방식 |
|-----|----------|
| 서울시 도서관 이용시간 및 휴관일 정보 | "지금 열려있는 곳" 필터링 |
| 서울시 및 자치구 장난감 도서관 운영 현황 | 육아 가족 맞춤 추천 |

#### 5. 기타 (2개)
| API | 활용 방식 |
|-----|----------|
| 서울도서관 연령대별 등록 회원수 현황정보 | 통계 대시보드 (관리자용) |
| 서울시민카드 연계시설 정보 | 혜택 정보 제공 |

---

## 🎨 핵심 기능 설계

### 1. **AI 챗봇 "도서관 친구"** (최우선)

#### 시나리오별 대화 예시

**시나리오 1: 책 찾기**
```
[사용자] "요즘 우울한데 위로받고 싶어"
[AI] 분석: 감정(우울) + 니즈(위로)
     → 인기대출 100선 중 "치유" 관련 도서 검색
     → 사용자 위치 기반 소장 도서관 확인
[AI] "힐링이 필요하시군요. 인기 도서 중 '달러구트 꿈 백화점'이
     따뜻한 위로를 줍니다. 역삼도서관(0.5km)에서 지금
     대출 가능해요. 오늘 밤 10시까지 운영합니다."
```

**시나리오 2: 도서관 찾기**
```
[사용자] "아이랑 주말에 갈만한 도서관 추천해줘"
[AI] 분석: 동반자(아이) + 시간(주말) + 목적(방문)
     → 어린이 자료 보유 도서관 검색
     → 주말 운영 필터링
     → 어린이 프로그램 진행 여부 확인
[AI] "가족 나들이 좋아요! 강남도서관(1.2km)을 추천해요.
     - 어린이 열람실이 넓고 그림책 3,500권 보유
     - 이번 주 토요일 오후 2시 '그림책 읽어주기' 프로그램
     - 주차 가능, 토요일 9시-6시 운영"
     [지도보기] [프로그램 신청]
```

**시나리오 3: 강좌 찾기**
```
[사용자] "퇴근 후에 들을 수 있는 글쓰기 강좌 있어?"
[AI] 분석: 시간대(퇴근 후=저녁) + 주제(글쓰기)
     → 강좌정보 API에서 저녁 시간대 글쓰기 강좌 검색
[AI] "3곳에서 저녁 강좌가 있어요!
     1. 서초도서관 - 수요일 19:30 '에세이 쓰기' (모집중)
     2. 강남도서관 - 목요일 19:00 '글쓰기 기초' (마감임박)
     3. 역삼도서관 - 화요일 20:00 '독서와 글쓰기' (대기 가능)"
     [관심강좌 저장] [신청하기]
```

**시나리오 4: 복합 질의**
```
[사용자] "휠체어 접근 가능하고 경제 관련 책 많은 곳 알려줘"
[AI] 분석: 접근성(장애인) + 주제(경제)
     → 장애인도서관 정보 검색
     → 소장자료 중 경제 분야 비중 분석
[AI] "서울시각장애인도서관을 추천합니다.
     - 휠체어 접근 가능, 장애인 주차구역 3면
     - 경제경영 분야 점자도서 및 오디오북 1,200권
     - 음성 안내 서비스 제공
     무엇을 찾으시나요? 구체적인 주제를 말씀해주시면
     더 정확한 자료를 안내해드릴게요."
```

---

### 2. **지도 기반 도서관 탐색**

#### 화면 구성
- 중심: 인터랙티브 지도 (사용자 위치 기준)
- 마커: 도서관 종류별 색상 구분
  - 🔵 공공도서관
  - 🟢 작은도서관
  - 🟡 학교도서관
  - 🟣 장애인도서관
  - 🟠 스마트도서관
  - 📕 서점/책방

#### 필터 기능
- **운영 상태**: 지금 열린 곳만 / 오늘 운영 / 주말 운영
- **도서관 종류**: 공공/작은/학교/장애인/스마트
- **특화 자료**: 어린이, 청소년, 외국어, 장애인 등
- **편의시설**: 주차, 수유실, 카페, 스터디룸
- **거리**: 반경 500m / 1km / 3km / 전체

#### 상세 정보 (마커 클릭 시)
```
┌─────────────────────────────┐
│ 📚 역삼도서관                │
├─────────────────────────────┤
│ 📍 0.5km | 도보 7분          │
│ ⏰ 지금 운영중 (22시까지)   │
│ 🅿️ 주차 가능               │
│                              │
│ 📊 소장 도서: 15,234권      │
│ 🆕 이번 주 신간: 23권       │
│                              │
│ 🔥 인기 대출 TOP 3          │
│ 1. 트렌드 코리아 2025       │
│ 2. 아몬드                   │
│                              │
│ 🎓 이번 주 프로그램         │
│ • 수 19:00 글쓰기 교실      │
│                              │
│ [길찾기] [AI에게 물어보기]   │
└─────────────────────────────┘
```

---

### 3. **개인화 추천 시스템**

#### 사용자 프로필 학습
- 대화 이력 분석 → 관심 분야 파악
- 자주 찾는 도서관 → 선호 지역/시설 파악
- 질문 패턴 → 이용 목적 파악 (독서/공부/프로그램)

#### 맞춤 추천 알고리즘
```python
# 추천 점수 계산 (예시)
def calculate_recommendation_score(library, user_profile):
    score = 0.0

    # 1. 거리 점수 (가까울수록 높음)
    distance_score = max(0, 1 - (library.distance / 5000))  # 5km 기준
    score += distance_score * 0.3

    # 2. 관심사 매칭 점수
    interest_match = match_interests(library.collections, user_profile.interests)
    score += interest_match * 0.25

    # 3. 이용 가능성 점수
    availability_score = check_open_hours(library, user_profile.preferred_time)
    score += availability_score * 0.15

    # 4. 시설 편의성 점수
    facility_score = match_facilities(library.facilities, user_profile.needs)
    score += facility_score * 0.15

    # 5. 프로그램 관련성 점수
    program_score = match_programs(library.programs, user_profile.interests)
    score += program_score * 0.15

    return score
```

---

### 4. **스마트 검색 기능**

#### 통합 검색바
- **도서 검색**: "트렌드 코리아" 입력 → 소장 도서관 목록
- **도서관 검색**: "강남구 도서관" → 강남구 내 모든 도서관
- **강좌 검색**: "코딩 강좌" → 프로그래밍 관련 강좌 목록
- **복합 검색**: "주말 어린이 프로그램" → 조건 맞는 도서관+프로그램

#### 자동완성 및 추천 검색어
- 실시간 인기 검색어
- 내 관심사 기반 추천
- 계절/이벤트 맞춤 검색어

---

### 5. **강좌/행사 캘린더**

#### 월간 캘린더 뷰
```
2025년 10월
월   화   수   목   금   토   일
     1    2    3    4    5    6
                    📚  🎨  👨‍👩‍👧
7    8    9    10   11   12   13
📖        💻        📚  🎨
```

#### 필터링
- 연령대: 어린이 / 청소년 / 성인 / 시니어 / 전체
- 분야: 독서 / 글쓰기 / 문화 / IT / 예술 / 기타
- 지역: 25개 자치구 선택
- 시간대: 오전 / 오후 / 저녁 / 주말

#### 알림 기능
- 관심 강좌 모집 시작 알림
- D-day 알림 (강좌 시작 1일 전)
- 신규 행사 등록 알림

---

## 🤖 Multi-Agent 시스템 설계

### Agent 구성 및 역할

#### 1. **QueryAnalyzerAgent** (질의 분석)

**역할:** 사용자 질문을 이해하고 의도를 파악

**Input:**
```python
{
    "query": "아이랑 주말에 갈만한 도서관 추천해줘",
    "user_location": [37.5013, 127.0397],
    "chat_history": [...],
    "user_profile": {...}
}
```

**처리 과정:**
1. 의도 분류
   - library_search (도서관 찾기)
   - book_search (책 찾기)
   - program_search (강좌 찾기)
   - general_question (일반 질문)

2. 엔티티 추출
   - 동반자: "아이" → target_audience = "어린이"
   - 시간: "주말" → day_filter = ["토", "일"]
   - 위치: 명시 안됨 → use_current_location = True
   - 목적: "가다" → purpose = "방문"

3. 필터 조건 생성
   ```python
   {
       "intent": "library_search",
       "filters": {
           "target_audience": "children",
           "open_days": ["saturday", "sunday"],
           "has_children_section": True,
           "has_children_programs": True
       },
       "location": [37.5013, 127.0397],
       "max_distance_km": 3.0,
       "confidence": 0.92
   }
   ```

**Output:**
```python
QueryAnalysisOutput(
    intent="library_search",
    entities={
        "target_audience": ["어린이"],
        "time_constraint": ["주말"],
        "purpose": ["방문"]
    },
    filters={...},
    confidence=0.92,
    suggested_clarifications=[]  # 명확한 질문이므로 추가 질문 불필요
)
```

---

#### 2. **LibraryRetrieverAgent** (도서관 정보 검색)

**역할:** Vector DB + Keyword Search로 최적의 도서관 찾기

**Input:** QueryAnalysisOutput

**처리 과정:**

1. **Hybrid Search**
   ```python
   # Vector Search (의미적 유사도)
   query_embedding = embed("아이랑 주말 도서관")
   vector_results = faiss_index.search(query_embedding, k=20)

   # Keyword Search (정확한 매칭)
   keyword_results = filter_by_keywords(
       fields=["어린이열람실", "그림책", "유아"],
       open_days=["토", "일"]
   )

   # Hybrid Fusion (RRF - Reciprocal Rank Fusion)
   final_results = merge_results(vector_results, keyword_results)
   ```

2. **지리 필터링**
   ```python
   # 위치 기반 거리 계산
   for library in results:
       library.distance = haversine(
           user_location,
           [library.lat, library.lon]
       )

   # 3km 내 필터링
   nearby_libraries = [lib for lib in results if lib.distance <= 3.0]
   ```

3. **운영 시간 확인**
   ```python
   # 주말 운영 도서관만
   open_libraries = [
       lib for lib in nearby_libraries
       if lib.is_open_on_weekend()
   ]
   ```

4. **재순위화 (Re-ranking)**
   ```python
   # 점수 계산
   for library in open_libraries:
       library.score = (
           0.3 * (1 - library.distance / 5) +  # 거리 점수
           0.25 * library.children_collection_ratio +  # 어린이 자료 비율
           0.2 * library.has_children_programs +  # 프로그램 여부
           0.15 * library.facility_score +  # 시설 점수
           0.1 * library.review_score  # 리뷰 점수 (추후 구현)
       )

   # Top-N 선택
   top_libraries = sorted(open_libraries, key=lambda x: x.score, reverse=True)[:3]
   ```

**Output:**
```python
LibraryRetrievalOutput(
    libraries=[
        {
            "id": "LIB_001",
            "name": "강남도서관",
            "type": "공공도서관",
            "distance_km": 1.2,
            "score": 0.89,
            "children_collections": 3500,
            "open_hours": {"토": "09:00-18:00", "일": "09:00-18:00"},
            "programs": [
                {"name": "그림책 읽어주기", "day": "토", "time": "14:00"}
            ],
            "facilities": ["어린이열람실", "주차장", "수유실"]
        },
        {...},  # 2위
        {...}   # 3위
    ],
    total_found=15,
    search_strategy="hybrid",
    metadata={...}
)
```

---

#### 3. **ContentProcessorAgent** (시민 친화적 변환)

**역할:** 공공 데이터의 딱딱한 정보를 친근하고 이해하기 쉽게 변환

**Input:** LibraryRetrievalOutput

**처리 과정:**

1. **언어 스타일 변환**
   ```
   Before: "강남도서관은 서울시 강남구 소재 공공도서관으로
           어린이 자료 3,500권을 보유하고 있습니다."

   After:  "강남도서관은 아이들을 위한 책이 무려 3,500권이나
           있어요! 그림책부터 동화책까지 다양하답니다."
   ```

2. **핵심 정보 추출**
   - 왜 이 도서관을 추천하는가?
   - 아이와 가기 좋은 이유는?
   - 특별한 프로그램이나 시설은?

3. **실용 정보 강조**
   ```
   ✅ 지금 필요한 정보
   - 거리: "집에서 걸어서 15분 거리에요"
   - 운영: "이번 주 토요일 오전 9시부터 오후 6시까지 열어요"
   - 주차: "주차 가능해요 (30대)"
   - 프로그램: "이번 주 토요일 오후 2시에 그림책 읽어주기 행사가 있어요"
   ```

4. **단계별 가이드 생성**
   ```
   📍 방문 가이드
   1. 강남대로를 따라 도보 15분
   2. 도착하면 1층 어린이열람실로 가세요
   3. 회원증 없으시면 신분증 지참하시면 현장 가입 가능해요
   4. 프로그램 참여는 2층 문화교실에서 진행됩니다
   ```

**Output:**
```python
ContentProcessingOutput(
    simplified_content="""
    🥇 강남도서관 - 가장 추천해요!

    📍 위치: 집에서 1.2km, 걸어서 15분
    ⏰ 운영: 이번 주말 09:00-18:00

    아이와 가기 좋은 이유:
    • 어린이 전용 열람실이 넓고 쾌적해요
    • 그림책이 무려 3,500권! 다양한 주제가 있어요
    • 이번 주 토요일 오후 2시 '그림책 읽어주기' 행사
    • 주차 가능하고, 수유실도 있어서 편해요

    💡 팁: 인기 프로그램이라 30분 전에 도착하시는 걸 추천해요
    """,
    key_points=[
        "어린이 자료 풍부 (3,500권)",
        "이번 주 토요일 그림책 행사",
        "주차 및 수유실 완비",
        "집에서 가까움 (1.2km)"
    ],
    step_by_step_guide=[
        "강남대로를 따라 도보 15분 이동",
        "1층 어린이열람실 방문",
        "회원가입 (신분증 필요)",
        "2층 문화교실에서 프로그램 참여"
    ],
    terminology_explanations={
        "어린이열람실": "어린이 전용 독서 공간으로, 편안한 의자와 낮은 책장이 있어요",
        "수유실": "아기에게 수유할 수 있는 독립된 공간"
    },
    readability_score=0.92
)
```

---

#### 4. **ResponseGeneratorAgent** (대화형 응답 생성)

**역할:** 사용자와의 자연스러운 대화 흐름 유지 및 최종 응답 생성

**Input:**
- user_query
- processed_content
- chat_history

**처리 과정:**

1. **대화 맥락 분석**
   ```python
   # 이전 대화 확인
   if previous_topic == "library_search":
       context = "이미 도서관 추천을 했으니 추가 정보나 다른 옵션 제공"
   elif previous_topic == "book_search":
       context = "도서 검색 후 이어지는 대출 관련 질문 예상"
   ```

2. **응답 톤 & 매너 조정**
   ```python
   # 사용자 유형별 톤
   if user_profile.with_children:
       tone = "친근하고 세심한"
       # "아이와 함께라면~", "가족 나들이 좋아요!"
   elif user_profile.age_group == "senior":
       tone = "정중하고 명확한"
       # "~입니다", "~하시면 됩니다"
   else:
       tone = "친근하고 캐주얼한"
       # "~해요", "~거예요"
   ```

3. **후속 질문 제안**
   ```python
   follow_up_questions = [
       "주차 가능한가요?",
       "어린이 프로그램 신청은 어떻게 하나요?",
       "다른 지역 도서관도 알려주세요",
       "이 도서관에 어떤 책이 있나요?"
   ]
   ```

4. **액션 버튼 생성**
   ```python
   action_buttons = [
       {"label": "지도에서 보기", "action": "show_map", "library_id": "LIB_001"},
       {"label": "길찾기", "action": "navigation", "coords": [37.xx, 127.xx]},
       {"label": "프로그램 신청", "action": "register_program", "program_id": "PRG_123"},
       {"label": "전화하기", "action": "call", "phone": "02-1234-5678"}
   ]
   ```

5. **관련 정보 링크**
   ```python
   related_info = [
       {"title": "강남구 다른 도서관 보기", "link": "/libraries?district=강남"},
       {"title": "어린이 추천 도서 목록", "link": "/books/children"},
       {"title": "10월 도서관 행사 캘린더", "link": "/events/2025-10"}
   ]
   ```

**Output:**
```python
ResponseGenerationOutput(
    main_response="""
    가족 나들이 좋아요! 아이와 함께 가기 딱 좋은 도서관 3곳을 찾았어요 😊

    🥇 **강남도서관** - 가장 추천해요!
    📍 집에서 1.2km, 걸어서 15분
    ⏰ 이번 주말 09:00-18:00

    추천 이유:
    • 어린이 전용 열람실이 넓고 쾌적해요
    • 그림책 3,500권 보유! 다양한 주제
    • 🎉 이번 주 토요일 14시 '그림책 읽어주기' 행사
    • 주차 가능 + 수유실 완비

    💡 팁: 인기 행사라 30분 전 도착을 추천해요

    ---

    🥈 **역삼작은도서관**
    📍 0.8km, 도보 10분
    ⏰ 주말 10:00-17:00

    • 소규모라 조용하고 아늑해요
    • 그림책 위주 (800권)
    • 주차 불가 (주변 공영주차장 이용)

    ---

    🥉 **대치어린이도서관**
    📍 2.5km, 버스 15분
    ⏰ 주말 09:00-18:00

    • 어린이 전문 도서관
    • 프로그램 다양 (주말 3개 운영)
    • 놀이방 있음

    어떤 도서관이 마음에 드세요? 더 궁금한 점 있으시면 물어보세요!
    """,
    follow_up_questions=[
        "강남도서관 주차는 무료인가요?",
        "그림책 읽어주기 프로그램 신청 방법은?",
        "다른 지역 도서관도 알려주세요",
        "강남도서관에 어떤 신간이 있나요?"
    ],
    related_links=[
        {"title": "강남구 도서관 전체보기", "url": "/libraries?district=강남"},
        {"title": "어린이 추천 도서", "url": "/books/children"},
        {"title": "10월 행사 캘린더", "url": "/events"}
    ],
    action_buttons=[
        {"label": "📍 지도보기", "action": "show_map"},
        {"label": "🚗 길찾기", "action": "navigation"},
        {"label": "📝 프로그램 신청", "action": "register"},
        {"label": "📞 전화하기", "action": "call"}
    ],
    confidence_score=0.91,
    response_metadata={
        "tone": "friendly_family",
        "num_recommendations": 3,
        "has_programs": True
    }
)
```

---

### LangGraph 워크플로우 설계

#### State 정의
```python
class LibraryConciergStateDict(TypedDict):
    # 필수 필드
    session_id: str
    user_query: str
    user_location: List[float]  # [lat, lon]
    current_step: Literal[
        "query_analysis", "library_retrieval",
        "content_processing", "response_generation",
        "completed", "error"
    ]

    # Query Analysis 결과
    intent: NotRequired[str]
    entities: NotRequired[Dict[str, List[str]]]
    filters: NotRequired[Dict[str, Any]]
    query_confidence: NotRequired[float]

    # Library Retrieval 결과
    retrieved_libraries: NotRequired[List[Dict[str, Any]]]
    total_found: NotRequired[int]
    search_strategy: NotRequired[str]

    # Content Processing 결과
    simplified_content: NotRequired[str]
    key_points: NotRequired[List[str]]
    step_by_step_guide: NotRequired[List[str]]
    terminology_explanations: NotRequired[Dict[str, str]]

    # Response Generation 결과
    final_response: NotRequired[str]
    follow_up_questions: NotRequired[List[str]]
    related_links: NotRequired[List[Dict[str, str]]]
    action_buttons: NotRequired[List[Dict[str, str]]]
    confidence_score: NotRequired[float]

    # 메타데이터
    chat_history: NotRequired[List[Dict[str, Any]]]
    user_profile: NotRequired[Dict[str, Any]]
    processing_times: NotRequired[Dict[str, float]]
    error_message: NotRequired[Optional[str]]
```

#### 워크플로우 다이어그램
```
START
  ↓
QueryAnalyzer
  ↓
[confidence > 0.7?]
  ↓ YES                    ↓ NO
LibraryRetriever    [Ask Clarification] → END
  ↓
[found > 0?]
  ↓ YES                    ↓ NO
ContentProcessor    [No Results Response] → END
  ↓
ResponseGenerator
  ↓
END (Completed)
```

#### 조건부 라우팅 로직
```python
def route_after_analysis(state: LibraryConciergStateDict) -> str:
    """질의 분석 후 다음 단계 결정"""

    confidence = state.get("query_confidence", 0.0)

    # 신뢰도가 낮으면 재질문
    if confidence < 0.7:
        return "ask_clarification"

    # 에러 상태 확인
    if state.get("error_message"):
        return "error"

    # 정상 진행
    return "library_retrieval"


def route_after_retrieval(state: LibraryConciergStateDict) -> str:
    """검색 결과 후 다음 단계 결정"""

    total_found = state.get("total_found", 0)

    # 검색 결과 없음
    if total_found == 0:
        return "no_results_response"

    # 검색 결과 너무 많음 (100개 이상)
    if total_found > 100:
        return "ask_refinement"

    # 정상 진행
    return "content_processing"
```

---

## 🗓️ 1주일 개발 일정 (상세)

### **Day 1 (월): 프로젝트 초기 설정 + Seoul Open API 연동**

#### 오전 (09:00-13:00)
**Task 1: 프로젝트 환경 설정**
- [ ] 기존 gov-info-assistant 복제
  ```bash
  cd /Users/sunchulkim/src
  cp -r gov-info-assistant seoul-library-concierge
  cd seoul-library-concierge
  ```
- [ ] 프로젝트명 변경
  - README.md 수정
  - pyproject.toml / setup.py 업데이트
  - Docker 파일명 수정
- [ ] 가상환경 재생성
  ```bash
  python -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  ```
- [ ] .env 파일 설정
  ```bash
  cp .env.example .env
  # Azure OpenAI 키 입력
  # Seoul Open API 키 추가
  ```

**Task 2: Seoul Open API 연동 준비**
- [ ] Seoul Open API 인증키 발급
  - http://openapi.seoul.go.kr 회원가입
  - 인증키 발급 신청
  - .env에 키 등록: `SEOUL_API_KEY=your-key`

- [ ] API 명세 문서 분석
  - 15개 API 엔드포인트 정리
  - 응답 스키마 파악
  - Rate Limit 확인

#### 오후 (14:00-18:00)
**Task 3: Seoul Open API 클라이언트 구현**
- [ ] `fastapi_server/services/seoul_api_client.py` 생성
  ```python
  class SeoulOpenAPIClient:
      def __init__(self, api_key: str):
          self.api_key = api_key
          self.base_url = "http://openapi.seoul.go.kr:8088"

      async def get_public_libraries(self) -> List[Dict]:
          """공공도서관 현황"""
          pass

      async def get_small_libraries(self) -> List[Dict]:
          """작은도서관 현황"""
          pass

      # ... 15개 API 메서드 구현
  ```

- [ ] 테스트 스크립트 작성
  ```bash
  python scripts/test_seoul_api.py
  # 3-5개 API 연동 테스트
  ```

**산출물:**
- ✅ 프로젝트 환경 구성 완료
- ✅ Seoul Open API 클라이언트 기본 구조
- ✅ API 연동 테스트 성공 (3-5개)

---

### **Day 2 (화): 데이터 수집 + 전처리 파이프라인**

#### 오전 (09:00-13:00)
**Task 1: 15개 API 데이터 수집 모듈 완성**
- [ ] `fastapi_server/services/data_collector.py` 생성
  ```python
  class LibraryDataCollector:
      def __init__(self, api_client: SeoulOpenAPIClient):
          self.api = api_client

      async def collect_all_library_data(self) -> Dict[str, Any]:
          """모든 도서관 데이터 수집"""
          results = {}

          # 병렬 처리로 속도 향상
          tasks = [
              self.api.get_public_libraries(),
              self.api.get_small_libraries(),
              self.api.get_disabled_libraries(),
              # ... 나머지 API들
          ]

          results = await asyncio.gather(*tasks)
          return self._merge_results(results)
  ```

- [ ] 에러 핸들링 및 재시도 로직
  ```python
  from tenacity import retry, stop_after_attempt, wait_exponential

  @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
  async def fetch_with_retry(self, endpoint: str):
      """재시도 로직 포함 API 호출"""
      pass
  ```

- [ ] 데이터 스키마 정의 (Pydantic)
  ```python
  # fastapi_server/models/library.py
  class Library(BaseModel):
      id: str
      name: str
      type: Literal["공공", "작은", "학교", "장애인", "스마트"]
      address: str
      district: str  # 자치구
      latitude: float
      longitude: float
      phone: Optional[str]
      open_hours: Dict[str, str]  # {"월": "09:00-22:00", ...}
      closed_days: List[str]
      facilities: List[str]
      collections_count: int
      website: Optional[str]
  ```

#### 오후 (14:00-18:00)
**Task 2: 데이터 전처리 및 청킹**
- [ ] `fastapi_server/services/data_processor.py` 생성
  ```python
  class LibraryDataProcessor:
      def __init__(self):
          self.text_splitter = RecursiveCharacterTextSplitter(
              chunk_size=500,
              chunk_overlap=50
          )

      def preprocess_library_data(self, raw_data: Dict) -> List[Document]:
          """원본 데이터 → Document 청크"""
          documents = []

          for library in raw_data['libraries']:
              # 텍스트 정제
              clean_text = self._clean_text(library)

              # 메타데이터 추출
              metadata = self._extract_metadata(library)

              # 청크 생성
              chunks = self.text_splitter.create_documents(
                  texts=[clean_text],
                  metadatas=[metadata]
              )

              documents.extend(chunks)

          return documents

      def _clean_text(self, library: Dict) -> str:
          """HTML 태그 제거, 특수문자 처리"""
          text = f"""
          도서관명: {library['name']}
          종류: {library['type']}
          위치: {library['address']}
          설명: {library.get('description', '')}
          특징: {', '.join(library.get('features', []))}
          소장자료: {library.get('collections', '')}
          """
          return re.sub(r'<[^>]+>', '', text).strip()

      def _extract_metadata(self, library: Dict) -> Dict:
          """검색 및 필터링에 사용할 메타데이터"""
          return {
              "library_id": library['id'],
              "library_name": library['name'],
              "library_type": library['type'],
              "district": library['district'],
              "location": [library['latitude'], library['longitude']],
              "has_parking": "주차" in library.get('facilities', []),
              "has_children_section": "어린이" in str(library),
              "open_weekend": library.get('open_weekend', False)
          }
  ```

- [ ] 데이터 저장
  ```python
  # 원본 데이터 저장
  with open('data/raw/libraries_raw.json', 'w') as f:
      json.dump(raw_data, f, ensure_ascii=False, indent=2)

  # 전처리된 데이터 저장
  with open('data/processed/libraries_processed.json', 'w') as f:
      json.dump(processed_data, f, ensure_ascii=False, indent=2)
  ```

**산출물:**
- ✅ 15개 API 데이터 수집 완료 (JSON 파일)
- ✅ 전처리 파이프라인 구축
- ✅ 1,000-5,000개 Document 청크 생성

---

### **Day 3 (수): Vector DB 구축 + RAG 시스템**

#### 오전 (09:00-13:00)
**Task 1: FAISS Vector Database 구축**
- [ ] `fastapi_server/services/vector_store.py` 생성
  ```python
  from langchain_openai import AzureOpenAIEmbeddings
  from langchain_community.vectorstores import FAISS

  class LibraryVectorStore:
      def __init__(self, settings: Settings):
          self.embeddings = AzureOpenAIEmbeddings(
              azure_endpoint=settings.AOAI_ENDPOINT,
              api_key=settings.AOAI_API_KEY,
              azure_deployment=settings.AOAI_DEPLOY_EMBED_3_LARGE,
              api_version=settings.AOAI_API_VERSION
          )
          self.vector_store = None

      def build_from_documents(self, documents: List[Document]):
          """Document 리스트로부터 Vector DB 생성"""
          print(f"📊 Building vector store from {len(documents)} documents...")

          self.vector_store = FAISS.from_documents(
              documents=documents,
              embedding=self.embeddings
          )

          print("✅ Vector store built successfully!")

      def save(self, path: str):
          """Vector DB 저장"""
          self.vector_store.save_local(path)

      def load(self, path: str):
          """Vector DB 로드"""
          self.vector_store = FAISS.load_local(
              path,
              self.embeddings,
              allow_dangerous_deserialization=True
          )

      def similarity_search(
          self,
          query: str,
          k: int = 5,
          filter: Optional[Dict] = None
      ) -> List[Document]:
          """유사도 검색"""
          return self.vector_store.similarity_search(
              query=query,
              k=k,
              filter=filter
          )
  ```

- [ ] Vector DB 빌드 스크립트
  ```python
  # scripts/build_vector_db.py
  async def main():
      # 1. 데이터 로드
      with open('data/processed/libraries_processed.json') as f:
          processed_data = json.load(f)

      # 2. Document 객체 생성
      documents = create_documents_from_data(processed_data)

      # 3. Vector DB 생성
      vector_store = LibraryVectorStore(settings)
      vector_store.build_from_documents(documents)

      # 4. 저장
      vector_store.save('data/vector_db/libraries')

      print(f"✅ Vector DB saved with {len(documents)} documents")

  if __name__ == "__main__":
      asyncio.run(main())
  ```

#### 오후 (14:00-18:00)
**Task 2: RAG 검색 시스템 구현**
- [ ] `fastapi_server/core/services/rag_service.py` 생성
  ```python
  class LibraryRAGService:
      def __init__(
          self,
          vector_store: LibraryVectorStore,
          api_client: SeoulOpenAPIClient
      ):
          self.vector_store = vector_store
          self.api_client = api_client

      async def hybrid_search(
          self,
          query: str,
          keywords: List[str] = None,
          filters: Dict[str, Any] = None,
          k: int = 10
      ) -> List[Library]:
          """하이브리드 검색 (Vector + Keyword)"""

          # 1. Vector Search
          vector_results = self.vector_store.similarity_search(
              query=query,
              k=k*2,  # 오버페칭
              filter=filters
          )

          # 2. Keyword Search
          if keywords:
              keyword_results = await self._keyword_search(keywords, filters)
          else:
              keyword_results = []

          # 3. Reciprocal Rank Fusion (RRF)
          merged_results = self._merge_results(
              vector_results,
              keyword_results,
              k=k
          )

          return merged_results

      def _merge_results(
          self,
          vector_results: List[Document],
          keyword_results: List[Dict],
          k: int = 10
      ) -> List[Library]:
          """RRF 알고리즘으로 결과 병합"""
          scores = defaultdict(float)

          # Vector 결과 점수
          for rank, doc in enumerate(vector_results):
              lib_id = doc.metadata['library_id']
              scores[lib_id] += 1 / (rank + 60)  # RRF constant k=60

          # Keyword 결과 점수
          for rank, lib in enumerate(keyword_results):
              lib_id = lib['id']
              scores[lib_id] += 1 / (rank + 60)

          # 정렬 및 Top-K
          ranked_ids = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)[:k]

          return [self._get_library_by_id(lid) for lid in ranked_ids]

      async def search_with_location(
          self,
          query: str,
          user_location: Tuple[float, float],
          max_distance_km: float = 5.0,
          k: int = 5
      ) -> List[Library]:
          """위치 기반 검색"""

          # 1. 하이브리드 검색
          candidates = await self.hybrid_search(query, k=k*3)

          # 2. 거리 계산
          for lib in candidates:
              lib.distance_km = self._calculate_distance(
                  user_location,
                  (lib.latitude, lib.longitude)
              )

          # 3. 거리 필터링
          nearby = [lib for lib in candidates if lib.distance_km <= max_distance_km]

          # 4. 재순위화 (거리 + 관련성)
          for lib in nearby:
              lib.final_score = (
                  0.6 * lib.relevance_score +  # 검색 관련성
                  0.4 * (1 - lib.distance_km / max_distance_km)  # 거리 점수
              )

          # 5. 정렬
          nearby.sort(key=lambda x: x.final_score, reverse=True)

          return nearby[:k]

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
  ```

- [ ] 검색 성능 테스트
  ```python
  # tests/test_rag_service.py
  @pytest.mark.asyncio
  async def test_hybrid_search():
      query = "아이랑 갈만한 도서관"
      results = await rag_service.hybrid_search(query, k=5)

      assert len(results) > 0
      assert all(r.relevance_score > 0.5 for r in results)

  @pytest.mark.asyncio
  async def test_location_search():
      query = "조용한 도서관"
      user_loc = (37.5013, 127.0397)  # 강남

      results = await rag_service.search_with_location(
          query, user_loc, max_distance_km=3.0
      )

      assert len(results) > 0
      assert all(r.distance_km <= 3.0 for r in results)
  ```

**산출물:**
- ✅ FAISS Vector DB 구축 완료
- ✅ RAG 하이브리드 검색 구현
- ✅ 위치 기반 검색 구현
- ✅ 검색 성능 테스트 통과

---

### **Day 4 (목): Multi-Agent 시스템 구현**

#### 오전 (09:00-13:00)
**Task 1: Agent 인터페이스 및 구현체 작성**

- [ ] `fastapi_server/core/agents/library_agents.py` 생성
  ```python
  # 1. QueryAnalyzer 구현
  class LibraryQueryAnalyzer(ICitizenQueryAnalyzer):
      """도서관 특화 질의 분석 Agent"""

      def __init__(self, llm: AzureChatOpenAI):
          super().__init__(name="LibraryQueryAnalyzer")
          self.llm = llm
          self.initialized = True

      async def analyze_query(
          self,
          query: str,
          context: Optional[Dict] = None
      ) -> QueryAnalysisOutput:
          """질의 분석"""

          # LLM 프롬프트
          prompt = f"""
          사용자 질문: "{query}"

          다음 정보를 JSON으로 추출하세요:
          1. intent: library_search/book_search/program_search/general
          2. entities: {{
              "target_audience": ["어린이", "청소년", "성인", "시니어"],
              "time_constraint": ["주말", "평일", "저녁"],
              "purpose": ["독서", "공부", "프로그램"],
              "location": ["강남구", "서초구", ...]
          }}
          3. filters: {{
              "library_type": ["공공", "작은", "학교"],
              "has_parking": true/false,
              "has_children_section": true/false,
              ...
          }}
          4. confidence: 0.0-1.0
          """

          response = await self.llm.ainvoke(prompt)
          result = json.loads(response.content)

          return QueryAnalysisOutput(
              processed_query=query,
              intent=result['intent'],
              entities=result['entities'],
              confidence=result['confidence'],
              # ... 기타 필드
          )


  # 2. LibraryRetriever 구현
  class LibraryRetriever(IPolicyDocumentRetriever):
      """도서관 정보 검색 Agent"""

      def __init__(self, rag_service: LibraryRAGService):
          super().__init__(name="LibraryRetriever")
          self.rag = rag_service
          self.initialized = True

      async def hybrid_search(
          self,
          query: str,
          keywords: List[str],
          category: Optional[str] = None
      ) -> DocumentRetrievalOutput:
          """하이브리드 검색"""

          filters = {}
          if category:
              filters['library_type'] = category

          libraries = await self.rag.hybrid_search(
              query=query,
              keywords=keywords,
              filters=filters,
              k=10
          )

          # Library → DocumentResult 변환
          documents = [self._library_to_document(lib) for lib in libraries]

          return DocumentRetrievalOutput(
              documents=documents,
              total_count=len(documents),
              search_strategy="hybrid"
          )


  # 3. ContentProcessor 구현
  class LibraryContentProcessor(ICitizenFriendlyProcessor):
      """시민 친화적 변환 Agent"""

      def __init__(self, llm: AzureChatOpenAI):
          super().__init__(name="LibraryContentProcessor")
          self.llm = llm
          self.initialized = True

      async def simplify_language(
          self,
          content: str,
          target_difficulty: DifficultyLevel = DifficultyLevel.BEGINNER
      ) -> str:
          """공문서 언어 → 시민 친화적 언어"""

          prompt = f"""
          다음 도서관 정보를 일반 시민이 이해하기 쉽게 변환하세요:
          - 친근한 말투 ("~해요", "~있어요")
          - 핵심 정보 강조
          - 실용적 팁 추가

          원본: {content}
          """

          response = await self.llm.ainvoke(prompt)
          return response.content

      async def extract_key_points(
          self,
          content: str,
          max_points: int = 5
      ) -> List[str]:
          """핵심 포인트 추출"""

          prompt = f"""
          다음 내용에서 핵심 정보 {max_points}개를 추출하세요:
          {content}

          형식: ["포인트1", "포인트2", ...]
          """

          response = await self.llm.ainvoke(prompt)
          return json.loads(response.content)


  # 4. ResponseGenerator 구현
  class LibraryResponseGenerator(IInteractiveResponseGenerator):
      """대화형 응답 생성 Agent"""

      def __init__(self, llm: AzureChatOpenAI):
          super().__init__(name="LibraryResponseGenerator")
          self.llm = llm
          self.initialized = True

      async def generate_response(
          self,
          query: str,
          content: str,
          chat_history: List[ChatMessage] = None
      ) -> str:
          """최종 응답 생성"""

          history_text = self._format_history(chat_history)

          prompt = f"""
          대화 기록:
          {history_text}

          사용자 질문: {query}

          도서관 정보:
          {content}

          친근하고 도움이 되는 응답을 생성하세요:
          - 이모지 활용
          - 명확한 구조 (헤딩, 리스트)
          - 실용적 팁
          - 액션 가능한 제안
          """

          response = await self.llm.ainvoke(prompt)
          return response.content

      async def suggest_follow_ups(
          self,
          query: str,
          response: str
      ) -> List[str]:
          """후속 질문 제안"""

          prompt = f"""
          사용자가 물어볼만한 후속 질문 3-5개를 제안하세요:

          원래 질문: {query}
          응답 내용: {response}

          형식: ["질문1", "질문2", ...]
          """

          result = await self.llm.ainvoke(prompt)
          return json.loads(result.content)
  ```

#### 오후 (14:00-18:00)
**Task 2: LangGraph Workflow 구현**

- [ ] `fastapi_server/core/workflow/library_workflow.py` 생성
  ```python
  from langgraph.graph import StateGraph, END
  from langgraph.checkpoint.memory import MemorySaver

  class LibraryConciergWorkflowBuilder:
      """도서관 컨시어지 워크플로우"""

      def __init__(
          self,
          query_analyzer: LibraryQueryAnalyzer,
          retriever: LibraryRetriever,
          processor: LibraryContentProcessor,
          generator: LibraryResponseGenerator
      ):
          self.query_analyzer = query_analyzer
          self.retriever = retriever
          self.processor = processor
          self.generator = generator

      def build_graph(self) -> StateGraph:
          """LangGraph 빌드"""

          graph = StateGraph(LibraryConciergStateDict)

          # 노드 추가
          graph.add_node("query_analysis", self._query_analysis_node)
          graph.add_node("library_retrieval", self._library_retrieval_node)
          graph.add_node("content_processing", self._content_processing_node)
          graph.add_node("response_generation", self._response_generation_node)

          # 시작점
          graph.set_entry_point("query_analysis")

          # 엣지
          graph.add_conditional_edges(
              "query_analysis",
              self._route_after_analysis,
              {
                  "library_retrieval": "library_retrieval",
                  "ask_clarification": END,
                  "error": END
              }
          )

          graph.add_conditional_edges(
              "library_retrieval",
              self._route_after_retrieval,
              {
                  "content_processing": "content_processing",
                  "no_results": END,
                  "error": END
              }
          )

          graph.add_edge("content_processing", "response_generation")
          graph.add_edge("response_generation", END)

          return graph

      async def _query_analysis_node(
          self,
          state: LibraryConciergStateDict
      ) -> LibraryConciergStateDict:
          """질의 분석 노드"""

          input_data = QueryAnalysisInput(
              query=state["user_query"],
              session_id=state["session_id"],
              context={"location": state.get("user_location")}
          )

          result = await self.query_analyzer.process(input_data)

          if result.is_success():
              output = result.get_data()
              return {
                  **state,
                  "intent": output.intent,
                  "entities": output.entities,
                  "filters": output.filters,
                  "query_confidence": output.confidence,
                  "current_step": "query_analysis"
              }
          else:
              return {
                  **state,
                  "current_step": "error",
                  "error_message": result.get_error()
              }

      # ... 나머지 노드 구현 (retrieval, processing, generation)

      def _route_after_analysis(
          self,
          state: LibraryConciergStateDict
      ) -> str:
          """분석 후 라우팅"""

          confidence = state.get("query_confidence", 0.0)

          if confidence < 0.7:
              return "ask_clarification"
          elif state.get("error_message"):
              return "error"
          else:
              return "library_retrieval"

      def create_workflow(self):
          """실행 가능한 워크플로우 생성"""
          graph = self.build_graph()
          checkpointer = MemorySaver()
          return graph.compile(checkpointer=checkpointer)
  ```

- [ ] Agent 단위 테스트
  ```python
  # tests/test_library_agents.py

  @pytest.mark.asyncio
  async def test_query_analyzer():
      analyzer = LibraryQueryAnalyzer(llm)

      result = await analyzer.analyze_query(
          "아이랑 주말에 갈만한 도서관"
      )

      assert result.intent == "library_search"
      assert "어린이" in result.entities.get("target_audience", [])
      assert result.confidence > 0.7

  @pytest.mark.asyncio
  async def test_workflow_execution():
      workflow = builder.create_workflow()

      initial_state = {
          "session_id": "test_123",
          "user_query": "강남구 도서관 추천해줘",
          "user_location": [37.5013, 127.0397],
          "current_step": "query_analysis"
      }

      final_state = await workflow.ainvoke(initial_state)

      assert final_state["current_step"] == "completed"
      assert final_state["final_response"]
      assert len(final_state["retrieved_libraries"]) > 0
  ```

**산출물:**
- ✅ 4개 Agent 구현 완료
- ✅ LangGraph Workflow 구현
- ✅ Agent 단위 테스트 통과
- ✅ 워크플로우 E2E 테스트 통과

---

### **Day 5 (금): FastAPI 백엔드 API 개발**

#### 오전 (09:00-13:00)
**Task 1: API 엔드포인트 구현**

- [ ] `fastapi_server/api/v1/library.py` 생성
  ```python
  from fastapi import APIRouter, HTTPException, Depends
  from typing import List, Optional

  router = APIRouter()

  @router.post("/search")
  async def search_libraries(
      request: LibrarySearchRequest,
      rag_service: LibraryRAGService = Depends(get_rag_service)
  ) -> LibrarySearchResponse:
      """도서관 검색"""

      try:
          libraries = await rag_service.search_with_location(
              query=request.query,
              user_location=(request.latitude, request.longitude),
              max_distance_km=request.max_distance_km,
              k=request.limit
          )

          return LibrarySearchResponse(
              success=True,
              libraries=libraries,
              total=len(libraries)
          )

      except Exception as e:
          raise HTTPException(status_code=500, detail=str(e))


  @router.get("/libraries/{library_id}")
  async def get_library_detail(
      library_id: str,
      service: LibraryRAGService = Depends(get_rag_service)
  ) -> LibraryDetailResponse:
      """도서관 상세 정보"""

      library = await service.get_library_by_id(library_id)

      if not library:
          raise HTTPException(status_code=404, detail="Library not found")

      return LibraryDetailResponse(
          success=True,
          library=library
      )


  @router.get("/programs")
  async def search_programs(
      query: Optional[str] = None,
      district: Optional[str] = None,
      age_group: Optional[str] = None,
      limit: int = 10
  ) -> ProgramSearchResponse:
      """강좌/프로그램 검색"""
      # 구현...


  @router.get("/books/popular")
  async def get_popular_books(
      limit: int = 100
  ) -> PopularBooksResponse:
      """인기 대출 도서 100선"""
      # 구현...


  @router.get("/books/new")
  async def get_new_books(
      library_id: Optional[str] = None,
      limit: int = 20
  ) -> NewBooksResponse:
      """신간 도서"""
      # 구현...
  ```

- [ ] `fastapi_server/api/v1/chat.py` 수정
  ```python
  @router.post("/message")
  async def send_message(
      request: ChatMessageRequest,
      workflow: LibraryConciergWorkflow = Depends(get_workflow)
  ) -> ChatMessageResponse:
      """챗봇 메시지 전송 (LangGraph 워크플로우 실행)"""

      try:
          # 초기 상태 생성
          initial_state = {
              "session_id": request.session_id,
              "user_query": request.message,
              "user_location": request.location,
              "current_step": "query_analysis",
              "chat_history": request.chat_history or []
          }

          # 워크플로우 실행
          final_state = await workflow.ainvoke(initial_state)

          return ChatMessageResponse(
              success=True,
              response=final_state["final_response"],
              follow_up_questions=final_state.get("follow_up_questions", []),
              action_buttons=final_state.get("action_buttons", []),
              related_libraries=final_state.get("retrieved_libraries", [])
          )

      except Exception as e:
          logger.error(f"Chat error: {e}", exc_info=True)
          raise HTTPException(status_code=500, detail=str(e))
  ```

- [ ] Request/Response 모델 정의
  ```python
  # fastapi_server/models/library.py

  class LibrarySearchRequest(BaseModel):
      query: str
      latitude: float
      longitude: float
      max_distance_km: float = 5.0
      limit: int = 10
      filters: Optional[Dict[str, Any]] = None

  class LibrarySearchResponse(BaseModel):
      success: bool
      libraries: List[Library]
      total: int

  class ChatMessageRequest(BaseModel):
      session_id: str
      message: str
      location: Optional[List[float]] = None
      chat_history: Optional[List[Dict]] = None

  class ChatMessageResponse(BaseModel):
      success: bool
      response: str
      follow_up_questions: List[str] = []
      action_buttons: List[Dict[str, str]] = []
      related_libraries: List[Library] = []
  ```

#### 오후 (14:00-18:00)
**Task 2: API 통합 테스트 및 최적화**

- [ ] API 테스트 (Postman/httpx)
  ```python
  # tests/integration/test_library_api.py

  @pytest.mark.asyncio
  async def test_search_libraries_api():
      async with AsyncClient(app=app, base_url="http://test") as client:
          response = await client.post("/api/v1/library/search", json={
              "query": "강남구 도서관",
              "latitude": 37.5013,
              "longitude": 127.0397,
              "max_distance_km": 3.0,
              "limit": 5
          })

          assert response.status_code == 200
          data = response.json()
          assert data["success"] == True
          assert len(data["libraries"]) > 0

  @pytest.mark.asyncio
  async def test_chat_message_api():
      async with AsyncClient(app=app, base_url="http://test") as client:
          response = await client.post("/api/v1/chat/message", json={
              "session_id": "test_123",
              "message": "아이랑 주말에 갈만한 도서관 추천해줘",
              "location": [37.5013, 127.0397]
          })

          assert response.status_code == 200
          data = response.json()
          assert data["success"] == True
          assert data["response"]
          assert len(data["follow_up_questions"]) > 0
  ```

- [ ] 에러 핸들링 강화
  ```python
  # fastapi_server/core/error_handlers.py

  @app.exception_handler(ValueError)
  async def value_error_handler(request, exc):
      return JSONResponse(
          status_code=400,
          content={"success": False, "error": str(exc)}
      )

  @app.exception_handler(Exception)
  async def general_exception_handler(request, exc):
      logger.error(f"Unhandled error: {exc}", exc_info=True)
      return JSONResponse(
          status_code=500,
          content={"success": False, "error": "Internal server error"}
      )
  ```

- [ ] 로깅 설정
  ```python
  # fastapi_server/core/logging_config.py

  import structlog

  structlog.configure(
      processors=[
          structlog.stdlib.filter_by_level,
          structlog.stdlib.add_logger_name,
          structlog.stdlib.add_log_level,
          structlog.stdlib.PositionalArgumentsFormatter(),
          structlog.processors.TimeStamper(fmt="iso"),
          structlog.processors.StackInfoRenderer(),
          structlog.processors.format_exc_info,
          structlog.processors.JSONRenderer()
      ],
      wrapper_class=structlog.stdlib.BoundLogger,
      logger_factory=structlog.stdlib.LoggerFactory(),
      cache_logger_on_first_use=True,
  )
  ```

- [ ] 성능 최적화
  ```python
  # 캐싱
  from functools import lru_cache

  @lru_cache(maxsize=100)
  def get_library_by_id(library_id: str) -> Library:
      """도서관 정보 캐싱"""
      pass

  # 비동기 처리
  async def fetch_multiple_apis():
      """여러 API 병렬 호출"""
      tasks = [
          api_client.get_public_libraries(),
          api_client.get_programs(),
          api_client.get_new_books()
      ]
      results = await asyncio.gather(*tasks)
      return results
  ```

**산출물:**
- ✅ FastAPI 백엔드 완성
- ✅ 8-10개 API 엔드포인트 구현
- ✅ API 문서 (Swagger UI: /docs)
- ✅ 통합 테스트 통과
- ✅ 에러 핸들링 및 로깅 완료

---

### **Day 6 (토): Streamlit UI 개발**

#### 오전 (09:00-13:00)
**Task 1: Streamlit 메인 화면 구현**

- [ ] `streamlit_app/main.py` 수정
  ```python
  import streamlit as st
  import folium
  from streamlit_folium import folium_static

  st.set_page_config(
      page_title="우리동네 도서관 컨시어지",
      page_icon="📚",
      layout="wide"
  )

  # 사이드바
  with st.sidebar:
      st.title("🏛️ 도서관 컨시어지")

      page = st.radio(
          "메뉴",
          ["🏠 홈", "🗺️ 도서관 찾기", "📖 도서 검색",
           "🎓 강좌/행사", "💬 AI 챗봇"]
      )

      st.divider()

      # 위치 설정
      st.subheader("📍 내 위치")
      user_location = st.text_input(
          "주소 입력",
          placeholder="예: 강남구 역삼동"
      )

      if user_location:
          # 주소 → 좌표 변환 (Geocoding)
          coords = geocode_address(user_location)
          st.success(f"위치: {coords}")

  # 메인 화면
  if page == "🏠 홈":
      st.title("📚 우리동네 도서관 컨시어지")
      st.markdown("""
      **도서관 찾기, 이제 물어보기만 하세요!**

      서울시 모든 도서관 정보를 AI가 분석해서
      당신에게 딱 맞는 도서관, 책, 프로그램을 추천해드립니다.
      """)

      # 빠른 검색
      col1, col2 = st.columns([3, 1])
      with col1:
          quick_query = st.text_input(
              "💬 AI에게 물어보세요",
              placeholder="예: 아이랑 주말에 갈만한 도서관 추천해줘"
          )
      with col2:
          st.write("")  # 간격
          search_btn = st.button("검색", type="primary")

      if search_btn and quick_query:
          with st.spinner("🔍 AI가 검색 중..."):
              response = send_chat_message(quick_query, user_coords)
              st.markdown(response["response"])

      # 내 주변 도서관
      st.subheader("🗺️ 내 주변 도서관")

      if user_coords:
          nearby_libraries = search_nearby_libraries(user_coords, radius_km=2)

          # 지도 표시
          m = folium.Map(
              location=user_coords,
              zoom_start=14
          )

          for lib in nearby_libraries:
              folium.Marker(
                  location=[lib.latitude, lib.longitude],
                  popup=lib.name,
                  tooltip=f"{lib.name} ({lib.distance_km:.1f}km)",
                  icon=folium.Icon(color=get_library_color(lib.type))
              ).add_to(m)

          folium_static(m, width=1200, height=500)

          # 리스트 표시
          for lib in nearby_libraries[:3]:
              with st.expander(f"📚 {lib.name} ({lib.distance_km:.1f}km)"):
                  st.write(f"**주소:** {lib.address}")
                  st.write(f"**운영시간:** {lib.open_hours}")
                  st.write(f"**전화:** {lib.phone}")

                  col1, col2, col3 = st.columns(3)
                  with col1:
                      st.button("🗺️ 지도보기", key=f"map_{lib.id}")
                  with col2:
                      st.button("📞 전화하기", key=f"call_{lib.id}")
                  with col3:
                      st.button("💬 AI에게 물어보기", key=f"ask_{lib.id}")
  ```

- [ ] 지도 시각화 유틸리티
  ```python
  # streamlit_app/utils/map_utils.py

  def create_library_map(libraries: List[Library], center: List[float]) -> folium.Map:
      """도서관 지도 생성"""

      m = folium.Map(location=center, zoom_start=13)

      # 도서관 종류별 색상
      color_map = {
          "공공": "blue",
          "작은": "green",
          "학교": "orange",
          "장애인": "purple",
          "스마트": "red"
      }

      for lib in libraries:
          # 마커 추가
          folium.Marker(
              location=[lib.latitude, lib.longitude],
              popup=create_popup_html(lib),
              tooltip=f"{lib.name}",
              icon=folium.Icon(
                  color=color_map.get(lib.type, "gray"),
                  icon="book",
                  prefix="fa"
              )
          ).add_to(m)

      return m

  def create_popup_html(library: Library) -> str:
      """마커 팝업 HTML 생성"""
      return f"""
      <div style="width: 250px;">
          <h4>{library.name}</h4>
          <p><b>종류:</b> {library.type}</p>
          <p><b>거리:</b> {library.distance_km:.1f}km</p>
          <p><b>운영:</b> {library.open_hours.get('오늘', 'N/A')}</p>
          <p><b>전화:</b> {library.phone}</p>
          <a href="/library/{library.id}" target="_blank">상세보기</a>
      </div>
      """
  ```

#### 오후 (14:00-18:00)
**Task 2: 챗봇 및 상세 페이지 구현**

- [ ] `streamlit_app/pages/chatbot.py` 생성
  ```python
  import streamlit as st
  from streamlit_chat import message

  st.title("💬 AI 도서관 친구")

  # 세션 초기화
  if "messages" not in st.session_state:
      st.session_state.messages = []
      st.session_state.session_id = generate_session_id()

  # 채팅 기록 표시
  for idx, msg in enumerate(st.session_state.messages):
      message(
          msg["content"],
          is_user=(msg["role"] == "user"),
          key=f"msg_{idx}"
      )

  # 입력창
  user_input = st.chat_input("도서관에 대해 무엇이든 물어보세요")

  if user_input:
      # 사용자 메시지 추가
      st.session_state.messages.append({
          "role": "user",
          "content": user_input
      })

      # AI 응답 받기
      with st.spinner("🤔 생각 중..."):
          response = send_chat_message(
              message=user_input,
              session_id=st.session_state.session_id,
              location=get_user_location()
          )

      # AI 메시지 추가
      st.session_state.messages.append({
          "role": "assistant",
          "content": response["response"]
      })

      # 후속 질문 제안
      if response.get("follow_up_questions"):
          st.subheader("💡 이런 것도 물어보세요:")
          for q in response["follow_up_questions"]:
              if st.button(q, key=f"followup_{hash(q)}"):
                  st.session_state.messages.append({
                      "role": "user",
                      "content": q
                  })
                  st.rerun()

      # 관련 도서관 표시
      if response.get("related_libraries"):
          st.subheader("📍 관련 도서관")
          for lib in response["related_libraries"]:
              with st.expander(f"{lib['name']}"):
                  st.write(lib["description"])

      st.rerun()
  ```

- [ ] `streamlit_app/pages/library_finder.py` 생성
  ```python
  st.title("🗺️ 도서관 찾기")

  # 필터
  col1, col2, col3 = st.columns(3)

  with col1:
      library_type = st.multiselect(
          "도서관 종류",
          ["공공", "작은", "학교", "장애인", "스마트"],
          default=["공공", "작은"]
      )

  with col2:
      district = st.selectbox(
          "자치구",
          ["전체"] + get_seoul_districts()
      )

  with col3:
      max_distance = st.slider(
          "최대 거리 (km)",
          min_value=0.5,
          max_value=10.0,
          value=3.0,
          step=0.5
      )

  # 추가 필터
  with st.expander("🔍 상세 필터"):
      has_parking = st.checkbox("주차 가능")
      has_children = st.checkbox("어린이 시설")
      open_now = st.checkbox("지금 운영중")
      open_weekend = st.checkbox("주말 운영")

  # 검색 버튼
  if st.button("검색", type="primary"):
      filters = {
          "library_type": library_type,
          "district": district if district != "전체" else None,
          "has_parking": has_parking,
          "has_children_section": has_children,
          "open_now": open_now,
          "open_weekend": open_weekend
      }

      results = search_libraries_with_filters(
          user_location=get_user_location(),
          max_distance_km=max_distance,
          filters=filters
      )

      # 결과 표시
      st.success(f"총 {len(results)}개의 도서관을 찾았습니다")

      # 지도
      m = create_library_map(results, get_user_location())
      folium_static(m)

      # 리스트
      for lib in results:
          render_library_card(lib)
  ```

- [ ] `streamlit_app/pages/book_search.py` 생성
  ```python
  st.title("📖 도서 검색")

  tab1, tab2, tab3 = st.tabs(["🔥 인기 도서", "🆕 신간", "🔍 검색"])

  with tab1:
      st.subheader("서울도서관 인기 대출 100선")

      popular_books = get_popular_books()

      # 카테고리 필터
      category = st.selectbox(
          "카테고리",
          ["전체", "소설", "에세이", "인문", "경제경영", "자기계발"]
      )

      # 책 그리드
      cols = st.columns(4)
      for idx, book in enumerate(popular_books):
          with cols[idx % 4]:
              st.image(book.cover_image, use_column_width=True)
              st.write(f"**{book.title}**")
              st.caption(f"{book.author} | {book.publisher}")

              if st.button("소장 도서관", key=f"book_{book.id}"):
                  libraries = find_libraries_with_book(book.id)
                  st.write(f"{len(libraries)}곳에서 소장")

  with tab2:
      st.subheader("이번 주 신간 도서")
      # 신간 리스트...

  with tab3:
      query = st.text_input("도서명 또는 저자명")
      if query:
          # 검색 결과...
  ```

- [ ] 반응형 컴포넌트
  ```python
  # streamlit_app/components/library_card.py

  def render_library_card(library: Library):
      """도서관 카드 렌더링"""

      with st.container():
          col1, col2 = st.columns([1, 3])

          with col1:
              # 아이콘/이미지
              st.markdown(f"### {get_library_icon(library.type)}")
              st.metric("거리", f"{library.distance_km:.1f}km")

          with col2:
              st.markdown(f"### {library.name}")
              st.write(f"**{library.type}도서관** | {library.district}")

              # 상태 뱃지
              if library.is_open_now():
                  st.success("✅ 지금 운영중")
              else:
                  st.error("🚫 운영 종료")

              # 정보
              with st.expander("상세 정보"):
                  st.write(f"📍 주소: {library.address}")
                  st.write(f"📞 전화: {library.phone}")
                  st.write(f"⏰ 운영시간: {library.open_hours}")
                  st.write(f"📚 소장 도서: {library.collections_count:,}권")

                  if library.facilities:
                      st.write(f"🏢 편의시설: {', '.join(library.facilities)}")

              # 액션 버튼
              col_a, col_b, col_c, col_d = st.columns(4)
              with col_a:
                  st.button("🗺️ 지도", key=f"map_{library.id}")
              with col_b:
                  st.button("🚗 길찾기", key=f"nav_{library.id}")
              with col_c:
                  st.button("📞 전화", key=f"call_{library.id}")
              with col_d:
                  st.button("💬 물어보기", key=f"ask_{library.id}")

          st.divider()
  ```

**산출물:**
- ✅ Streamlit UI 완성
- ✅ 5개 주요 페이지 구현 (홈, 도서관 찾기, 도서 검색, 강좌, 챗봇)
- ✅ 지도 기반 검색 기능
- ✅ 반응형 레이아웃

---

### **Day 7 (일): 통합 테스트, 배포 준비, 문서화**

#### 오전 (09:00-13:00)
**Task 1: 통합 테스트 및 버그 수정**

- [ ] E2E 테스트 시나리오
  ```python
  # tests/e2e/test_user_scenarios.py

  @pytest.mark.e2e
  async def test_scenario_find_library_for_children():
      """시나리오: 아이와 갈 도서관 찾기"""

      # 1. 챗봇에 질문
      response = await chat_service.send_message(
          session_id="e2e_test",
          message="아이랑 주말에 갈만한 도서관 추천해줘",
          location=[37.5013, 127.0397]
      )

      # 2. 응답 검증
      assert response["success"] == True
      assert "강남" in response["response"] or "역삼" in response["response"]
      assert len(response["related_libraries"]) > 0

      # 3. 도서관 상세 조회
      first_library = response["related_libraries"][0]
      detail = await library_service.get_library_detail(first_library["id"])

      assert detail["has_children_section"] == True
      assert detail["open_weekend"] == True

      # 4. 프로그램 확인
      programs = await program_service.get_programs_by_library(
          first_library["id"]
      )

      assert any("어린이" in p["name"] for p in programs)


  @pytest.mark.e2e
  async def test_scenario_book_search():
      """시나리오: 인기 도서 검색 및 소장 도서관 찾기"""

      # 1. 인기 도서 목록
      popular_books = await book_service.get_popular_books(limit=10)
      assert len(popular_books) == 10

      # 2. 첫 번째 도서 선택
      book = popular_books[0]

      # 3. 소장 도서관 검색
      libraries = await library_service.find_libraries_with_book(
          book_id=book["id"],
          user_location=[37.5013, 127.0397],
          max_distance_km=5.0
      )

      assert len(libraries) > 0
      assert all(lib["distance_km"] <= 5.0 for lib in libraries)
  ```

- [ ] 성능 테스트
  ```python
  # tests/performance/test_response_time.py

  import time

  @pytest.mark.performance
  async def test_chat_response_time():
      """챗봇 응답 시간 < 5초"""

      start = time.time()

      response = await chat_service.send_message(
          session_id="perf_test",
          message="강남구 도서관 추천해줘",
          location=[37.5013, 127.0397]
      )

      elapsed = time.time() - start

      assert elapsed < 5.0, f"응답 시간 {elapsed:.2f}초 (목표: 5초 미만)"


  @pytest.mark.performance
  async def test_search_response_time():
      """검색 응답 시간 < 2초"""

      start = time.time()

      results = await rag_service.hybrid_search(
          query="어린이 도서관",
          k=10
      )

      elapsed = time.time() - start

      assert elapsed < 2.0, f"검색 시간 {elapsed:.2f}초 (목표: 2초 미만)"
  ```

- [ ] 버그 수정 및 리팩토링
  - 테스트 실패 케이스 수정
  - 코드 중복 제거
  - 타입 힌트 추가
  - Docstring 작성

- [ ] 코드 품질 검사
  ```bash
  # 포맷팅
  black fastapi_server streamlit_app tests
  isort fastapi_server streamlit_app tests

  # 린팅
  flake8 fastapi_server streamlit_app

  # 타입 체킹
  mypy fastapi_server
  ```

#### 오후 (14:00-18:00)
**Task 2: 배포 준비 및 문서화**

- [ ] Docker 설정 업데이트
  ```yaml
  # docker-compose.yml
  version: '3.8'

  services:
    fastapi:
      build:
        context: .
        dockerfile: Dockerfile.server
      ports:
        - "8000:8000"
      environment:
        - AOAI_ENDPOINT=${AOAI_ENDPOINT}
        - AOAI_API_KEY=${AOAI_API_KEY}
        - SEOUL_API_KEY=${SEOUL_API_KEY}
      volumes:
        - ./data:/app/data
        - ./logs:/app/logs
      restart: unless-stopped

    streamlit:
      build:
        context: .
        dockerfile: Dockerfile.client
      ports:
        - "8501:8501"
      environment:
        - SERVER_URL=http://fastapi:8000
      depends_on:
        - fastapi
      restart: unless-stopped
  ```

- [ ] 환경 변수 문서화
  ```bash
  # .env.example 업데이트

  # ===== Azure OpenAI =====
  AOAI_ENDPOINT=https://your-instance.openai.azure.com/
  AOAI_API_KEY=your-api-key
  AOAI_DEPLOY_GPT4O=gpt-4o
  AOAI_DEPLOY_GPT4O_MINI=gpt-4o-mini
  AOAI_DEPLOY_EMBED_3_LARGE=text-embedding-3-large

  # ===== Seoul Open API =====
  SEOUL_API_KEY=your-seoul-api-key

  # ===== Application =====
  SERVER_URL=http://localhost:8000
  CLIENT_URL=http://localhost:8501
  LOG_LEVEL=INFO
  ```

- [ ] README.md 작성
  ```markdown
  # 우리동네 도서관 컨시어지 🏛️

  서울시민을 위한 AI 기반 도서관 정보 통합 서비스

  ## 주요 기능

  - 🤖 AI 챗봇 상담
  - 🗺️ 위치 기반 도서관 검색
  - 📚 도서 검색 (인기 대출, 신간)
  - 🎓 강좌/행사 정보
  - 📊 통합 대시보드

  ## 빠른 시작

  ### Docker로 실행 (권장)

  \`\`\`bash
  # 1. 환경 변수 설정
  cp .env.example .env
  # .env 파일 편집 (API 키 입력)

  # 2. 도커 실행
  docker-compose up --build

  # 3. 브라우저에서 접속
  # - Streamlit: http://localhost:8501
  # - FastAPI: http://localhost:8000/docs
  \`\`\`

  ### 로컬 개발 환경

  \`\`\`bash
  # 1. 가상환경 생성
  python -m venv venv
  source venv/bin/activate

  # 2. 의존성 설치
  pip install -r requirements.txt
  pip install -r requirements-client.txt

  # 3. Vector DB 구축
  python scripts/build_vector_db.py

  # 4. 서버 실행 (Terminal 1)
  cd fastapi_server
  python main.py

  # 5. 클라이언트 실행 (Terminal 2)
  cd streamlit_app
  streamlit run main.py
  \`\`\`

  ## 기술 스택

  - **AI/ML**: Azure OpenAI, LangChain, LangGraph, FAISS
  - **Backend**: FastAPI, Pydantic, SQLAlchemy
  - **Frontend**: Streamlit, Folium
  - **Infra**: Docker, pytest

  ## API 사용 예시

  ### 도서관 검색

  \`\`\`bash
  curl -X POST http://localhost:8000/api/v1/library/search \
    -H "Content-Type: application/json" \
    -d '{
      "query": "강남구 도서관",
      "latitude": 37.5013,
      "longitude": 127.0397,
      "max_distance_km": 3.0
    }'
  \`\`\`

  ### 챗봇 대화

  \`\`\`bash
  curl -X POST http://localhost:8000/api/v1/chat/message \
    -H "Content-Type: application/json" \
    -d '{
      "session_id": "user123",
      "message": "아이랑 주말에 갈만한 도서관 추천해줘",
      "location": [37.5013, 127.0397]
    }'
  \`\`\`

  ## 테스트

  \`\`\`bash
  # 전체 테스트
  pytest

  # 커버리지 포함
  pytest --cov=fastapi_server --cov=streamlit_app

  # E2E 테스트만
  pytest -m e2e
  \`\`\`

  ## 라이선스

  MIT License

  ## 문의

  서울시 디지털정책과
  - 이메일: digital@seoul.go.kr
  - 전화: 02-1234-5678
  ```

- [ ] CLAUDE.md 업데이트
  ```markdown
  # CLAUDE.md

  ## Project: 우리동네 도서관 컨시어지

  ### Architecture

  **Multi-Agent System (4 Agents)**
  1. LibraryQueryAnalyzer - 질의 분석
  2. LibraryRetriever - 도서관 검색 (RAG)
  3. LibraryContentProcessor - 시민 친화적 변환
  4. LibraryResponseGenerator - 대화형 응답

  **Data Sources**
  - Seoul Open API (15개 엔드포인트)
  - Vector DB (FAISS) - 3072-dim embeddings

  ### Key Files

  - `fastapi_server/services/seoul_api_client.py` - Seoul API 연동
  - `fastapi_server/services/vector_store.py` - Vector DB 관리
  - `fastapi_server/core/agents/library_agents.py` - Agent 구현
  - `fastapi_server/core/workflow/library_workflow.py` - LangGraph

  ### Common Tasks

  **Vector DB 재구축**
  \`\`\`bash
  python scripts/build_vector_db.py
  \`\`\`

  **새 Agent 추가**
  1. `library_agents.py`에 Agent 클래스 구현
  2. `library_workflow.py`에 노드 추가
  3. State 정의 업데이트

  **API 엔드포인트 추가**
  1. `fastapi_server/api/v1/` 에 라우터 추가
  2. Request/Response 모델 정의
  3. `main.py`에 라우터 등록
  ```

- [ ] 배포 테스트
  ```bash
  # Docker 빌드 및 실행
  docker-compose build
  docker-compose up

  # Health check
  curl http://localhost:8000/api/v1/health

  # Streamlit 접속 확인
  open http://localhost:8501
  ```

**산출물:**
- ✅ 완성된 "우리동네 도서관 컨시어지" 서비스
- ✅ Docker 배포 가능 상태
- ✅ 완전한 프로젝트 문서
- ✅ 테스트 커버리지 > 80%

---

## 📈 성능 목표 및 KPI

### 기술 성능
- **챗봇 응답 시간:** < 5초
- **검색 응답 시간:** < 2초
- **Vector 검색 정확도:** > 85%
- **시스템 가용성:** > 99%
- **동시 사용자 처리:** 50명 이상

### 사용자 경험
- **질의 이해 정확도:** > 90%
- **추천 만족도:** > 85%
- **UI 로딩 시간:** < 3초

---

## 🚀 추후 확장 계획 (Phase 2-4)

### **Phase 2: 개인화 및 알림 (2주)**
- 회원 시스템 (로그인/회원가입)
- 즐겨찾기 도서관
- 관심 강좌 알림
- 독서 이력 기반 추천

**기술 추가:**
- PostgreSQL (사용자 DB)
- Redis (세션/캐시)
- Celery (알림 스케줄링)

### **Phase 3: 실시간 대출 시스템 연동 (3주)**
- 도서 실시간 재고 확인
- 도서 예약 기능
- 대출 가능 여부 실시간 조회
- 반납일 알림

**기술 추가:**
- WebSocket (실시간 알림)
- 도서관 통합 시스템 API 연동

### **Phase 4: 커뮤니티 및 소셜 기능 (3주)**
- 도서 리뷰 및 평점
- 독서 모임 매칭
- 독서 챌린지
- 사용자 간 추천

**기술 추가:**
- Next.js (커뮤니티 프론트)
- GraphQL
- S3 (이미지 저장)

---

## 📊 예상 효과

### 시민 편익
- ✅ 도서관 정보 접근성 **300% 향상**
- ✅ 검색 소요 시간 **80% 단축** (평균 5분 → 1분)
- ✅ 도서관 방문 만족도 **25% 증가**

### 도서관 운영
- ✅ 도서관 이용률 **30% 증가**
- ✅ 강좌 신청률 **40% 증가**
- ✅ 시민 문의 **50% 감소** (AI 챗봇 대응)

### 정책 효과
- ✅ 데이터 기반 도서 구매 의사결정
- ✅ 수요 맞춤형 강좌 개설
- ✅ 도서관 신규 설립 위치 분석

---

## 💰 예산 계획 (참고)

### 개발 비용
- 인건비 (1인 1주): 무료 (공무원 자체 개발)

### 운영 비용 (월간)
- Azure OpenAI API: 약 $100-200 (사용량 기준)
- 서버 호스팅: 약 $50-100 (AWS/Azure)
- **총 월 운영비: 약 $150-300**

### ROI
- 기존 콜센터 문의 처리 비용 감소: 월 약 $500
- 도서관 이용률 증가 효과: 측정 불가 (정성적)
- **6개월 내 투자 회수 예상**

---

## ⚠️ 리스크 관리

### 기술 리스크
| 리스크 | 확률 | 영향 | 대응 방안 |
|--------|------|------|----------|
| Seoul Open API Rate Limit | 중 | 중 | 캐싱 전략, API 키 복수 운영 |
| Vector DB 성능 저하 | 중 | 중 | 인덱스 최적화, 샤딩 |
| Azure OpenAI 비용 초과 | 중 | 중 | 사용량 모니터링, 토큰 최적화 |
| 데이터 품질 문제 | 중 | 중 | 데이터 검증 로직, 수동 큐레이션 |

### 운영 리스크
| 리스크 | 확률 | 영향 | 대응 방안 |
|--------|------|------|----------|
| 사용자 급증 (서버 과부하) | 중 | 중 | Auto-scaling, Load Balancer |
| 악의적 사용 (스팸) | 중 | 중 | Rate Limiting, CAPTCHA |
| 개인정보 유출 | 낮 | 높 | 최소 수집, 암호화, 정기 감사 |

---

## 📞 프로젝트 팀

### 역할 및 책임
- **프로젝트 매니저:** 서울시 디지털정책과 OOO 주무관
- **개발자:** OOO (Full-stack, AI/ML)
- **데이터 관리:** 서울시 정보공개정책과 (Open API 관리)
- **도메인 전문가:** 서울시 평생교육과 (도서관 정책)

---

## 📅 마일스톤

| 날짜 | 마일스톤 | 산출물 |
|------|----------|--------|
| Day 1 | 환경 설정 + API 연동 | Seoul API 클라이언트 |
| Day 2 | 데이터 수집 + 전처리 | 5,000개 Document 청크 |
| Day 3 | Vector DB + RAG | FAISS DB, 하이브리드 검색 |
| Day 4 | Multi-Agent 구현 | 4개 Agent, LangGraph |
| Day 5 | FastAPI 백엔드 | 10개 API 엔드포인트 |
| Day 6 | Streamlit UI | 5개 페이지 |
| Day 7 | 테스트 + 배포 | Docker 이미지, 문서 |

---

## ✅ 체크리스트

### 개발 완료 기준
- [ ] 15개 Seoul Open API 연동 완료
- [ ] Vector DB 구축 (3,000개 이상 문서)
- [ ] 4개 Agent 구현 및 테스트 통과
- [ ] LangGraph 워크플로우 동작
- [ ] 10개 이상 API 엔드포인트
- [ ] Streamlit 5개 페이지 구현
- [ ] Docker 배포 성공
- [ ] 테스트 커버리지 > 80%
- [ ] 챗봇 응답 시간 < 5초
- [ ] 문서화 완료

### 품질 기준
- [ ] 코드 포맷팅 (black, isort)
- [ ] 린팅 통과 (flake8)
- [ ] 타입 체크 (mypy)
- [ ] 단위 테스트 작성
- [ ] E2E 테스트 시나리오 3개 이상
- [ ] API 문서 (Swagger)
- [ ] 사용자 매뉴얼
- [ ] 개발 가이드 (CLAUDE.md)

---

**개발 시작일:** 2025년 10월 13일 (월)
**개발 완료 목표일:** 2025년 10월 19일 (일)
**배포 예정일:** 2025년 10월 20일 (월)

**프로젝트 비전:** 서울시민 누구나 쉽게 이용하는 도서관 생활 플랫폼을 만들어, 독서 문화를 활성화하고 시민의 삶의 질을 향상시킨다.
