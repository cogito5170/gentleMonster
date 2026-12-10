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
