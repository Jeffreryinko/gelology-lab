"""
Generate LNG-0013 ~ LNG-0024 in corpus/languages/ to expand the language archive
from 12 to 24 world, classical, and sign languages.
"""
from pathlib import Path

LANG_DIR = Path(__file__).resolve().parent.parent / "corpus" / "languages"

NEW_LANGS = [
    {
        "id": "LNG-0013",
        "title": "포르투갈어 (Portuguese / Brazilian)",
        "country": "브라질 · 포르투갈 · 앙골라 등",
        "lang": "포르투갈어",
        "dialect": "브라질 포르투갈어 vs 유럽 포르투갈어",
        "region": "남미 · 서유럽",
        "culture": "CUL-0003",
        "group": "루소폰 화자 집단",
        "grammar": "SVO + 로망스어 굴절 + 축소사/증대사(-inho, -ão)",
        "vocab": "브라질의 '조에이라(Zoeira, 끝없는 장난·밈 문화)'와 리스본의 냉소적 아이러니 대비",
        "mech": "어미 축소사(-inho)를 붙여 심각한 사안을 귀엽게 격하하거나, 브라질-포르투갈 어휘 오해(false friends) 활용",
        "example": "브라질 밈 화법의 자기비하 + 리우·상파울루 구어 축약",
        "loss": "축소사(-inho)가 담는 정서적 친밀감/비꼼이 영어 직역 시 소멸",
    },
    {
        "id": "LNG-0014",
        "title": "이탈리아어 (Italian)",
        "country": "이탈리아 · 스위스(티치노)",
        "lang": "이탈리아어",
        "dialect": "표준 이탈리아어 vs 나폴리·로마·베네치아 방언",
        "region": "남유럽",
        "culture": "CUL-0002",
        "group": "이탈리아어 화자 집단",
        "grammar": "SVO + 로망스어 굴절 + 풍부한 비언어 손짓(L2) 결합",
        "vocab": "코메디아 델라르테(Commedia dell'arte) 즉흥 연희 전통과 지역 방언 풍자",
        "mech": "발화 내용(L5)과 과장된 손짓·표정(L2)의 동시 결합, 북부-남부 방언 스테레오타입 비틀기",
        "example": "나폴리/로마 방언 억양 전환을 이용한 즉흥 풍자",
        "loss": "텍스트로만 번역 시 이탈리아어 화자의 손짓(L2)과 억양 리듬(L1)이 완전히 탈락",
    },
    {
        "id": "LNG-0015",
        "title": "튀르키예어 (Turkish)",
        "country": "튀르키예 · 키프로스",
        "lang": "튀르키예어",
        "dialect": "이스탄불 표준어 및 아나톨리아 방언",
        "region": "서아시아 · 동남유럽",
        "culture": "CUL-0005",
        "group": "튀르크계",
        "grammar": "SOV + 교착어(모음조화) + 증거성 시제(-miş)",
        "vocab": "나스레딘 호자(Nasreddin Hodja) 우화 전통 및 증거성 어미(-miş '남에게 들은 바에 따르면') 기반 회피 유머",
        "mech": "직접 목격(-di) 대신 전문/추정 어미(-miş)를 써서 책임지지 않고 권력을 비꼬는 문법 장치",
        "example": "나스레딘 호자의 '가마솥이 새끼를 낳았다/죽었다' 역설 우화",
        "loss": "증거성 어미(-miş)의 미묘한 거리두기 뉘앙스가 한국어/영어 직역 시 평서문으로 뭉개짐",
    },
    {
        "id": "LNG-0016",
        "title": "페르시아어 (Persian / Farsi)",
        "country": "이란 · 아프가니스탄 · 타지키스탄",
        "lang": "페르시아어",
        "dialect": "테헤란 구어 vs 고전 문어",
        "region": "서아시아 · 중앙아시아",
        "culture": "CUL-0005",
        "group": "이란계",
        "grammar": "SOV + 인도유럽어족 + 타아로프(Ta'arof) 의례적 겸양 체계",
        "vocab": "타아로프(극단적 예의·사양 의례)의 과장과 반전, 고전 시가 풍자(오베이드 자카니)",
        "mech": "겉으로는 극존칭과 겸양을 쏟아붓지만 실제로는 상대를 찌르는 고도의 반어적 예의(Polite Sarcasm)",
        "example": "상점 주인과 손님이 서로 돈을 안 받겠다고/더 내겠다고 실랑이하는 타아로프 역전",
        "loss": "타아로프 문화 규범을 모르면 겉말을 문자 그대로 해석해 유머 지점을 놓침",
    },
    {
        "id": "LNG-0017",
        "title": "폴란드어 (Polish)",
        "country": "폴란드",
        "lang": "폴란드어",
        "dialect": "표준 폴란드어",
        "region": "동유럽 · 중부유럽",
        "culture": "CUL-0004",
        "group": "서슬라브계",
        "grammar": "SVO(유연 어순) + 7격 굴절어 + 복잡한 자음군",
        "vocab": "역사적 억압 속에서 발달한 냉소적 블랙 유머와 풍자 카바레(Kabaret) 전통",
        "mech": "동유럽식 건조한 체념과 관료주의 부조리 폭로, 복잡한 자음군 동음이의",
        "example": "체제 모순을 일상 대화로 치환하는 폴란드 카바레 스켓치",
        "loss": "역사·정치 맥락 없이는 단순 비관주의로 오독될 위험",
    },
    {
        "id": "LNG-0018",
        "title": "네덜란드어 (Dutch)",
        "country": "네덜란드 · 벨기에(플랑드르)",
        "lang": "네덜란드어",
        "dialect": "표준 네덜란드어 · 플랑드르어",
        "region": "서유럽",
        "culture": "CUL-0002",
        "group": "게르만계",
        "grammar": "V2 / 종속절 SOV + 게르만어군",
        "vocab": "드로허 휘모르(Droge humor, 극도로 건조한 데드팬)와 직설적 자기비하",
        "mech": "감정 기복 없는 직설 화법으로 금기나 민망한 현실을 툭 던져 상대의 당혹감을 유발",
        "example": "완곡어법 없이 직진하는 네덜란드식 데드팬 응수",
        "loss": "문화적 직설성 맥락이 없으면 무례함(악성 위반)으로 오해받기 쉬움",
    },
    {
        "id": "LNG-0019",
        "title": "스웨덴어 (Swedish)",
        "country": "스웨덴 · 핀란드(일부)",
        "lang": "스웨덴어",
        "dialect": "표준 스웨덴어",
        "region": "북유럽",
        "culture": "CUL-0002",
        "group": "북게르만계",
        "grammar": "V2 + 2성조(피치 악센트) 체계",
        "vocab": "얀테의 법칙(Janteloven, 튀지 말라는 암묵 규범)을 역이용한 어색함·건조한 자기비하",
        "mech": "단어 뜻은 같지만 피치 악센트(Accent 1 vs 2) 차이로 갈리는 동음이의 말장난(Ordlek)",
        "example": "고텐부르크식 말장난(Göteborgshumor)과 북유럽 건조 코미디",
        "loss": "피치 악센트 구분이 없는 언어에서는 동음이의 말장난이 소실됨",
    },
    {
        "id": "LNG-0020",
        "title": "베트남어 (Vietnamese)",
        "country": "베트남",
        "lang": "베트남어",
        "dialect": "하노이(북부) · 호치민(남부)",
        "region": "동남아시아",
        "culture": "CUL-0001",
        "group": "베트계",
        "grammar": "SVO + 고립어 + 6성조 언어 + 친족어 기반 인칭대명사",
        "vocab": "6개 성조를 비트는 성조 말장난(Nói lái, 음절·성조 뒤바꾸기)과 인칭 호칭 역전",
        "mech": "두 단어의 초성·모음·성조를 서로 맞바꾸어(Nói lái) 전혀 다른 뜻이나 풍자적 욕설을 숨기는 고난도 언어유희",
        "example": "베트남 민속 구술 전통의 Nói lái 음운 치환 유머",
        "loss": "6성조와 음절 구조가 다른 외부 언어로는 직역 불가능(100% 구조 재창작 필요)",
    },
    {
        "id": "LNG-0021",
        "title": "태국어 (Thai)",
        "country": "태국",
        "lang": "태국어",
        "dialect": "중부 표준 태국어 · 이산어 등",
        "region": "동남아시아",
        "culture": "CUL-0001",
        "group": "타이계",
        "grammar": "SVO + 고립어 + 5성조 + 엄격한 어역(왕실어/일상어) 분리",
        "vocab": "카무안(Kham Phuan, 음절 끝과 성조를 뒤집는 말장난)과 '사바이(유쾌함)' 정서",
        "mech": "5성조 음절 치환(Kham Phuan)과 극존칭 어역에서 속어로 급락하는 레지스터 낙차",
        "example": "태국 토크·예능의 Kham Phuan 음절 반전 개그",
        "loss": "5성조 및 음절 뒤집기 규칙이 영어·한국어에서 완전히 증발",
    },
    {
        "id": "LNG-0022",
        "title": "인도네시아어 · 말레이어 (Indonesian / Malay)",
        "country": "인도네시아 · 말레이시아 · 브루나이",
        "lang": "인도네시아어/말레이어",
        "dialect": "자카르타 구어(Bahasa Gaul) vs 표준어",
        "region": "동남아시아",
        "culture": "CUL-0006",
        "group": "오스트로네시아계",
        "grammar": "SVO + 교착어적 접사 + 중첩어(복수/강조)",
        "vocab": "펠레세탄(Pelesetan, 발음을 슬쩍 비틀어 딴소리로 바꾸기)과 판툰(Pantun, 4행시 반전)",
        "mech": "앞 2행에 자연 풍경 이미지를 깔고 뒤 2행에서 전혀 다른 유머/풍자로 꺾는 판툰(Pantun) 구조",
        "example": "유명 브랜드명·공식 구호를 한 글자 비틀어 풍자하는 Pelesetan",
        "loss": "자카르타 구어 슬랭과 판툰 압운이 직역 시 평범한 문장으로 소실",
    },
    {
        "id": "LNG-0023",
        "title": "스와힐리어 (Swahili)",
        "country": "탄자니아 · 케냐 · 우간다 등 동아프리카",
        "lang": "스와힐리어",
        "dialect": "표준 스와힐리어(Kiunguja) · 솅(Sheng, 나이로비 슬랭)",
        "region": "동아프리카",
        "culture": "CUL-0006",
        "group": "반투계",
        "grammar": "SVO + 교착어(18개 명사 부류 Noun Class 일치)",
        "vocab": "전통 속담(Methali) 패러디와 나이로비 청년 슬랭 솅(Sheng) 코드 스위칭",
        "mech": "엄숙한 전통 속담의 후반부를 현대 도시 현실로 뒤집거나, 명사 부류 접두사를 고의로 어긋나게 써서 희화화",
        "example": "케냐·탄자니아 스탠드업의 스와힐리어-영어-솅 3중 코드 스위칭",
        "loss": "명사 부류 접두사 변형과 솅 슬랭의 사회적 맥락이 직역 시 전달되지 않음",
    },
    {
        "id": "LNG-0024",
        "title": "수어 체계 (Sign Languages: KSL · ASL)",
        "country": "글로벌 농인 공동체 (한국수어 KSL · 미국수어 ASL 등)",
        "lang": "시각-공간 수어",
        "dialect": "KSL, ASL, BSL 등 각국 독립 수어",
        "region": "글로벌",
        "culture": "CUL-0006",
        "group": "농인(Deaf) 공동체",
        "grammar": "3차원 공간 문법 + 동시적(Simultaneous) 표현 + 비수지 표지(NMM)",
        "vocab": "도상성(Iconicity) 과장, 공간 배치 전환, 수형(Handshape) 말장난(`CLM-0011`)",
        "mech": "음성 언어의 선형(1차원 시간) 한계를 넘어, 두 손과 얼굴 표정(눈썹·입모양)으로 두 가지 장면을 동시에 겹쳐 연출",
        "example": "동일한 수형(Handshape)을 유지한 채 사물에서 인물로 순식간에 변신하는 시각적 각본 전환",
        "loss": "문자(텍스트)로 옮기는 순간 3차원 공간과 비수지 표지(NMM)가 100% 손실됨(`TRN-0006`)",
    },
]

for l in NEW_LANGS:
    md = f"""---
id: "{l['id']}"
entity_type: "language"
title: "{l['title']}"
country: "{l['country']}"
language: "{l['lang']}"
dialect: "{l['dialect']}"
region: "{l['region']}"
culture: "{l['culture']}"
status: "verified"
fields: ["G16", "G17", "G18", "G31"]
links:
  - target_id: "{l['culture']}"
    relation_type: "belongs_to"
created_at: "2026-12-09"
updated_at: "2026-12-09"
---

# {l['id']}. {l['title']}

## 19요소 비교언어 분리 명세

1. **언어 ID:** `{l['id']}`
2. **국가(정치 단위):** {l['country']}
3. **언어:** {l['lang']}
4. **방언:** {l['dialect']}
5. **지리적 지역:** {l['region']}
6. **문화권:** `{l['culture']}`
7. **민족/화자 집단:** {l['group']}
8. **역사 시기:** 현대 (구술·매체 전승 포함)
9. **문법·어순·형태론:** {l['grammar']}
10. **고유 유머·웃음 어휘 특징:** {l['vocab']}
11. **핵심 언어 유머 기제:** {l['mech']}
12. **의성어·의태어/음운 특성:** {l['grammar']} 기반 음운·억양 변주
13. **존칭·어역(Register) 활용:** {l['vocab']}
14. **원문 대표 표현:** {l['example']}
15. **발음(음운) 특징:** 해당 언어 음운·성조·공간 모달리티 의존
16. **직역 시 의미:** 문맥·음운·어역 분리로 인한 축어적 평준화 경향
17. **의역/치환 필요성:** `{l['culture']}` 맥락 재창작 필요
18. **역사·문화 배경:** 당대 구술·연행·매체 전통과 결합
19. **번역 시 유머 손실 요소 (`[F/I]`):** {l['loss']}
"""
    (LANG_DIR / f"{l['id']}.md").write_text(md, encoding="utf-8")

print(f"Generated {len(NEW_LANGS)} new language cards (LNG-0013 ~ LNG-0024).")
