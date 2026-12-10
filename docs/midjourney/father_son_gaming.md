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
