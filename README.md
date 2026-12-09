# GELOLOGY_LAB V2.0

**독립 학술 연구소 — 인류와 생명체의 웃음·유머·유희 학문 규명 및 단방향 SSOT 연구 플랫폼**

## 1. 프로젝트 본질 및 핵심 원칙
- `GELOLOGY_LAB`은 화려한 웹 UI 제작이 아니라, 인류와 생명체의 웃음·유머·유희를 학문적으로 규명하고 연구소장 본인이 최고 수준의 연구자로 성장하도록 엄밀한 데이터와 검증 체계를 구축하는 독립 학술 연구 아키텍처다.
- **단방향 SSOT (Single Source of Truth):** 사람이 직접 읽고 편집하는 YAML Frontmatter 기반 Markdown(`.md`) 파일만이 유일한 원본이다. SQLite(`db/gelology.db`)는 `scripts/sync_db.py`를 통해 매번 깨끗하게 단방향 재빌드되는 인덱스다.
- **절대 운영 규칙:** 모든 작업은 [RESEARCH_CONSTITUTION.md](RESEARCH_CONSTITUTION.md)의 15대 절대 운영 규칙을 따른다.

## 2. 디렉토리 구조
```text
GELOLOGY_LAB/
├── raw/                    # 수집 원본 (가공 분석본과 물리적 분리)
├── corpus/                 # 유일한 원본(SSOT) YAML+Markdown 코퍼스
│   ├── fields/             # G01 ~ G36 분과 문서 (25개 필수 슬롯)
│   ├── questions/          # RQ-XXXX 연구 질문
│   ├── concepts/           # CON-XXXX 근본 개념 (16항목)
│   ├── papers/             # SRC-XXXX 문헌/학술서 (25항목 + 9축 증거 평가)
│   ├── claims/             # CLM-XXXX 학술 주장 & EVD-XXXX 증거 평가
│   ├── counterexamples/    # CEX-XXXX 반례/실패 사례
│   ├── patterns/           # PAT-XXXX 7직교 층위 유머 패턴 (20항목)
│   ├── animals/            # SPC-XXXX 동물종 & ANI-XXXX 동물 행동 사례 (19항목)
│   ├── history/            # HIS-XXXX 역사 사료 (14항목)
│   ├── languages/          # LNG-XXXX 언어/방언 & CUL-XXXX 문화권 (19요소)
│   ├── translations/       # TRN-XXXX 5단계 번역 실험
│   ├── figures/            # FIG-XXXX 인물
│   ├── cases/              # CAS-XXXX 작품/해부 사례 (13항목 + 7직교 층위)
│   ├── hypotheses/         # HY-XXXX 가설 (18항목 + 반증 조건)
│   └── experiments/        # EXP-XXXX 실험 설계
├── daily_packets/          # EDU-DAYXX 일일 120분 학습 패킷
├── books_10vol/            # 장기 저술/단행본 아카이브
├── db/                     # gelology.db (단방향 SQLite 인덱스)
└── scripts/                # sync_db.py 등 검증·인덱싱 스크립트
```

## 3. 빠른 시작 (SSOT 동기화 · 릴리스 감사 · 로컬 웹 대시보드)
```bash
# 1. Markdown SSOT -> SQLite 단방향 재빌드 및 무결성 검사
python3 scripts/sync_db.py --strict

# 2. V1.0 Full Release 정량·정성 게이트 감사
python3 scripts/audit_release.py

# 3. 로컬 웹 대시보드 실행 (PHASE J)
python3 dashboard/server.py --port 8765
# 브라우저에서 http://127.0.0.1:8765 접속
```
- `corpus/` 하위 모든 Markdown 파일의 YAML Frontmatter를 파싱하여 `db/gelology.db`를 재빌드하고 참조 무결성(orphan link, ID 중복, 7직교 층위 규격 등)을 검증한다.
