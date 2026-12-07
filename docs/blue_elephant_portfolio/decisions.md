# 블루엘리펀트 Creative Intern 포트폴리오 — 결정 기록

바탕: 0_기업 분석 세션이 보낸 자료(cogito5170/gentleMonster @ claude/gracious-edison-inoq0z — docs/company_analysis/blue_elephant/02b_captures.md · 04_analysis.md · 05_user.md).
JAJU 포트폴리오와는 별개 작업.

| 날짜 | 결정 |
|---|---|
| 2026-10-30 | 지원서 '업무 유관 URL'(선택)은 **우선 생략**한다 (사용자: "우선 URL은 생략한다."). 개인 인스타그램(ju_03.25) · 사진 모음 링크는 넣지 않는다 — 사진은 필요하면 포트폴리오 PDF 안에서만 보여 준다. |

## 프로젝트 묶음 제목 후보 (2026-11-02, 미정)
사용자: "해당 프로젝트(1 웹디자인 · 2 전광판 · 3 전시 실외 · 4 전시 실내 · 5 SNS 운영)를 담을 수 있는 영어 단어의 제목 … '다중의 작업이 가능한'을 내포할 수 있는 단어를 추천하라."
- 공통점: 다섯 작업 모두 같은 사진들을 서로 다른 '틀'(웹 화면 · 전광판 · 실외 진열창 · 실내 액자 · 인스타그램 카드)에 넣는다. 블루엘리펀트 = 안경 프레임.
- 권함: **MULTIFRAME** (여러 틀 — 다중 + 프레임). 다른 후보: RANGE · FACETS · PRISM · ACROSS · VERSATILE.
- 11-02 추가 — 사용자: "VERSATILE과 같은 유의어를 더 추천해라. 강하고 직관적인 단어를 원한다."
  권함 **ADAPT**(매체에 맞춰 바꾼다 — 짧은 동사) · **ALL-ROUND**(만능). 그 밖에 FLEX('플렉스' 과시 뜻 주의) · SHIFT · AGILE · OMNI · MULTIPLY · CHAMELEON · PROTEAN(강하지만 덜 직관적).

## 표지 PROTEAN — 버튼 글 · 디자인 요소 (2026-11-02)
사용자: "포트폴리오 커버를 제작 중이다. 제목은 PROTEAN 으로 설정했다. 우측 하단 버튼에 사용자를 설명할 수 있는 영단어를 넣어라. 또한, 현재의 틀을 바탕으로 '디자인적' 요소를 추가할 수 있다면 추가한 안도 제안해라."
→ `cover/cover_mock.pdf` (A 버튼 글 · B 디자인 요소) · `python3 tools/blue_elephant/cover_mock.py` · 바탕은 사용자 화면 `cover/cover_in_progress.jpg`
- 버튼 글 권함: **SPACE · LENS · STYLE** (건축 · 사진과 안경 렌즈 · 패션 — 공고 우대 '패션 · 사진 · 건축', 인스타그램 소개 'DESIGNER'). 가운데 '2026' 은 오른쪽 위와 겹쳐 글로 바꿈.
  다른 세트: ARCHITECTURE · PHOTOGRAPHY · FASHION (공고 낱말 그대로, 길다) / OBSERVE · FRAME · STYLE (하는 일, 동사) / DESIGNER · 2026 · PORTFOLIO (지금 틀 유지).
- B 디자인 요소: 사전 뜻풀이 한 줄(pro·te·an … able to take many forms) · 제목 O 를 렌즈처럼 감싼 가는 원 · 버튼 번호 01–03 · 맨 위 눈금 기준선 · 네 모서리 뷰파인더 · 오른쪽 렌즈 초점 괄호 'LENS — 02' · 세로 'FAMILIAR UNFAMILIAR' · 'No. 00 / COVER'.
- 제목 철자: 메시지의 'PROTEN' 이 아니라 화면대로 **PROTEAN** 이 맞다.

## 표지 문구 '나는 ~가 가능합니다' 세 안 (2026-11-02, 미정)
사용자: 공고(담당업무 · 자격요건 · 우대사항)를 참고해 2–3줄 영어로 '나는 ~가 가능합니다!'를 전하는 세 안. 참고 꼴: "Shaping what's next. / Through bold digital identity."
- A (권함) One eye, many forms. / From thumbnail to campaign, / I shape what every frame needs.
- B Space trained my eye. The lens sharpened it. / Now it's ready for every screen — / detail page, banner, feed.
- C Imagine it. Frame it. Deliver it. / Retouching, layout, AI-made visuals — / every file in place, every deadline met.
- 쓰지 않은 것: Premiere · After Effects · Figma(사용자 답 UQ2 — 써 본 적 없음), 영상 편집. AI 는 사용자 결정(적극 활용)대로 넣음.

## SNS 쪽 — 겹친 아이폰 셋 (2026-11-03)
사용자: 인스타그램 카드 셋 쪽을 TV Azteca 인스타그램 목업 꼴로 — 맨 위 로고 비움 · 아이폰 셋 안에 각 페이지 · 사례처럼 겹침 · 검은 바탕.
→ `sns_phones/sns_phones.png`(3840 × 2160) · `sns_phones.pdf`(1920 × 1080) · `python3 tools/blue_elephant/sns_phones.py`
- 가운데 휴대폰(격자 9장)이 앞에 크게, 양옆(바위 · 미술관)은 뒤에서 조금 위로. 화면 안은 인스타그램 화면(맨 위 줄 · 스토리 · 게시물 머리 · 사진 · 반응 · 아래 메뉴).
- 맨 위 가운데(y 약 40–190px)는 로고 자리로 비워 둠. 좋아요 수 · 댓글 같은 지어낸 숫자와 글은 넣지 않음.
- 사진은 사용자 카드 화면에서 잘라 냄(post_left · post_grid · post_right, 해상도 낮음) — 원본으로 바꾸면 더 선명.
- 11-03: 사용자 "스크린의 좌측 상단 Jeonghyeokju 부터 우측 하단 저장 표시까지 화면을 흰색으로 변환하라. 3개 모두. 1920x1080(픽셀) 일러스트 파일로."
  → `sns_phones/sns_phones_blank.svg`(일러스트레이터에서 열면 층별 벡터, 1920 × 1080 px) · `.pdf`(1920 × 1080 pt = 일러스트레이터 1920 × 1080 px, 글꼴 포함) · `.png` 미리 보기.
  게시물 칸(아이디 줄 ~ 반응 · 저장 줄)을 흰 사각형 POST_AREA_LEFT · RIGHT · CENTER 로 — 쪽을 얹거나 클리핑 마스크로. 로고 자리 LOGO_AREA(빈 틀). `python3 tools/blue_elephant/sns_phones_blank.py`

## 이력 쪽 Resume. (2026-11-03)
사용자: "사용자의 이력서의 내용을 참고하여 사용자에게 맞추어진 1번 사례(Resume. · Education · Skills · Experiences)의 이미지를 제작하라. 일러스트 파일로 제공하라."
→ `resume/resume_page.svg`(일러스트레이터 층별 벡터) · `.pdf`(1920 × 1080 pt) · `.png` · `python3 tools/blue_elephant/resume_page.py`
- Education: University of Seoul · 2020 – present · B.Arch 5년제 · 설계 7학기. Skills: AutoCAD · Rhino · Enscape · Photoshop · Illustrator · InDesign / Korean · English(리서치) · Photography · AI imaging.
- Experiences: A.CO.LAB 인턴(2026.08, 실측 · 모델링 · 문화역서울284 전시 모형) · 설계 스튜디오(City · Courtyard · Path · Hollow) · 카페(창고 그리드 · 홀 재배치) · 해비타트 · 육군 병장(표창 2회).
- 뺀 것: JAJU 라운딩 VMD 지원 줄 · VMD 말 · 휴학 연도 · 연락처. 확인 필요: 카페 영어 이름, 전시 영어 제목('Design of Care'), 'AI imaging'(사용한 도구 이름을 쓸지).
- 11-03: Skills 왼쪽 칸 순서를 사용자 지시대로 Photoshop · Illustrator · AutoCAD · Rhino · Enscape (InDesign 은 맨 아래 유지).
- 11-03: Skills 다시 — 왼쪽 Photoshop · Illustrator · InDesign · AutoCAD · Rhino · Enscape, 오른쪽 Korean · English · AI imaging · Photography.
- 11-03: Skills 오른쪽 칸 — Korean · English · (빈 칸) · AI imaging · Photography.

## 마지막 쪽 Thank you. (2026-11-03)
사용자: 사례(Thank you. · Contact)를 "사용자에 맞게 제작하고 일러스트로 제공하라."
→ `thanks/thanks_page.svg` · `.pdf`(1920 × 1080 pt) · `.png` · `python3 tools/blue_elephant/thanks_page.py`
- Contact: Name Jeong Hyeokju · Mail aa3391@naver.com · Phone +82 10-8582-3257 (이력서 CONTACT ME). LinkedIn · Behance 같은 링크 줄은 넣지 않음(URL 생략, D47).
- 이력 쪽과 같은 글꼴 · 색 · 옅은 큰 글자. 왼쪽 세로 쪽 번호는 'P/ 00' 자리 표시 — 책 순서가 정해지면 바꿈.

## 디자인 회사 이름 · 소개 글 (2026-11-17)
- 사용자 결정: 회사 이름 **TEKTON DESIGNMENT** (tekton = 그리스어 '짓는 사람', architect 의 어원 / designment = design + -ment).
- 참고 이미지(Nexus Logistics 소개 글, 다른 회사)의 꼴 — 낱말마다 첫 글자 대문자, 한 문단 — 로 디자인 회사 소개 글 세 안을 씀(A 권함: 건축 뿌리 · 짓는 사람의 정밀함 · 공간과 화면). 원문은 번역만 하고 쓰지 않음.
- 11-17: 소개 글은 **A안**으로 결정 — "Tekton Designment Is A Thoughtful And Contemporary Design Studio With Roots In Architecture And A Practice In Visual Design, Shaping Every Frame With A Builder's Precision. We Are Dedicated To Crafting Clear And Imaginative Visuals For Brands Across Space And Screen, Ensuring Every Idea Is Built To Be Seen, Remembered And Lived In."
- 11-17: 한 줄 문구('Nexus Logistics: Delivering With Radar-Like Precision Worldwide.' 꼴) 후보 — 권함 "Tekton Designment: Building Every Frame With A Builder's Precision." (A안의 'A Builder's Precision' 을 받음).

## Resume 앞 쪽 — SNOW 앱 제안 (2026-12-04)
사용자: Resume 앞에 둘 쪽 — 스노우 앱 홈 화면 변경 제안(Before · After · 새 아이콘 다섯, 'Proposed to SNOW')을 Resume 쪽과 무드가 맞게 고쳐 PDF 로.
→ `snow/snow_page.pdf`(1920 × 1080 pt) · `.png` · `python3 tools/blue_elephant/snow_page.py`
- Resume 와 같은 꼴: 밝은 회색 · 옅은 큰 'Proposal.' 위 진한 제목 · 굵은 머리 + 이탤릭 회색 부제 · 왼쪽 세로 'P/ 02 | Proposal'.
- 왼쪽 Home screen(Before · After 화면), 오른쪽 New icons(High Quality · Template · One-touch Body · Future Baby · My Emoticon) + Why 세 줄.
- 확인 필요: Why 세 줄은 시안에서 읽은 의도(그림 기호 → 결과 사진 · 아래 트렌드 카드와 같은 사진 톤 · 배치 그대로). '나만의 이모티콘'은 Before 와 같은 그림이라 바뀐 아이콘인지 확인. 'Proposed to SNOW' 문구는 넣지 않음(제목 Proposal. 로 대신) — 원하면 부제로.
- 12-04: 왼쪽 Before · After 강조 — 화면 키움(300 × 650), 'Before' · 'After' 를 굵은 머리로 화면 위에, Before 는 옅게, 바뀐 칸에 표시(Before 점선 · After 하늘색 실선 + 번호 1–5), 오른쪽 아이콘에도 같은 번호, 두 화면 사이 화살표.
- 12-05: 레이아웃 정돈 — Resume 와 같은 두 단(x 208 · 970), 머리 줄 y 330 · 내용 윗선 y 410 · 아랫선 y 970 을 두 단이 함께 씀. 아이콘 다섯을 한 줄로, Why 위에 가는 선, 제목 아래 부제 'Proposed to SNOW — SNOW app home screen' 복원. (InDesign 요청은 사용자가 중단 → PDF 로)
- 12-05: InDesign — `snow/indesign/snow_page.idml`(1920 × 1080 pt, 쪽 1) · `snow/snow_indesign.zip`(링크 · 글꼴 · 기준 PDF) · `python3 tools/blue_elephant/indd_snow.py`. 아이콘은 둥근 모서리를 투명 PNG(*_r.png)로 구워 PDF 와 같게. html2idml: 세로 회전 글 상자 · 사진 투명도 · PNG 링크 형식.
- 12-05: 일러스트레이터 — `snow/snow_page.svg`(1920 × 1080 px, 층별 벡터 · 사진 base64 로 안에) · `snow/snow_page_ai.pdf`(SVG 그대로, 1920 × 1080 pt) · `python3 tools/blue_elephant/ai_snow.py`. 공통 도구 `svg_from_html.py`(HTML 쪽 → SVG).
- 12-05: 일러스트레이터에서 '이미지 누락' — SVG 의 href 를 xlink:href 로 바꿈(일러스트레이터는 xlink 만 읽음). 사진을 연결한 판 `snow/snow_page_linked/`(snow_page.svg + images/) · `snow_page_linked.zip` 도 만듦.
- 12-05: Why 세 줄 한국어 판 — 01 기호가 아니라 결과를 보여 준다 · 02 하나의 시각 언어 · 03 배치는 그대로, 아이콘만 바꾼다.
- 12-05: 사용자가 쓴 변경 이유(한국어) → 영어 판. 01 Icons 1–3: one visual language (사진과 기호가 섞여 잘 안 보임 → 모두 사진) · 02 Icon 4: a softer yellow (어린이에 맞는 노랑, 톤을 낮춰 튀지 않게) · 03 Icon 5: a lighter green (4번과 어울리게 밝은 초록).

## SNOW 제안 2쪽 — 실행 광고 → 홈 상단 배너 (2026-12-05)
사용자: "(변경_제안.ai) 일러스트 파일이 완성된 폼이다. 제안 2페이지 — 어플을 실행하면 광고가 뜨고 홈 화면이 나온다. 켜자마자 광고가 나오는 것과 5초 동안 스킵을 못 하는 점이 불편 → 상단에 배너를 만들고 광고가 뜨게 수정. 완성된 폼에 맞추어 pdf."
→ `snow/snow_page2.pdf`(1920 × 1080 pt) · `.png` · `python3 tools/blue_elephant/snow_page2.py` · 폼 원본 `snow/p2/form_page1.ai`, 화면 캡처 `snow/p2/*.jpg`
- 폼(사용자 완성 1쪽)에서 잰 자리 · 크기 그대로: 제목 90.4pt, Before/After 42.4pt, 화면 304 × 659 (x 107 · 496, y 344), 오른쪽 단 머리 39pt, 선 y 541, Why 33.4pt, 항목 21.4 / 17.9pt. Arial → 같은 폭 Liberation Sans.
- 왼쪽: Before 전면 광고(건너뛰기 단추 점선), After 상단 배너 홈(배너 하늘색 실선 + 번호 1). 오른쪽 Launch flow: Before 광고 → 홈 / After 홈 + 배너, '1 screen before home → home first'.
- Why: 01 Home comes first (Launch) · 02 No forced wait (5-second skip) · 03 The ad stays in view (Top banner) — 03 의 '한 번 눌러 열린다'는 해석, 확인 필요.
- 12-05: 2쪽 제목을 'Proposal 02.' 로 (사용자). PDF · PNG · JPG 다시 냄.
- 12-05: 사용자 정정 — 제안 대상 앱은 SNOW 가 아니라 **B612**. 2쪽 부제를 'Proposed to B612 — App launch ad' 로. 1쪽(사용자 .ai)의 'Proposed to SNOW — SNOW app home screen' 도 'Proposed to B612 — B612 app home screen' 으로 고쳐야 함(사용자 파일). 폴더 · 파일 이름(snow/)은 그대로 둠.
- 12-07: 광고 스킵 대기 시간 5초 → 6초 (사용자) — 2쪽의 세 곳(Before 부제 · Launch flow 한국어 · Why 02) 모두.
- 12-07: Why 03 에서 '… and opens with a single tap' 삭제(시안이 그렇게 작동한다는 근거 없음, 해석이었음) → 'The same 18 Pro ad now sits at the top of home, the first thing seen on every visit.'
