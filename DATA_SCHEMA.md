# DATA_SCHEMA.md — 단방향 SSOT 데이터베이스 규격

## 1. 원본 단일화 원칙 (Single Source of Truth)
- 사람이 직접 읽고 편집하는 YAML Frontmatter 기반 Markdown(`.md`) 파일만이 유일한 원본(SSOT)이다.
- `db/gelology.db` (SQLite)는 `scripts/sync_db.py`가 `corpus/`, `daily_packets/` 등의 Markdown YAML 헤더를 파싱하여 매번 깨끗하게 단방향 재빌드(Rebuild)하는 파생 인덱스다.
- SQLite DB를 직접 수정하지 않는다. 모든 데이터 변경은 Markdown 파일에서 수행한 뒤 `sync_db.py`를 재실행한다.

## 2. 21개 핵심 관리 엔티티 및 ID 접두어 규격
| # | 엔티티명 | ID 규격 | entity_type | 저장 경로 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 분과 | `G01` ~ `G36` | `field` | `corpus/fields/GXX.md` |
| 2 | 연구질문 | `RQ-XXXX` | `question` | `corpus/questions/RQ-XXXX.md` |
| 3 | 근본개념 | `CON-XXXX` | `concept` | `corpus/concepts/CON-XXXX.md` |
| 4 | 문헌/학술서 | `SRC-XXXX` | `paper` | `corpus/papers/SRC-XXXX.md` |
| 5 | 역사사료 | `HIS-XXXX` | `history` | `corpus/history/HIS-XXXX.md` |
| 6 | 학술주장 | `CLM-XXXX` | `claim` | `corpus/claims/CLM-XXXX.md` |
| 7 | 증거평가 | `EVD-XXXX` | `evidence` | `corpus/evidence/EVD-XXXX.md` |
| 8 | 반례/실패사례 | `CEX-XXXX` | `counterexample` | `corpus/counterexamples/CEX-XXXX.md` |
| 9 | 7축유머패턴 | `PAT-XXXX` | `pattern` | `corpus/patterns/PAT-XXXX.md` |
| 10 | 동물종 | `SPC-XXXX` | `species` | `corpus/animals/SPC-XXXX.md` |
| 11 | 동물행동사례 | `ANI-XXXX` | `animal_behavior` | `corpus/animal_cases/ANI-XXXX.md` |
| 12 | 언어/방언 | `LNG-XXXX` | `language` | `corpus/languages/LNG-XXXX.md` |
| 13 | 문화권 | `CUL-XXXX` | `culture` | `corpus/cultures/CUL-XXXX.md` |
| 14 | 번역실험 | `TRN-XXXX` | `translation` | `corpus/translations/TRN-XXXX.md` |
| 15 | 인물 | `FIG-XXXX` | `figure` | `corpus/figures/FIG-XXXX.md` |
| 16 | 작품/해부사례 | `CAS-XXXX` | `case` | `corpus/cases/CAS-XXXX.md` |
| 17 | 가설 | `HY-XXXX` | `hypothesis` | `corpus/hypotheses/HY-XXXX.md` |
| 18 | 실험설계 | `EXP-XXXX` | `experiment` | `corpus/experiments/EXP-XXXX.md` |
| 19 | 아이디어원문 | `IDA-XXXX` | `idea` | `IDEA_INBOX.md` 또는 `corpus/` 연계 |
| 20 | 일일학습패킷 | `EDU-DAYXX` | `daily_packet` | `daily_packets/DAY_XX_STUDY_INPUT.md` |
| 21 | 학습숙련도기록 | `LRN-XXXX` | `learning_record` | `LEARNING_PROGRESS.md` |

## 3. 공통 YAML Frontmatter 규격
모든 코퍼스 `.md` 파일은 상단에 YAML Frontmatter(`---` ... `---`)를 포함한다:
```yaml
---
id: "CON-0001"
entity_type: "concept"
title: "웃음 (Laughter)"
status: "draft" # draft | in_review | verified | archived
fields: ["G01", "G02", "G03"]
links:
  - target_id: "SRC-0001"
    relation_type: "supported_by"
  - target_id: "G01"
    relation_type: "belongs_to_field"
tags: ["ontology", "physiology"]
created_at: "2026-12-09"
updated_at: "2026-12-09"
---
```
- **문헌 카드(`SRC-XXXX`) 필수 추가 필드:**
  `verification_scope: full_text_verified | partial_text | abstract_only | metadata_only` (누락 시 `sync_db.py`가 경고 또는 오류 보고)

## 4. 7직교 층위 강제 규칙 (`PAT-XXXX` 및 `CAS-XXXX`)
`PAT-XXXX` 및 `CAS-XXXX` 스키마에서는 장르·소재·인지기제·전달기술·사회기능·웃음반응을 단일 필드에 섞지 않고, 반드시 다음 **7개 독립 배열 필드**로 분리한다:
1. `L1_physio_acoustic`: 생리·음향 반응 (예: `["duchene_laughter", "voiced_vowel_burst"]`)
2. `L2_modality_channel`: 매체·감각 양식 (예: `["auditory_verbal", "facial_visual"]`)
3. `L3_cognitive_mechanism`: 인지 기제 (예: `["incongruity_resolution", "benign_violation"]`)
4. `L4_temporal_delivery`: 시간 구조·전달 기법 (예: `["setup_pause_punchline", "callback"]`)
5. `L5_linguistic_semiotic`: 언어·기호 기제 (예: `["lexical_ambiguity", "pragmatic_implicature"]`)
6. `L6_social_function`: 사회적 기능 (예: `["ingroup_bonding", "status_leveling"]`)
7. `L7_genre_register`: 장르·소재·어역 (예: `["standup_comedy", "ironic_register"]`)

## 5. SQLite 스키마 (`db/gelology.db`)
- `entities`: `id TEXT PRIMARY KEY`, `entity_type TEXT NOT NULL`, `title TEXT`, `status TEXT`, `verification_scope TEXT`, `file_path TEXT NOT NULL`, `metadata_json TEXT`, `updated_at TEXT`
- `entity_links`: `source_id TEXT NOT NULL`, `target_id TEXT NOT NULL`, `relation_type TEXT NOT NULL`, `PRIMARY KEY (source_id, target_id, relation_type)`
- `orthogonal_layers`: `entity_id TEXT NOT NULL`, `layer_key TEXT NOT NULL`, `layer_value TEXT NOT NULL`, `PRIMARY KEY (entity_id, layer_key, layer_value)`
- `fields`: `code TEXT PRIMARY KEY`, `name_ko TEXT NOT NULL`, `name_en TEXT`, `division TEXT NOT NULL`, `division_name TEXT`, `is_new_v2 INTEGER DEFAULT 0`, `file_path TEXT NOT NULL`
- `integrity_issues`: `id INTEGER PRIMARY KEY AUTOINCREMENT`, `severity TEXT`, `entity_id TEXT`, `file_path TEXT`, `message TEXT`
