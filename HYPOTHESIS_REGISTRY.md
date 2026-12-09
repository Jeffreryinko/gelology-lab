# HYPOTHESIS_REGISTRY.md — 가설 등록부 및 11단계 검증 상태 추적

## 1. 가설 카드 필수 18항목 (`corpus/hypotheses/HY-XXXX.md`)
1. `HY-번호` | 2. 가설 내용 | 3. 최초 제안 일시 | 4. 제안자 | 5. 제안 이유 | 6. 관련 선행연구 | 7. 독창성 검토 | 8. 예상 결과 | 9. **반증 조건(틀렸음을 보일 조건)** | 10. 독립변수 | 11. 종속변수 | 12. 통제변수 | 13. 측정 방법 | 14. 실험 설계 | 15. 반대 이론 | 16. 현재 증거 | 17. 반례 | 18. 검증 상태(11단계) 및 수정 이력.

## 2. 검증 상태 11단계 분류
1. `01_idea` (아이디어)
2. `02_literature_review` (선행연구 검토 중)
3. `03_operationalized` (조작적 정의·반증 조건 수립)
4. `04_design_ready` (실험/사료 검증 설계 완료)
5. `05_data_collecting` (데이터/사료 수집 중)
6. `06_testing` (검증 수행 중)
7. `07_preliminary_support` (예비 지지 증거 확보)
8. `08_contested` (반례와 경합 중)
9. `09_replicated` (독립 재현 확인)
10. `10_falsified` (반증·기각됨 — 이력 보존)
11. `11_revised_archived` (수정 가설로 계승 후 아카이브)

## 3. 등록된 가설 목록
| ID | 가설 요약 | 주 분과 | 검증 상태 | 반증 조건 요약 | 파일 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `HY-0001` | 뒤셴 웃음 비율이 높은 집단일수록 비뒤셴 웃음 집단보다 통증 역치 상승 및 친밀감 증가 폭이 큼 | `G02` / `G36` | `03_operationalized` | 호흡량 통제 RCT에서 통증 역치 차이 무의미($d<0.15$) 또는 날트렉손 차단 실패 | [HY-0001.md](corpus/hypotheses/HY-0001.md) |
| `HY-0002` | 고권력거리 문화권에서 상급자→하급자 농담 시 표면적 비뒤셴 웃음과 내면적 악성 판정의 괴리가 극대화됨 | `G11` / `G33` | `02_literature_review` | 대등 권력 조건 대비 괴리 무차이 또는 문화권 상호작용 영(null) | [HY-0002.md](corpus/hypotheses/HY-0002.md) |
| `HY-0003` | 반복 시청 유머에서 놀람 소멸 후 타이밍 기대 일치 및 사회적 촉진 우위 가설 | `G08` / `G07` | `03_operationalized` | 단독/집단 차이 없음 또는 타이밍 변조 무영향 | [HY-0003.md](corpus/hypotheses/HY-0003.md) |
| `HY-0004` | 고차 ToM 유머와 단순 각본 유머의 작업기억 부하 분기 가설 | `G09` / `G08` | `02_literature_review` | n-back 부하 조건 간 상호작용 효과 없음 | [HY-0004.md](corpus/hypotheses/HY-0004.md) |
| `HY-0005` | 동아시아 겸손 규범에 의한 HSQ 자기패배적 유머-정신건강 부적 상관 약화 가설 | `G10` / `G36` | `02_literature_review` | 동기 공변량 통제 후 문화 조절효과 없음 | [HY-0005.md](corpus/hypotheses/HY-0005.md) |
| `HY-0006` | 음운 의존 유머의 4단계 구조 재창작 번역 재미 보존 우위 가설 | `G16` / `G17` | `02_literature_review` | 4단계와 2단계 간 재미 점수 차이 없음 | [HY-0006.md](corpus/hypotheses/HY-0006.md) |
| `HY-0007` | 펀치라인 직전 400ms 정지(Pause)의 예측 오류 및 웃음 지연 단축 가설 | `G24` / `G23` | `02_literature_review` | 0ms/400ms/1500ms 간 역U자 곡선 부재 | [HY-0007.md](corpus/hypotheses/HY-0007.md) |
| `HY-0008` | LLM의 양층언어·방언 유머 이해도 격차 가설 | `G25` / `G16` | `02_literature_review` | 다국어 방언 유머 정확도가 영어와 동등($\Delta<5\%$) | [HY-0008.md](corpus/hypotheses/HY-0008.md) |
| `HY-0009` | 유인원 4종 장난 시 상대 주시(Audience Checking) 동반율 우위 가설 | `G05` / `G04` | `02_literature_review` | 일반 접촉과 주시 비율 차이 없음 | [HY-0009.md](corpus/hypotheses/HY-0009.md) |
| `HY-0010` | 디지털 밈 과잉 노출에 따른 BVT 위반 강도 감쇠 곡선 가설 | `G32` / `G08` | `02_literature_review` | 10회 이상 노출 시에도 위반/재미 감쇠 없음 | [HY-0010.md](corpus/hypotheses/HY-0010.md) |
| `HY-0011` | 리더 자기비하 유머의 심리적 안전감·협상 합의율 정적 효과 가설 | `G28` / `G34` | `02_literature_review` | 유머 유형 간 합의율 차이 없음 | [HY-0011.md](corpus/hypotheses/HY-0011.md) |
| `HY-0012` | `[TE]` 무음 집단지성 에이전트의 안전 정보 엔트로피 유희 상태 전이 가설 | `G30` / `G22` | `02_literature_review` | 안전 탐색 보상 항 유무 간 궤적 분기 없음 | [HY-0012.md](corpus/hypotheses/HY-0012.md) |
