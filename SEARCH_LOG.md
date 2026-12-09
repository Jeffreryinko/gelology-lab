# SEARCH_LOG.md — 학술 검색 로그 및 중복·쿼터 방어 기록

## 기록 규칙
- 검색 실행 전 본 파일을 확인하여 동일 쿼리 중복 실행을 방지한다.
- 매 검색 후 아래 11개 필드를 빠짐없이 기록한다:
  `[검색 일시 | DB | 언어 | 검색어 | 목적 | 결과 수 | 선정 자료 | 제외 자료 및 이유 | 전문 확인 여부 | 접근 불가 자료 | 후속 검색 계획]`

---

## 검색 기록

### [2026-12-09] PHASE A API 연결성 사전 점검 (실제 연구 쿼리 아님)
- **검색 일시:** 2026-12-09T08:31 PST
- **DB:** OpenAlex, Crossref, PubMed E-utilities
- **언어:** English (`laughter` 연결 테스트)
- **검색어:** `per-page=1` / `rows=1` / `term=laughter&retmax=1`
- **목적:** PHASE A 네트워크 및 학술 API 접근 가능 여부 실측 검증
- **결과 수:** OpenAlex HTTP 200, Crossref status ok (189,670,774 works), PubMed esearch count=3,146
- **선정 자료:** 없음 (연결성 테스트 전용)
- **제외 자료 및 이유:** 연결성 테스트 전용
- **전문 확인 여부:** 해당 없음
- **접근 불가 자료:** 없음
- **후속 검색 계획:** PHASE E (`DAY 01~02`, `G36`/`G01`) 착수 시 다국어 학술 용어 쿼리 설계 후 실행

### [2026-12-09] PHASE E — PubMed & PMC 원문 검색 (G36 방법론·메타분석, G01/G04/G05 원론·진화)
- **검색 일시:** 2026-12-09T08:37 PST
- **DB:** PubMed E-utilities (`esearch`, `esummary`, `efetch`) + PMC (`efetch` full-text XML)
- **언어:** English (`Humor Styles Questionnaire meta-analysis`, `laughter Facial Action Coding System`, `benign violation humor`, `laughter evolution social bonding Dunbar`, `Panksepp tickling ultrasonic vocalization rat`)
- **목적:** `G36`(연구방법론·메타검증) 및 `G01`(웃음 정의학) 국제 학계 벤치마킹을 위한 실증·메타분석·리뷰 문헌 확보
- **결과 수:** 각각 2건 / 8건 / 17건 / 2건 / 10건
- **선정 자료:**
  - `PMC9489299` (Dunbar, 2022, Phil. Trans. R. Soc. B) — `full_text_verified` (`raw/pmc_fulltext/PMC9489299.xml`)
  - `PMC6593112` (Kant & Norman, 2019, Frontiers in Psychology) — `full_text_verified` (`raw/pmc_fulltext/PMC6593112.xml`)
  - `PMC11155347` (Hye-Knudsen et al., 2024, Evolutionary Psychology) — `full_text_verified` (`raw/pmc_fulltext/PMC11155347.xml`)
  - `PMID:29431190` (Schneider, Voracek & Tran, 2018, Scand. J. Psychol.) — `abstract_only` (`raw/pubmed_abstracts/g01_g36_abstracts.xml`)
  - `PMID:33342368` (Warren, Barsky & McGraw, 2021, Pers. Soc. Psychol. Rev.) — `abstract_only` (`raw/pubmed_abstracts/g01_g36_abstracts.xml`)
- **제외 자료 및 이유:** `PMID:41343369`(알코올 동기) 등 웃음·유머 핵심 정의/방법론과 직접 관련성이 낮은 임상 세부 논문 제외
- **전문 확인 여부:** PMC OA 3편 전문 XML 확보(`full_text_verified`), PubMed 2편 초록만 확보(`abstract_only`)
- **접근 불가 자료:** `10.1111/sjop.12432`, `10.1177/1088868320961909` (유료/구독 장벽으로 전문 미확보 → `abstract_only`로 엄격 표기)
- **후속 검색 계획:** `G01` 20대 근본 개념 정의를 위해 다국어(한국어·독일어·프랑스어·중국어·일본어·고전어) 어원·사전학 용어 검증 및 OpenAlex(rate-limit 준수) 추가 조회

### [2026-12-09] Session 02 — `fetch_literature.py` 기반 국제 학계(ISHS/HUMOR/GTVH/신경과학) 검색
- **검색 일시:** 2026-12-09T08:42 PST
- **DB:** Crossref (`sort=score`), PubMed E-utilities + PMC (`PMC6022808`)
- **언어:** English (`General Theory of Verbal Humor Attardo Raskin`, `neural correlates humor laughter fMRI`, `International Society for Humor Studies`)
- **목적:** `G36` 국제 유머 학계(ISHS, *HUMOR*, GTVH, 신경과학 이중 경로) 핵심 기준 문헌 확보 및 `raw/api_cache/` 원본 캐싱
- **결과 수:** Crossref 각 3건 상위 매칭, PubMed 3건
- **선정 자료:**
  - `PMC6022808` (Lavan et al., 2017, *Neuropsychologia*, DOI: `10.1016/j.neuropsychologia.2016.12.012`) — `full_text_verified` (`raw/pmc_fulltext/PMC6022808.xml`)
  - Attardo (2020, Oxford Univ. Press, DOI: `10.1093/oso/9780198791270.003.0007`) — `abstract_only` (`raw/api_cache/20261209_164232_crossref_general_theory_of_verbal_humor_attardo_r.json`)
  - Ruch, Attardo & Raskin (1993, *HUMOR*, DOI: `10.1515/humr.1993.6.2.123`) — `metadata_only`
- **제외 자료 및 이유:** 초기 `sort=is-referenced-by-count` 옵션 시 범용 방법론 논문(Ajzen 1991 등)이 상위에 노출되어 `sort=score`로 수정 후 재검색하여 제외함
- **전문 확인 여부:** `PMC6022808` 전문 XML 확인(`full_text_verified`), Attardo(2020) 초록 확인(`abstract_only`), Ruch et al.(1993) 서지 확인(`metadata_only`)
- **접근 불가 자료:** De Gruyter(*HUMOR*) 및 Oxford Scholarship Online 유료 장벽 문헌
- **후속 검색 계획:** `CON-0001~0004` 및 `RQ-0001~0004` 심층 분석과 `G01`/`G36` 비교 검증에 반영

### [2026-12-09] Session 03 — 원전 분리 감사(`SRC-0001`, `SRC-0008`) 및 Batch A/C 개념 문헌 검색
- **검색 일시:** 2026-12-09T08:57 PST
- **DB:** OpenAlex (`--doi 10.1515/humr.1993.6.2.123`), PubMed + PMC (`PMC3267132`, `PMC4144798`, `26131571`, `27368630`, `9866185`), Crossref (`van Hooff & Preuschoft 2003`, `Granitsas 2020`)
- **언어:** English
- **목적:** `SRC-0008` 초록 복원, `SRC-0001` 재인용 1차 원전 분리(`SRC-0009~0010`), `CON-0006~0020` 실증 근거 확보
- **결과 수:** OpenAlex DOI 1건(초록 복원 성공), PMC OA 2건, PubMed 초록 3건, Crossref 4건
- **선정 자료:**
  - `SRC-0008` (Ruch et al., 1993, `10.1515/humr.1993.6.2.123`) — OpenAlex `abstract_inverted_index` 복원으로 `abstract_only` 승격
  - `SRC-0009` (`PMC3267132`, Dunbar et al., 2012, *Proc. R. Soc. B*) — `full_text_verified`
  - `SRC-0010` (`PMID:26131571`, Provine, 2016, *J. Comp. Neurol.*) — `abstract_only`
  - `SRC-0011` (`PMC4144798`, Kraus, ..., Keltner, 2014, *PLoS ONE*) — `full_text_verified`
  - `SRC-0012` (Granitsas, 2020, *HUMOR*, `10.1515/humor-2019-0015`) — `abstract_only`
  - `SRC-0013` (Van Hooff & Preuschoft, 2003, `10.4159/harvard.9780674419131.c20`) — `metadata_only`
- **전문 확인 여부:** `PMC3267132`, `PMC4144798` 전문 XML 확인; `SRC-0008`, `SRC-0010`, `SRC-0012` 초록 확인; `SRC-0013` 서지 확인
- **접근 불가 자료:** Harvard Univ. Press 단행본 장(`SRC-0013`) 및 De Gruyter(`SRC-0012`) 전문
- **후속 검색 계획:** `CON-0006~0020` 3개 배치 구축 및 `CLM-0001~0003` / `EVD-0001~0003` 연동



