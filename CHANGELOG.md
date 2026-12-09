# CHANGELOG.md — 시스템·분과·이론 변경 이력

## [1.0.0-release] — 2026-12-09 (V1.0 Full Foundation Release)
- **Released:** WAVE 0 ~ WAVE 8 전수 완주 (`audit_release.py` 전 게이트 통과, `Integrity issues: 0`).
- **Added:** `G01~G36` 전 분과 `active` 승격, `SRC-0014~0038`, `SPC-0001~0010`, `ANI-0001~0010`, `LNG-0001~0012`, `CUL-0001~0006`, `TRN-0001~0006`, `HIS-0001~0012`, `FIG-0001~0015`, `CAS-0001~0020`, `PAT-0002~0020`, `CEX-0004~0015`, `CLM-0004~0015`, `EVD-0004~0015`, `HY-0003~0012`, `EXP-0001~0006`, `DAY_03~30_STUDY_INPUT.md`, `books_10vol/VOL_01~10.md`, `dashboard/server.py`, `scripts/audit_release.py`.

## [2.0.2] — 2026-12-09 (Session 03 / Day 02)
- **Fixed/Audited:** `DEC-0002`로 `G05(SPC-0001)` Day 05 이관; `fetch_literature.py` OpenAlex 초록 복원 및 `--doi` 조회 추가; `SRC-0008` `abstract_only` 승격; `SRC-0001` 1차/재인용 분리(`SRC-0009~0010`).
- **Added:** `SRC-0009~0013`, `CON-0006~0020`(20대 근본 개념 완결), `CLM-0001~0003`, `EVD-0001~0003`, `CEX-0002~0003`, `DAY_02_STUDY_INPUT.md`.
- **Changed:** `G01.md`, `G17.md` 25슬롯 실증 갱신.

## [2.0.1] — 2026-12-09 (Session 02)
- **Added:** `corpus/evidence/`, `corpus/animal_cases/`, `corpus/cultures/` 폴더 추가 및 `scripts/sync_db.py` 21개 엔티티 접두어 검증(`ENTITY_PREFIX_MAP`) 추가.
- **Added:** `scripts/fetch_literature.py` (OpenAlex/Crossref/PubMed 원본 JSON `raw/api_cache/` 캐싱 수집기).
- **Added:** `SRC-0001~0008` 문헌 카드, `CON-0001~0005` 개념 카드, `RQ-0001~0004` 4대 경계 질문 카드, `CEX-0001`, `PAT-0001`, `HY-0001~0002`, `DAY_01_STUDY_INPUT.md`.
- **Changed:** `RESEARCH_FIELDS.md`에 국제 유머 학계(ISHS/*HUMOR*/GTVH) 대 `G01~G36` 비교 검증 섹션 추가.

## [2.0.0-init] — 2026-12-09
- **Added:** `GELOLOGY_LAB V2.0` 독립 디렉토리 및 하위 코퍼스/원본/DB/스크립트 구조 생성 (`PHASE B`).
- **Added:** 15대 절대 운영 규칙(`RESEARCH_CONSTITUTION.md`) 및 15개 핵심 제어 문서 구축 (`PHASE C`).
- **Added:** 7대 계열(`DIV-I`~`DIV-VII`) · 36개 분과(`G01~G36`) 25개 필수 슬롯 템플릿 생성 (`PHASE C`).
- **Added:** Markdown → SQLite 단방향 SSOT 동기화 및 무결성 검증 엔진 `scripts/sync_db.py` 구축 (`PHASE D`).
