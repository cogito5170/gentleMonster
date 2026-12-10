# 소파에서 게임하는 아빠와 아들 — 미드저니 V7 프롬프트

참고: 사용자가 보낸 사진 (거실 소파에서 컨트롤러를 들고 웃는 아빠와 아들, 뒤로 흐린 오픈 키친, 3:2).

첨부: 참고 사진은 Style Reference 칸에만 넣고 `--sw 100` 을 더한다 (색감 · 빛만). Image Prompt 칸에 넣으면 사진 속 사람과 구도를 거의 그대로 베낀다.

순서: 사진 종류 → 장면 → 인물 1 → 인물 2 → 동작 · 표정 → 소품 → 배경 → 빛 · 색 → 구도 · 마감 → 파라미터

> 한국어 (확인용): 생활 광고 사진, 밝은 거실 소파에 나란히 앉아 비디오 게임을 하는 아빠와 어린 아들, 30대 흑인 남성 (짧은 머리, 짧은 수염, 흰 티셔츠 위에 카키색 셔츠, 청바지), 6살쯤 곱슬머리 남자아이 (연회색 헨리넥 티셔츠, 청바지), 둘 다 검은 게임 컨트롤러를 두 손으로 잡고 카메라 왼쪽 밖의 화면을 보며 크게 웃음, 베이지색 패브릭 소파, 뒤로 흐릿한 오픈 키친과 나무 선반, 창으로 들어오는 부드러운 자연광, 따뜻한 색감, 얕은 피사계 심도, 허리 위 구도, 사실적인 사진 / 제외: 글자, 로고, 워터마크

```
lifestyle photo, father and young son sitting side by side on a sofa in a bright living room playing video games, Black man in his thirties with short hair and a short beard, khaki overshirt over a white t shirt and jeans, boy about six years old with curly hair in a light grey henley t shirt and jeans, both holding black game controllers with both hands, laughing and looking toward a screen off camera to the left, beige fabric sofa, blurred open kitchen and wooden shelves in the background, soft natural window light, warm tones, shallow depth of field, waist up framing, photorealistic commercial photography --ar 3:2 --style raw --stylize 100 --no text, logo, watermark
```

바꿔 넣기: 한국인 가족 → `Korean man in his thirties` · `Korean boy about six years old with short black hair`.
손 · 컨트롤러가 뭉개지면 Vary (Region) 으로 그 부분만 다시.

## 결과를 백인 가족으로 바꾸기 (2026-12-10)

결과물은 1:1 (1024 × 1024). 바꿀 때도 `--ar 1:1` 을 유지한다.

### A. Editor → Vary Region (권장: 배경 · 소파 · 구도 유지)

결과물을 Editor 로 열고, 두 사람의 머리 · 얼굴 · 목 · 팔 · 손을 선택 (한 번에 한 사람씩 하면 더 깔끔).

> 한국어 (확인용): 밝은 거실 소파에 나란히 앉아 비디오 게임을 하는 아빠와 어린 아들, 짧은 밝은 갈색 머리와 옅은 수염의 30대 백인 남성 (밝은 피부, 흰 티셔츠 위에 카키색 셔츠, 청바지), 웨이브 진 밝은 갈색 머리의 6살쯤 백인 남자아이 (밝은 피부, 연회색 헨리넥 티셔츠, 청바지), 둘 다 검은 게임 컨트롤러를 두 손으로 잡고 카메라 왼쪽 밖의 화면을 보며 크게 웃음, 창으로 들어오는 부드러운 자연광, 따뜻한 색감, 사실적인 사진 / 제외: 글자, 로고, 워터마크

```
lifestyle photo, father and young son sitting side by side on a sofa in a bright living room playing video games, Caucasian man in his thirties with fair skin, short light brown hair and light stubble, khaki overshirt over a white t shirt and jeans, Caucasian boy about six years old with fair skin and wavy light brown hair in a light grey henley t shirt and jeans, both holding black game controllers with both hands, laughing and looking toward a screen off camera to the left, soft natural window light, warm tones, photorealistic --style raw --stylize 100 --no text, logo, watermark
```

### B. Imagine + Image Prompt (구도는 비슷하게, 전체를 새로)

결과물 → Image Prompt 칸.

> 한국어 (확인용): A 의 문장 + 베이지색 패브릭 소파, 뒤로 흐릿한 화이트 오픈 키친과 나무 선반, 얕은 피사계 심도, 허리 위 구도

```
lifestyle photo, father and young son sitting side by side on a sofa in a bright living room playing video games, Caucasian man in his thirties with fair skin, short light brown hair and light stubble, khaki overshirt over a white t shirt and jeans, Caucasian boy about six years old with fair skin and wavy light brown hair in a light grey henley t shirt and jeans, both holding black game controllers with both hands, laughing and looking toward a screen off camera to the left, beige fabric sofa, blurred white open kitchen and wooden shelves in the background, soft natural window light, warm tones, shallow depth of field, waist up framing, photorealistic --iw 2 --ar 1:1 --style raw --stylize 100 --no text, logo, watermark
```

`white man` 대신 `Caucasian man ... fair skin` 을 쓴다 (`white` 가 흰 옷 · 흰 배경으로 읽히는 것을 피함).

## TEKTON 홈페이지용 — 기사 사진 무드를 브랜드 캠페인 무드로 (2026-12-10)

참고 1: 세럼 스포이트를 눈가에 대는 금발 여성 (뷰티 브랜드 홈페이지 컷). 참고 2: 위 백인 가족 결과물.

### 왜 1은 홈페이지, 2는 기사처럼 보이나

| 요소 | 1 (홈페이지) | 2 (기사) |
|---|---|---|
| 배경 | 무늬 없는 웜 베이지 스튜디오 벽 — 장소 정보 없음 | 실제 거실 · 주방 · 선반 · 창 — "어느 집의 순간" |
| 빛 | 정면의 크고 부드러운 확산광, 대비 낮음 | 창 역광 · 햇빛 번짐, 하이라이트 날아감 |
| 색 | 피부 · 베이지 · 금발 톤온톤 + 민트 한 점 | 카키 · 데님 · 흰색 · 나무 · 검정이 섞임 |
| 표정 | 입을 거의 다문 미소, 카메라 응시 — 연출된 침착함 | 입을 크게 벌린 웃음, 화면 밖 응시 — 포착된 순간 |
| 제품 | 스포이트 끝만 프레임 가장자리에 — 쓰는 모습은 암시 | 컨트롤러가 화면 중앙에서 크게 보임 |
| 구도 | 가슴 위 클로즈업, 피사체가 화면을 채움, 85mm 정도의 압축 | 허리 위 와이드, 정보가 많음 |
| 스타일링 | 맨 어깨 — 옷이 말하지 않음 | 구겨진 셔츠 · 청바지 — 평상복 |
| 마감 | 매끈한 피부, 매트, 노이즈 없음 | 햇빛 안개 · 빛 번짐 |

정리: 1은 장소 · 사건을 지우고 사람과 빛 · 색만 남긴다. 2는 장소와 순간을 보여 준다. 바꿀 것은 배경 · 빛 · 색 · 표정 · 제품 크기 · 구도이고, "아빠와 아들이 같이 게임한다" 는 내용은 그대로 둔다.

### 2가 기사 사진처럼 읽히는 근거

기사 사진은 "무슨 일이 어디서 일어났나" 를 보여 주고, 홈페이지 사진은 "이 브랜드는 어떤 느낌인가" 를 보여 준다. 2는 앞쪽 관습을 그대로 따른다.

1. 카메라를 모르는 순간: 두 사람 모두 화면 왼쪽 밖을 보며 입을 크게 벌려 웃는다. 찍히는 줄 모르는 장면을 옆에서 본 시선 = 보도 · 다큐 사진의 문법.
2. 주제가 행위 자체: 컨트롤러 두 개가 화면 아래 중앙에 크게, 손과 함께 또렷하다. 썸네일로 줄여도 "게임하는 가족" 이 읽힌다 = 기사 주제 (게임 · 가족 · 스크린 타임) 를 설명하는 삽화의 역할.
3. 장소 정보: 창 · 오픈 키친 · 물건이 놓인 나무 선반 · 소파가 다 보인다. "어느 집 거실" 이라는 맥락을 준다 = 언제 · 어디서를 채우는 기사 사진.
4. 자연광 그대로: 왼쪽 창에서 강한 햇빛이 들어와 창과 어깨가 하얗게 날고 화면에 빛 안개가 낀다. 빛을 통제하지 않은 현장 사진처럼 보인다.
5. 일상복 · 섞인 색: 구겨진 카키 셔츠, 흰 티, 청바지, 회색 헨리넥, 나무색, 검은 컨트롤러. 정해진 팔레트가 없어 "실제 사람들" 로 읽힌다.
6. 넓고 정보가 많은 구도: 허리 위로 두 사람과 배경이 다 들어오고 비운 자리가 없다. 편집자가 어디를 잘라도 쓸 수 있는 사진 = 기사용 스톡의 성격.
7. 큰 감정: 활짝 웃는 높은 감정은 누구나 바로 읽는 일반적인 기쁨이다. 1처럼 절제된 미소는 거리감 · 고급스러움을 만든다.
8. 누구의 사진인지 알 수 없음: 브랜드 색 · 소품 · 글자 자리가 없다. 어느 매체의 어떤 기사에 넣어도 맞는 범용 스톡 공식 (소파 · 컨트롤러 · 웃는 부자) 그대로다. 처음 참고한 사진도 이 공식의 스톡 사진이었다.

### 첨부

- 참고 2 (백인 가족) → Image Prompt 칸, `--iw 1` (같은 두 사람과 자세)
- 참고 1 (세럼 컷) → Style Reference 칸, `--sw 200` (빛 · 색 · 마감만)

### 프롬프트

> 한국어 (확인용): 고급 브랜드 캠페인 사진, 아빠와 어린 아들이 어깨를 맞대고 나란히 앉아 함께 게임하는 장면, 30대 백인 남성 (밝은 피부, 짧은 밝은 갈색 머리, 옅은 수염, 크림색 니트), 6살쯤 백인 남자아이 (밝은 피부, 웨이브 진 밝은 갈색 머리, 오트밀색 니트), 둘 다 입을 다문 잔잔한 미소, 아빠는 아들을 바라보고 아이는 카메라를 부드럽게 응시, 검은 컨트롤러는 프레임 아래 가장자리에 일부만 보임, 무늬 없는 웜 베이지 스튜디오 배경, 정면의 크고 부드러운 확산광, 낮은 대비, 베이지와 크림 톤온톤, 가슴 위 클로즈업, 85mm 렌즈, 매끈하고 깨끗한 마감, 사실적인 사진 / 제외: 거실, 주방, 선반, 창, 햇빛 번짐, 글자, 로고, 워터마크

```
high end brand campaign photo, father and young son sitting close together shoulder to shoulder playing a video game, Caucasian man in his thirties with fair skin, short light brown hair and light stubble in a cream knit sweater, Caucasian boy about six years old with fair skin and wavy light brown hair in an oatmeal knit sweater, calm closed mouth smiles, the father looking at his son, the boy gazing softly into the camera, black game controllers only partly visible at the bottom edge of the frame, seamless warm beige studio backdrop, large soft diffused frontal light, low contrast, tone on tone beige and cream palette, close up from the chest up, 85mm lens, smooth clean finish, photorealistic --iw 1 --sw 200 --ar 1:1 --style raw --stylize 150 --no living room, kitchen, shelves, window, sun flare, text, logo, watermark
```

홈페이지 히어로 (글자 자리): `--ar 1:1` → `--ar 16:9`, 앞에 `two subjects on the right third, empty beige space on the left,` 를 더한다.
세럼 · 스포이트가 섞여 나오면 `--no` 에 `dropper, serum bottle` 을 더하고 `--sw 120` 으로 낮춘다.

## 무드는 캠페인 컷, 구도 · 배경은 소파 컷 (2026-12-10)

참고 1: 캠페인 무드 결과 (2:1, 웜 베이지 · 니트 · 잔잔한 미소). 참고 2: 소파 컷 (1:1, 거실 · 창 · 주방 · 선반).

### A. Editor → Retexture (권장: 2의 구도 · 배경 배치가 고정됨)

- 참고 2 를 Editor 로 열고 Retexture
- 참고 1 → Style Reference 칸 (`--sw 200`)
- 모양은 2 그대로, 빛 · 색 · 질감만 바뀐다. 셔츠 모양은 남고 색 · 재질만 니트 쪽으로 바뀔 수 있다.

> 한국어 (확인용): 고급 브랜드 캠페인 사진, 베이지색 패브릭 소파에 나란히 앉아 비디오 게임을 하는 아빠와 어린 아들, 30대 백인 남성 (밝은 피부, 짧은 밝은 갈색 머리, 옅은 수염, 크림색 니트), 6살쯤 백인 남자아이 (밝은 피부, 웨이브 진 밝은 갈색 머리, 오트밀색 니트), 둘 다 검은 컨트롤러를 들고 카메라 왼쪽 밖의 화면을 보며 따뜻하게 미소, 뒤로 부드럽게 흐려진 거실 (왼쪽에 창, 오른쪽에 흰 주방 수납장과 나무 선반), 모든 것이 웜 베이지와 크림 톤, 부드럽게 퍼지는 따뜻한 빛, 강한 햇빛 없음, 낮은 대비, 골드 앰버 색감, 얕은 피사계 심도, 사실적인 사진 / 제외: 햇빛 번짐, 글자, 로고, 워터마크

```
high end brand campaign photo, father and young son sitting side by side on a beige fabric sofa playing video games, Caucasian man in his thirties with fair skin, short light brown hair and light stubble in a cream knit sweater, Caucasian boy about six years old with fair skin and wavy light brown hair in an oatmeal knit sweater, both holding black game controllers, soft warm smiles looking toward a screen off camera to the left, softly blurred living room behind them with a window on the left and white kitchen cabinets and wooden shelves on the right, everything in warm beige and cream tones, soft diffused warm light, no harsh sunlight, low contrast, golden amber color grade, shallow depth of field, photorealistic --sw 200 --style raw --stylize 150 --no sun flare, text, logo, watermark
```

### B. Imagine (전체를 새로, 구도는 2를 따라감)

- 참고 2 → Image Prompt 칸 (`--iw 2`, 구도 · 배경)
- 참고 1 → Style Reference 칸 (`--sw 200`, 무드)
- 세럼 컷은 더 이상 넣지 않는다 (스포이트가 섞일 수 있음)

> 한국어 (확인용): A 의 문장 + 허리 위 구도, 아빠는 왼쪽 · 아이는 오른쪽

```
high end brand campaign photo, father and young son sitting side by side on a beige fabric sofa playing video games, father on the left and boy on the right, waist up framing, Caucasian man in his thirties with fair skin, short light brown hair and light stubble in a cream knit sweater, Caucasian boy about six years old with fair skin and wavy light brown hair in an oatmeal knit sweater, both holding black game controllers, soft warm smiles looking toward a screen off camera to the left, softly blurred living room behind them with a window on the left and white kitchen cabinets and wooden shelves on the right, everything in warm beige and cream tones, soft diffused warm light, no harsh sunlight, low contrast, golden amber color grade, shallow depth of field, photorealistic --iw 2 --sw 200 --ar 1:1 --style raw --stylize 150 --no sun flare, text, logo, watermark
```

조절: 배경이 1 처럼 벽만 남으면 `--sw 120`. 거실이 다시 밝고 하얘지면 `--sw 300`. 홈페이지 가로 배너가 필요하면 1:1 결과를 Editor 에서 좌우로 넓힌다 (처음부터 `--ar 2:1` 이면 구도가 2와 달라짐).
