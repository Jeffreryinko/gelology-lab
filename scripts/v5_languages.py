"""
GELOTOLOGY LAB V5.2 — 12-Language Humorous Capabilities & Structural Limitations
Grounded strictly in LNG-0001~0012, TRN-0001~0006, and SRC-0038.
Note: Capability ratings (상/중/하) reflect qualitative structural/typological affordances, not fabricated experimental scores.
"""

V5_LANGUAGE_PROFILES = [
    {
        "id": "LNG-0001",
        "name": "한국어 (Korean)",
        "family": "교착어 · SOV (서술어 후치)",
        "ratings": {"phonetic": "상", "register": "최상", "suspense": "최상", "polysemy": "중", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 경어법·어역(Register) 급락: '-하십니까'에서 반말·속어로 단 한 음절만 떨어져도 위계 전복과 친밀감의 낙차가 즉시 발생한다.",
            "2) 서술어 후치(SOV) 서스펜스: 문장 맨 끝 어미('~인 줄 알았지?', '~안 했다')가 나오기 전까지 긍정/부정과 진짜 의도를 끝까지 숨길 수 있다.",
            "3) 의성어·의태어(상징어) 고밀도: '꾸물꾸물', '헐레벌떡', '피식' 등 감각적 뉘앙스를 한 단어로 압축해 몸짓 없이도 장면을 시각화한다.",
            "4) 주격·목적격 생략: 주어를 비워 둔 채 대화하다가 뒤늦게 주어가 밝혀지는 오해 코미디에 유리하다."
        ],
        "limits": [
            "1) 직역 시 어역·어미 증발(TRN-0001, CEX-0009): 영어 등 고립어·굴절어로 옮기면 존댓말/반말 낙차와 종결어미('-거든요', '-잖아')의 능청이 100% 사라진다.",
            "2) 음운 중의성(아재개그) 고립성: 한국어 고유 발음과 한자어 동음이의에 기댄 말장난은 외부 언어에서 구조 유지 재창작(4단계) 없이는 복원 불가능하다.",
            "3) 맥락 의존성: 주어가 생략되는 특성상, 배경 지식이 없는 외국인이나 LLM에게는 화자가 누구를 겨냥하는지 불투명하다."
        ],
        "signature_bit": "봉산탈춤 말뚝이의 '양반 나오신다 → 개잘량 양 자에 개다리소반 반 자' 및 현대 예능의 존댓말-반말 교차 역공."
    },
    {
        "id": "LNG-0002",
        "name": "영어 (English)",
        "family": "분석어/고립어 성향 · SVO",
        "ratings": {"phonetic": "중", "register": "하", "suspense": "중", "polysemy": "최상", "compression": "상", "translatability": "중"},
        "strengths": [
            "1) 품사 전환(Zero-derivation)과 다의어(Polysemy): 명사를 그대로 동사로 쓰거나 한 단어가 전혀 다른 두 의미를 품어 스탠드업 원라이너(One-liner)에 최적화되어 있다.",
            "2) 문미 초점(End-focus) 배치: 핵심 펀치라인 단어를 문장 맨 끝 강세 자리에 꽂아 넣기 쉬워 리듬감이 빠르다(지미 카 등).",
            "3) 글로벌 대중문화 패권: 밈·스탠드업·시트콤 포맷이 세계 표준으로 유통되어 문화 치환 기준점으로 자주 쓰인다."
        ],
        "limits": [
            "1) 경어법 낙차 부재: 한국어·일본어·아랍어처럼 호칭과 문체만으로 상하 위계가 한순간에 무너지는 '어역 급락' 기제를 문법적으로 구현하기 어렵다.",
            "2) 서술어 조기 노출(SVO): 동사가 주어 바로 뒤에 나오므로, 독일어나 한국어처럼 문장 끝까지 '부정/반전'을 보류하는 구문적 서스펜스가 약하다.",
            "3) 의태어 빈약: 신체 움직임의 미세한 질감을 한 단어로 압축하는 능력이 한국어·일본어보다 떨어져 긴 동사+부사구 설명이 필요하다."
        ],
        "signature_bit": "스탠드업 원라이너('I used to play piano by ear, now I use my hands') — 다의어 'by ear'의 즉각적 각본 전환."
    },
    {
        "id": "LNG-0003",
        "name": "현대 표준 중국어 (Mandarin)",
        "family": "고립어 · SVO · 4성 성조 언어",
        "ratings": {"phonetic": "최상", "register": "중", "suspense": "중", "polysemy": "상", "compression": "최상", "translatability": "최하"},
        "strengths": [
            "1) 4성 성조 + 동음이의 해음경(谐音梗): 음절 수가 제한되어 동음이의어·유사음 조합이 방대하므로 말장난의 밀도가 세계 최고 수준이다.",
            "2) 헐후어(歇后语) 2단 비약: 앞부분에 수수께끼 상황을 던지고 뒷부분에 뜻밖의 속뜻을 연결하는 전통적 펀치라인 구조가 정착되어 있다.",
            "3) 상성(相声) 만담 전통: 두 화자(더우건·펑건)가 빠른 속도로 4성 리듬과 말꼬리 잡기를 주고받는 구술 기제가 발달했다."
        ],
        "limits": [
            "1) 비성조 언어 번역 시 전면 붕괴(TRN-0003): 한국어나 영어로 직역하면 성조와 한자 시각 중의성이 사라져 농담이 단순 비문으로 변한다.",
            "2) 방언 간 거대한 장벽: 보통화(표준어)와 광둥어·상하이어·쓰촨어 간 음운 체계가 달라 같은 중국어권 내에서도 지역 유머가 통하지 않는 경우가 많다."
        ],
        "signature_bit": "상성 만담의 동음성조 치환 및 현대 인터넷 밈의 숫자·성조 해음경."
    },
    {
        "id": "LNG-0004",
        "name": "일본어 (Japanese)",
        "family": "교착어 · SOV (서술어 후치)",
        "ratings": {"phonetic": "상", "register": "최상", "suspense": "최상", "polysemy": "상", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 어말 오치(落ち) 구조: 문장 끝 조동사·종조사(だ/ね/か)와 동사에 반전을 실어 마지막 0.5초에 문맥을 뒤집는 라쿠고·만자이 문법에 최적화되어 있다.",
            "2) 방언 코드 스위칭: 도쿄 표준어와 간사이벤(오사카 사투리)의 템포·억양 차이가 '보케(엉뚱함)'와 '츠코미(태클)' 역할 분담을 즉시 형성한다.",
            "3) 의성어·의태어(오노마토페)와 한자 훈독/음독 이중 읽기(다자레)."
        ],
        "limits": [
            "1) 츠코미 문화 의존성: 서구 스탠드업처럼 혼자 말하기보다 '엉뚱한 말 + 즉각 태클' 2인 구도에 익숙해, 번역 시 태클의 리듬과 공기가 빠지기 쉽다.",
            "2) 동음이의 다자레: 한자 훈독·음독 중첩에 기대어 외국인에게 직역으로 전달하기 극히 어렵다."
        ],
        "signature_bit": "가쓰라 시자쿠의 라쿠고(HIS-0008, CAS-0009) — 긴장과 완화 끝에 부채를 내리며 던지는 1음절 오치."
    },
    {
        "id": "LNG-0005",
        "name": "독일어 (German)",
        "family": "굴절어 · V2 / 종속절 동사 후치",
        "ratings": {"phonetic": "중", "register": "중", "suspense": "최상", "polysemy": "중", "compression": "상", "translatability": "중"},
        "strengths": [
            "1) 문장 틀(Satzklammer) 지연 서스펜스: 조동사만 앞에 두고 핵심 본동사나 분리가능 전철(예: 'ab-', 'auf-')을 문장 맨 끝에 두어, 끝 단어를 듣기 전까지 행위의 방향을 뒤집을 수 있다.",
            "2) 무한 복합명사(Komposita) 조립: 기존의 없는 황당한 합성 명사를 즉석에서 한 단어로 조립해 관료주의나 과잉 정밀함을 풍자한다."
        ],
        "limits": [
            "1) '독일어는 유머가 없다'는 문화적 고정관념(편견): 실제로는 정치 풍자 카바레(Kabarett)와 언어유희가 깊지만, 긴 문장 호흡 때문에 영어식 2초 원라이너보다 속도가 느리게 들릴 수 있다.",
            "2) 복합명사 번역 시 긴 풀어쓰기로 변해 압축 쾌감이 손실된다."
        ],
        "signature_bit": "문장 끝까지 기다려야 '찬성'인지 '거부'인지 밝혀지는 종속절 동사 후치 반전."
    },
    {
        "id": "LNG-0006",
        "name": "프랑스어 (French)",
        "family": "굴절어(로망스어군) · SVO",
        "ratings": {"phonetic": "상", "register": "상", "suspense": "중", "polysemy": "상", "compression": "상", "translatability": "중"},
        "strengths": [
            "1) 연음(Liaison)과 동음이의(Calembour): 단어 경계가 부드럽게 이어지는 음운 특성 덕분에, 띄어쓰기 해석에 따라 전혀 다른 두 문장으로 들리는 재치(Esprit)가 발달했다.",
            "2) 베를랑(Verlan) 역어 슬랭 및 vous/tu 인칭 대명사 낙차."
        ],
        "limits": [
            "1) 아카데믹 격식과 살롱 문화의 문턱: 맥락과 교양 전고(Allusion)를 공유하지 않으면 말장난이 지적 현학으로만 들려 대중적 장벽이 생길 수 있다.",
            "2) 연음 기반 말장난은 문자 번역 시 흔적도 남지 않는다."
        ],
        "signature_bit": "몰리에르 『타르튀프』(CAS-0019)의 위선 폭로 대사와 살롱식 Esprit 재치(CON-0014)."
    },
    {
        "id": "LNG-0007",
        "name": "스페인어 (Spanish)",
        "family": "굴절어(로망스어군) · SVO (유연 어순)",
        "ratings": {"phonetic": "상", "register": "중", "suspense": "중", "polysemy": "상", "compression": "중", "translatability": "중"},
        "strengths": [
            "1) 축소사·증대사(-ito, -azo, -ote) 접미사: 단어 끝에 접미사 하나만 붙여도 대상을 귀엽게 조롱하거나 과장되게 부풀리는 정서적 온도를 즉시 조절한다.",
            "2) 대륙을 가로지르는 방언 스펙트럼: 스페인·멕시코·아르헨티나·카리브해 간 같은 단어의 전혀 다른 속어 의미를 이용한 '알부르(Albur, 이중 암시 말장난)'가 극도로 발달했다."
        ],
        "limits": [
            "1) 지역별 속어 비호환성: 멕시코의 알부르가 스페인 마드리드에서는 전혀 다른 뜻이 되거나 아예 이해되지 않아, 같은 스페인어권 내에서도 번역이 필요할 때가 있다."
        ],
        "signature_bit": "멕시코 전통 '알부르(Albur)' — 겉으로는 일상 대화지만 청자만 알아듣는 이중 성적/위트 은유 대결."
    },
    {
        "id": "LNG-0008",
        "name": "러시아어 (Russian)",
        "family": "고굴절어(슬라브어군) · 자유 어순",
        "ratings": {"phonetic": "중", "register": "상", "suspense": "상", "polysemy": "상", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 6격 굴절 기반 자유 어순: 의미 손실 없이 단어를 자유롭게 도치해, 가장 충격적인 단어를 문장 맨 뒤로 미루거나 강세를 바꿀 수 있다.",
            "2) 아넥도트(Anekdot) & 에솝어 전통: 검열과 억압의 역사 속에서 권력을 직접 부르지 않고 비유와 냉소로 찌르는 구술 단편 유머가 극도로 정교해졌다."
        ],
        "limits": [
            "1) 역사·정치 암호 의존성: 소비에트·포스트소비에트 맥락과 관료 용어 패러디를 모르면, 문장을 완벽히 번역해도 왜 웃긴지 배경 각주 없이는 이해 불가하다.",
            "2) 접두사 동사 변주에 기댄 미묘한 어감 손실."
        ],
        "signature_bit": "검열을 피하는 '라디오 예레반(Radio Yerevan)' 문답형 아넥도트 구조."
    },
    {
        "id": "LNG-0009",
        "name": "아랍어 (Arabic)",
        "family": "3자음 어근 굴절어 · 양층언어(Diglossia)",
        "ratings": {"phonetic": "상", "register": "최상", "suspense": "중", "polysemy": "상", "compression": "상", "translatability": "최하"},
        "strengths": [
            "1) 푸스하(고전/공식) ↔ 암미야(일상 방언) 양층언어 낙차: 가장 엄숙한 코란·뉴스 문체로 시작해 갑자기 시장 바닥 속어로 떨어뜨리는 것만으로 압도적인 BVT 위반-안전 웃음이 터진다(TRN-0004).",
            "2) 3자음 어근 파생 체계: 동일한 세 자음 뿌리에서 뻗어 나온 단어들을 엮어 지적 말장난을 구성한다."
        ],
        "limits": [
            "1) AI(LLM) 및 기계번역의 치명적 취약 지점(SRC-0038, CEX-0013): 최신 LLM조차 푸스하와 암미야의 사회적 권위 낙차를 평준화해 버려, 문법은 맞지만 재미는 0인 문장을 출력한다.",
            "2) 20여 개국 방언 차이(이집트 vs 레반트 vs 걸프)로 인한 상호 이해 장벽."
        ],
        "signature_bit": "주하(Juha) 설화 및 현대 아랍 스탠드업의 푸스하-암미야 급락 개그(SRC-0038)."
    },
    {
        "id": "LNG-0010",
        "name": "힌디어 (Hindi)",
        "family": "인도-아리아어군 · SOV · 다중 어역",
        "ratings": {"phonetic": "중", "register": "상", "suspense": "상", "polysemy": "중", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 3중 어휘 스펙트럼(산스크리트어역 vs 페르시아·아랍어역 vs 영어 Hinglish): 고상한 산스크리트 한자식 어휘와 서민적 힌두스타니/영어 슬랭을 한 문장에 섞어 계층·세대 충돌을 웃음으로 만든다.",
            "2) SOV 후치 어순과 다채로운 존칭 3단계(तू / तुम / आप) 전환."
        ],
        "limits": [
            "1) 다언어 코드 스위칭(Hinglish) 의존: 영어와 힌디어가 동시에 작동하는 맥락이라 단일 언어로 번역하면 어역 충돌의 맛이 사라진다."
        ],
        "signature_bit": "현대 인도 스탠드업의 '순수 산스크리트 격식어 ↔ 뭄바이 길거리 Hinglish' 코드 스위칭."
    },
    {
        "id": "LNG-0011",
        "name": "고전 한문 (Classical Chinese)",
        "family": "고대 고립어 · 극단적 단음절 압축",
        "ratings": {"phonetic": "상", "register": "상", "suspense": "중", "polysemy": "최상", "compression": "최상", "translatability": "최하"},
        "strengths": [
            "1) 한 글자(표의문자)의 다의성과 파자(破字): 글자의 모양을 쪼개거나(김삿갓, CAS-0004) 한 글자에 여러 품사를 중첩해 4~8자 대구(對句) 안에 방대한 풍자를 압축한다.",
            "2) 전고(典故) 인용 풍간: 고전 경전의 한 구절을 슬쩍 비틀어 절대 권력자를 우회 비판하는 골계(CON-0017)의 본산이다."
        ],
        "limits": [
            "1) 높은 문해 장벽과 음운 변화: 고대 상고음·중고음이 현대 한국어/중국어와 달라 당시의 압운과 동음이의가 현대 독자에게는 주석 없이 보이지 않는다.",
            "2) 서양어 직역 시 표의문자 자형 유희(파자) 100% 불가능."
        ],
        "signature_bit": "사마천 『사기』 「골계열전」(HIS-0005)의 순우곤 일명경인(CAS-0001) & 김삿갓 파자시(CAS-0004)."
    },
    {
        "id": "LNG-0012",
        "name": "고대 그리스어 · 라틴어",
        "family": "고대 굴절어 · 자유 어순",
        "ratings": {"phonetic": "중", "register": "상", "suspense": "상", "polysemy": "상", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 자유 어순의 수사적 도치(Hyperbaton): 격변화 어미가 문법 역할을 표시해 주므로, 단어를 극단적으로 떨어뜨려 배치했다가 마지막 단어로 의미를 폭파시킬 수 있다.",
            "2) 서구 풍자(Satura)와 구희극(Aristophanes, HIS-0003)의 합성어 조어력: 수십 음절짜리 과장된 가짜 합성어를 만들어 철학자와 정치인을 조롱했다."
        ],
        "limits": [
            "1) 사어(Dead language)의 구술 타이밍 손실: 현존 필사본 텍스트만 남아 있어, 당대 극장에서 배우가 어떤 억양과 침묵(ms)으로 대사를 쳤는지 복원할 수 없다(G14 사료 한계)."
        ],
        "signature_bit": "『필로겔로스』(HIS-0004) 학자 농담 및 아리스토파네스 『구름』의 과장 합성어 풍자."
    },
    {
        "id": "LNG-0013",
        "name": "포르투갈어 (Portuguese)",
        "family": "로망스어군 · SVO · 축소사/증대사",
        "ratings": {"phonetic": "상", "register": "중", "suspense": "중", "polysemy": "상", "compression": "중", "translatability": "중"},
        "strengths": [
            "1) 축소사(-inho) 정서 조절: 심각한 사안이나 권위적 대상에 '-inho'를 붙여 순식간에 귀엽게 격하하거나 비꼬는 뉘앙스를 만든다.",
            "2) 브라질 '조에이라(Zoeira)' 문화: 자기비하와 인터넷 밈을 끝없이 변주하는 집단 유희 에너지가 강하다."
        ],
        "limits": [
            "1) 리스본(유럽)과 상파울루/리우(브라질) 간 어휘·억양 괴리가 커서 같은 언어권 내에서도 지역 맥락을 모르면 농담이 빗나간다."
        ],
        "signature_bit": "브라질 포르투갈어 축소사(-inho) 기반의 친밀한 비꼬기 및 인터넷 Zoeira 밈."
    },
    {
        "id": "LNG-0014",
        "name": "이탈리아어 (Italian)",
        "family": "로망스어군 · SVO · 다중감각 제스처 결합",
        "ratings": {"phonetic": "상", "register": "상", "suspense": "중", "polysemy": "상", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 언어(L5) + 손짓(L2) 동시 결합: 250여 종 이상의 관습적 손짓 제스처가 문장과 결합해 시각적 과장을 즉각 증폭한다.",
            "2) 지역 방언(나폴리·로마·시칠리아 vs 밀라노) 낙차를 활용한 코메디아 델라르테 전통."
        ],
        "limits": [
            "1) 텍스트(자막)만 남으면 발화자의 손짓·얼굴 표정·억양(L1~L2)이 통째로 빠져 웃음 강도가 절반 이하로 떨어진다."
        ],
        "signature_bit": "코메디아 델라르테 즉흥 연희와 북부-남부 방언 억양 전환 스탠드업."
    },
    {
        "id": "LNG-0015",
        "name": "튀르키예어 (Turkish)",
        "family": "튀르크어족 · 교착어 · SOV · 증거성(-miş)",
        "ratings": {"phonetic": "중", "register": "상", "suspense": "최상", "polysemy": "중", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 증거성 시제(-miş) 회피 기제: '직접 보지 않고 남에게 들었다'는 문법 어미(-miş)를 사용해 책임을 회피하면서 권력자나 이웃을 비꼬는 미묘한 거리두기가 가능하다.",
            "2) 나스레딘 호자(Nasreddin Hodja) 우화 전통과 SOV 어말 반전."
        ],
        "limits": [
            "1) 증거성 어미(-miş)의 뉘앙스가 영어나 한국어 직역 시 단순 과거형으로 평준화되어 화자의 능청스러운 발뺌이 사라진다."
        ],
        "signature_bit": "나스레딘 호자의 역설 우화('가마솥이 새끼를 낳았다가 죽었다') 및 증거성 어미 유머."
    },
    {
        "id": "LNG-0016",
        "name": "페르시아어 (Persian)",
        "family": "인도유럽어족(이란어파) · SOV · 타아로프(Ta'arof)",
        "ratings": {"phonetic": "중", "register": "최상", "suspense": "상", "polysemy": "상", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 타아로프(Ta'arof) 예의 전복: 극단적인 의례적 겸양과 사양 표현을 과잉 적용해 상대를 당황시키거나 위선을 찌르는 고도의 반어적 예의(Polite Sarcasm)가 발달했다.",
            "2) 오베이드 자카니 등 고전 페르시아 풍자 문학 전통."
        ],
        "limits": [
            "1) 타아로프 문화 규범을 모르는 외부인에게는 과장된 예의가 진짜 친절이나 복종으로 오독되어 반어가 작동하지 않는다."
        ],
        "signature_bit": "서로 돈을 안 받겠다고/더 내겠다고 극존칭으로 싸우는 타아로프 역전 스케치."
    },
    {
        "id": "LNG-0017",
        "name": "폴란드어 (Polish)",
        "family": "서슬라브어군 · 7격 굴절어 · 자유 어순",
        "ratings": {"phonetic": "상", "register": "중", "suspense": "상", "polysemy": "상", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 검열 우회 카바레(Kabaret) 전통: 20세기 체제 억압 속에서 관료주의의 모순을 일상 대화로 치환하는 건조한 블랙 유머가 극도로 발달했다.",
            "2) 7격 굴절어 기반의 자유 어순 도치와 복잡한 자음군 동음이의."
        ],
        "limits": [
            "1) 동유럽 특유의 역사적 체념과 냉소 맥락이 없으면 단순한 비관론이나 불평으로 오독되기 쉽다."
        ],
        "signature_bit": "폴란드 풍자 카바레(Kabaret)의 관료주의 부조리 문답."
    },
    {
        "id": "LNG-0018",
        "name": "네덜란드어 (Dutch)",
        "family": "서게르만어군 · V2 / 종속절 SOV",
        "ratings": {"phonetic": "중", "register": "하", "suspense": "상", "polysemy": "중", "compression": "중", "translatability": "중"},
        "strengths": [
            "1) 드로허 휘모르(Droge humor, 건조한 데드팬): 완곡어법 없이 직설적으로 핵심을 찌르면서도 감정을 0으로 유지해 대비 효과를 만든다."
        ],
        "limits": [
            "1) 고맥락 완곡 문화권(예: 동아시아) 청자에게 직역하면 유희 표지 없는 직설이 '무례한 공격(악성 위반)'으로 받아들여질 위험이 크다."
        ],
        "signature_bit": "감정 기복 0으로 민망한 진실을 툭 던지는 네덜란드식 Droge humor."
    },
    {
        "id": "LNG-0019",
        "name": "스웨덴어 (Swedish)",
        "family": "북게르만어군 · V2 · 2성조(피치 악센트)",
        "ratings": {"phonetic": "상", "register": "중", "suspense": "중", "polysemy": "상", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 피치 악센트(Accent 1 vs 2) 동음이의: 철자는 같아도 음높이 곡선에 따라 뜻이 갈리는 말장난(Ordlek)과 고텐부르크식 유머가 발달했다.",
            "2) 얀테의 법칙(Janteloven) 기반의 건조한 자기비하."
        ],
        "limits": [
            "1) 피치 악센트 구분이 없는 외국어로 옮기면 동음이의 말장난이 100% 증발한다."
        ],
        "signature_bit": "피치 악센트 차이를 이용한 스웨덴 고텐부르크식 동음이의 말장난(Ordlek)."
    },
    {
        "id": "LNG-0020",
        "name": "베트남어 (Vietnamese)",
        "family": "오스트로아시아어족 · 고립어 · 6성조",
        "ratings": {"phonetic": "최상", "register": "최상", "suspense": "중", "polysemy": "상", "compression": "최상", "translatability": "최하"},
        "strengths": [
            "1) 6성조 노이라이(Nói lái): 두 음절의 초성과 운모·성조를 서로 맞바꾸어 겉으로는 평범한 말 속에 숨겨진 풍자나 욕설을 심는 세계 최고 수준의 음운 치환 기제다.",
            "2) 친족어 기반 인칭대명사(anh/em/chú/bác): 대화 도중 호칭 하나만 바꿔도 위계와 친밀도가 순식간에 뒤집힌다."
        ],
        "limits": [
            "1) 6성조와 단음절 구조가 없는 외부 언어로는 Nói lái 말장난을 직역하는 것이 원천적으로 불가능하다."
        ],
        "signature_bit": "음절·성조를 교차 치환해 숨은 풍자를 드러내는 베트남 전통 Nói lái."
    },
    {
        "id": "LNG-0021",
        "name": "태국어 (Thai)",
        "family": "크라다이어족 · 고립어 · 5성조 · 어역 분리",
        "ratings": {"phonetic": "최상", "register": "최상", "suspense": "중", "polysemy": "상", "compression": "상", "translatability": "최하"},
        "strengths": [
            "1) 카무안(Kham Phuan) 음절 뒤집기: 5성조와 말끝 자음을 교차해 반전 의미를 만드는 구술 말장난이 일상 대화에 깊이 자리 잡고 있다.",
            "2) 왕실어·승려어·일상어 간의 거대한 어역 낙차."
        ],
        "limits": [
            "1) 5성조 음절 치환 규칙과 '사바이(유쾌한 완화)' 문화 맥락이 없으면 번역 시 단순 횡설수설로 변한다."
        ],
        "signature_bit": "5성조 음절 끝을 뒤집어 뜻밖의 의미를 터뜨리는 태국식 Kham Phuan."
    },
    {
        "id": "LNG-0022",
        "name": "인도네시아어 · 말레이어",
        "family": "오스트로네시아어족 · SVO · 접사/중첩",
        "ratings": {"phonetic": "상", "register": "상", "suspense": "상", "polysemy": "상", "compression": "상", "translatability": "하"},
        "strengths": [
            "1) 펠레세탄(Pelesetan): 유명 구호나 브랜드 발음을 한 글자만 슬쩍 비틀어 딴소리로 바꾸는 즉흥 말장난.",
            "2) 판툰(Pantun) 4행시: 앞 2행에 자연 이미지(설정)를 깔고 뒤 2행에서 전혀 다른 유머/풍자(펀치라인)로 꺾는 전통 시형."
        ],
        "limits": [
            "1) 자카르타 구어 슬랭(Bahasa Gaul)과 판툰 압운 구조가 직역 시 평범한 산문으로 뭉개진다."
        ],
        "signature_bit": "4행시 앞뒤 대비로 웃기는 전통 판툰(Pantun)과 현대 Pelesetan 말장난."
    },
    {
        "id": "LNG-0023",
        "name": "스와힐리어 (Swahili)",
        "family": "니제르콩고어족(반투) · 18개 명사 부류",
        "ratings": {"phonetic": "중", "register": "상", "suspense": "중", "polysemy": "상", "compression": "중", "translatability": "하"},
        "strengths": [
            "1) 속담(Methali) 패러디 + 솅(Sheng) 슬랭: 엄숙한 동아프리카 전통 속담의 결말을 현대 도시 현실로 비틀거나, 명사 부류 접두사를 고의로 어긋나게 써서 희화화한다."
        ],
        "limits": [
            "1) 18개 명사 부류(Noun Class) 접두사 일치 규칙을 어겨서 만드는 문법 유머는 비반투어 번역 시 구현되지 않는다."
        ],
        "signature_bit": "스와힐리어 전통 속담(Methali) + 나이로비 청년 슬랭 솅(Sheng) 코드 스위칭."
    },
    {
        "id": "LNG-0024",
        "name": "수어 체계 (KSL · ASL)",
        "family": "시각-공간 언어 · 3차원 동시 문법 · 비수지 표지",
        "ratings": {"phonetic": "해당없음", "register": "상", "suspense": "상", "polysemy": "최상", "compression": "최상", "translatability": "최하"},
        "strengths": [
            "1) 3차원 공간 동시성(CLM-0011): 음성 언어는 시간축에 한 단어씩만 말할 수 있지만, 수어는 왼손·오른손·눈썹·입모양을 동시에 겹쳐 두 장면을 한꺼번에 연출한다.",
            "2) 수형(Handshape) 말장난 및 도상성(Iconicity) 과장."
        ],
        "limits": [
            "1) 문자(텍스트) 기록 불가(TRN-0006): 글로 옮기는 순간 3차원 공간 배치와 비수지 안면 표지가 100% 증발하므로 반드시 영상·시각 매체로만 보존된다."
        ],
        "signature_bit": "동일한 수형(Handshape)을 유지한 채 사물과 인물을 오가는 시각-공간 각본 전환(CLM-0011)."
    },
]

