# 착용 헤드폰을 컨셉 헤드폰으로 바꾸기 — 미드저니 V7 (2026-12-10)

참고 1: 컨셉 헤드폰 제품 컷 (리본처럼 꼬인 헤드밴드, 성운 무늬 구형 이어컵, 구리빛 발광 링, 남색 가죽 쿠션).
참고 2: 실제 브랜드 광고 컷 (플래티넘 금발 단발, 검은 랩어라운드 선글라스, 검은 재킷, 어깨 너머 왼쪽을 봄, 브랜드 로고 글자 있음).

주의: 참고 2 는 실제 브랜드 광고이고 실제 모델이다. 결과에 그 브랜드 로고를 남기지 않는다. 공개용이면 B (새 인물) 를 쓴다.

## A. Editor → Vary Region (참고 2 의 인물 · 자세 유지)

1. 참고 2 를 Editor 로 열고 헤드밴드 · 이어컵 전체를 선택
2. 로고 글자 영역도 같이 선택 (또는 따로 한 번 더)
3. 참조를 붙일 수 있으면 참고 1 → Image Prompt 칸

> 한국어 (확인용): 스튜디오 인물 클로즈업, 매끈한 플래티넘 금발 단발에 검은 랩어라운드 선글라스와 검은 재킷을 입은 여성, 뒤에서 어깨 너머 왼쪽을 바라봄, 리본처럼 꼬인 조형적인 헤드밴드의 오버이어 헤드폰을 착용, 짙은 남색 · 연기 같은 구리색 · 흰 물결과 작은 별이 섞인 성운 무늬의 광택 구형 이어컵, 이어컵을 두르는 가는 구리빛 발광 링, 매트한 미드나잇 네이비 가죽 쿠션, 어둡고 무드 있는 스튜디오 조명, 사실적인 사진 / 제외: 글자, 로고, 워터마크

```
close up studio portrait, woman with a sleek platinum blonde bob wearing black wraparound sunglasses and a black blazer, seen from behind looking left over her shoulder, wearing sculptural over ear headphones with a twisting ribbon shaped headband, glossy spherical ear cups with a marbled nebula pattern in deep navy, smoky copper and white wisps with tiny stars, a thin glowing copper light ring around each ear cup, matte midnight navy leather cushions, moody dark studio lighting, photorealistic --style raw --stylize 100 --no text, logo, watermark
```

## B. Imagine (새 인물, 공개용 권장)

- 참고 1 → Image Prompt 칸 `--iw 1.5` (제품 모양)
- 참고 2 → Style Reference 칸 `--sw 150` (빛 · 색 · 무드)

> 한국어 (확인용): A 의 문장 + 세로 3:4 구도

```
close up studio portrait, woman with a sleek platinum blonde bob wearing black wraparound sunglasses and a black blazer, seen from behind looking left over her shoulder, wearing sculptural over ear headphones with a twisting ribbon shaped headband, glossy spherical ear cups with a marbled nebula pattern in deep navy, smoky copper and white wisps with tiny stars, a thin glowing copper light ring around each ear cup, matte midnight navy leather cushions, moody dark studio lighting, photorealistic --iw 1.5 --sw 150 --ar 3:4 --style raw --stylize 100 --no text, logo, watermark
```

조절: 제품 모양이 흐려지면 `--iw 2`. 제품 컷의 회색 배경이 섞이면 `--iw 1` + `--no grey background`. 배경을 흰색으로: `moody dark studio lighting` → `soft studio lighting on a pure white background`.
제품을 똑같이 넣어야 하면 미드저니보다 포토샵 합성 (참고 1 의 제품을 잘라 크기 · 각도 맞추고 그림자 추가) 이 확실하다.

## 다른 모델 판 (결과 컷 기준, 2026-12-10)

결과 컷: 3:4, 어두운 차콜 그라데이션 배경, 뒤돌아 왼쪽 옆얼굴, 검은 랩어라운드 선글라스 · 검은 재킷, 흑백 은하 무늬 리본 헤드밴드 + 웜 화이트 발광 링.

### A. Editor → Vary Region (헤드폰 · 배경 · 자세 그대로, 사람만)

결과 컷을 Editor 로 열고 얼굴 · 머리카락 · 목만 선택 (헤드폰은 선택하지 않음). 프롬프트는 장면 전체를 새 모델로 적는다. `--ar` 은 빼도 된다 (원본 비율 고정).

### B. Imagine (전체를 새로)

- 처음 제품 컷 (컨셉 헤드폰) → Image Prompt 칸 `--iw 1.5` (제품 모양)
- 결과 컷 → Style Reference 칸 `--sw 200` (빛 · 색 · 자세 분위기)
- 결과 컷을 Image Prompt 칸에 넣지 않는다 (지금 모델 얼굴이 섞인다)

> 한국어 (확인용): 패션 캠페인 인물 사진, 매끈하고 윤기 나는 턱선 길이 흑발 단발의 20대 한국인 여성, 뒤돌아 왼쪽으로 고개를 돌린 옆모습, 검은 랩어라운드 선글라스, 검은 테일러드 재킷, 머리 위로 솟아오르는 꼬인 리본 헤드밴드의 조형적인 오버이어 헤드폰, 흰 연기 물결과 작은 별의 흑백 은하 무늬가 있는 검은 광택 이어컵과 밴드, 이어컵을 두르는 가는 웜 화이트 발광 링, 매트한 검은 가죽 쿠션, 어두운 차콜 그라데이션 스튜디오 배경, 부드럽고 무드 있는 측면 조명, 사실적인 사진 / 제외: 글자, 로고, 워터마크

```
fashion campaign portrait, Korean woman in her twenties with a sleek glossy black chin length bob, seen from behind turning her head to the left in profile, black wraparound sunglasses, black tailored blazer, wearing sculptural over ear headphones with a twisting ribbon headband rising above her head, glossy black ear cups and band with a monochrome galaxy pattern of white smoky wisps and tiny stars, a thin glowing warm white light ring around the ear cup, matte black leather cushions, dark charcoal gradient studio backdrop, soft moody side lighting, photorealistic --iw 1.5 --sw 200 --ar 3:4 --style raw --stylize 100 --no text, logo, watermark
```

### 모델 바꿔 넣기 (맨 앞 인물 부분만 교체)

| 모델 | 한국어 | 영어 |
|---|---|---|
| 한국인 여성 (기본) | 매끈한 턱선 길이 흑발 단발의 20대 한국인 여성 | Korean woman in her twenties with a sleek glossy black chin length bob |
| 흑인 여성 | 아주 짧게 자른 플래티넘 버즈컷의 20대 흑인 여성 | Black woman in her twenties with a close cropped platinum buzz cut |
| 한국인 남성 | 짧고 결이 살아 있는 흑발의 20대 한국인 남성 | Korean man in his twenties with short textured black hair |
| 빨간 머리 여성 | 뒤로 넘겨 붙인 구릿빛 빨간 머리의 20대 백인 여성 | Caucasian woman in her twenties with sleek slicked back copper red hair |

선글라스를 빼려면 `black wraparound sunglasses,` 를 지우고 `eyes closed,` 를 넣는다.

## 모델 분위기 바꾸기 (임의 판단, 2026-12-10)

지금 컷의 분위기: 뒤돌아선 자세 · 선글라스로 눈을 가림 · 검은 재킷 · 차콜 배경 = 차갑고 거리를 두는 "갑옷" 같은 인상.
제품은 은하 무늬 · 발광 링 = "소리 속 우주". 분위기를 바꿀 때 헤드폰 묘사는 그대로 둔다.

첨부: 제품 컷 → Image Prompt `--iw 1.5`. 결과 컷은 Style Reference 에 넣지 않는다 (차가운 분위기가 되돌아옴). 제품 질감만 맞추고 싶으면 `--sw 80` 정도로 약하게.

### 1안 (권장) 고요한 몰입 — 눈을 감고 소리에 잠긴 얼굴

이유: 헤드폰은 듣는 제품이다. 감은 눈 · 살짝 든 턱 = 소리에 빠진 순간. 은하 무늬가 "머릿속 우주" 로 읽힌다. 차가움 → 평온.

> 한국어 (확인용): 패션 캠페인 인물 사진, 부드럽게 풀어 내린 흑발 단발의 20대 한국인 여성, 정면에서 살짝 비낀 각도, 눈을 감고 턱을 조금 든 평온한 표정, 살짝 벌어진 입술, 맑고 촉촉한 피부와 옅은 메이크업, 아이보리 하이넥 니트, (헤드폰 묘사), 은은한 별빛 안개가 낀 깊은 남색 배경, 위에서 내려오는 부드러운 빛, 사실적인 사진 / 제외: 선글라스, 글자, 로고, 워터마크

```
fashion campaign portrait, Korean woman in her twenties with a soft loose black bob, slightly angled front view, eyes closed and chin slightly raised in a serene expression, lips gently parted, dewy skin with minimal makeup, ivory high neck knit top, wearing sculptural over ear headphones with a twisting ribbon headband rising above her head, glossy black ear cups and band with a monochrome galaxy pattern of white smoky wisps and tiny stars, a thin glowing warm white light ring around the ear cup, matte black leather cushions, deep navy backdrop with a faint starry haze, soft light falling from above, photorealistic --iw 1.5 --ar 3:4 --style raw --stylize 150 --no sunglasses, text, logo, watermark
```

### 2안 경쾌한 움직임 — 웃으며 돌아보는 순간

이유: 제품을 일상 · 젊음 쪽으로. 머리카락이 날리는 움직임이 리본 헤드밴드의 곡선과 겹친다.

> 한국어 (확인용): 패션 캠페인 인물 사진, 바람에 날리는 흑발 단발의 20대 한국인 여성, 어깨 너머로 돌아보며 옅게 웃음, 카메라를 바라봄, 오버사이즈 흰 셔츠, (헤드폰 묘사), 밝은 연회색 스튜디오 배경, 부드럽고 밝은 빛, 살짝 움직임이 있는 순간, 사실적인 사진 / 제외: 선글라스, 글자, 로고, 워터마크

```
fashion campaign portrait, Korean woman in her twenties with a black bob blowing in the wind, glancing back over her shoulder with a light smile, looking into the camera, oversized white shirt, wearing sculptural over ear headphones with a twisting ribbon headband rising above her head, glossy black ear cups and band with a monochrome galaxy pattern of white smoky wisps and tiny stars, a thin glowing warm white light ring around the ear cup, matte black leather cushions, bright light grey studio backdrop, soft bright light, a moment of gentle motion, photorealistic --iw 1.5 --ar 3:4 --style raw --stylize 150 --no sunglasses, text, logo, watermark
```

### 3안 강렬한 정면 — 카메라를 똑바로 보는 아방가르드

이유: 눈을 가리던 선글라스를 벗기고 정면 응시로 긴장감을. 은색 메이크업 · 금속 상의가 발광 링과 이어진다.

> 한국어 (확인용): 하이패션 캠페인 인물 사진, 젖은 듯 뒤로 넘긴 흑발의 20대 한국인 여성, 카메라를 정면으로 똑바로 응시, 무표정, 날카로운 은색 그래픽 아이라이너, 은색 금속 질감의 하이넥 상의, (헤드폰 묘사), 새까만 배경, 강한 림 라이트, 높은 대비, 사실적인 사진 / 제외: 선글라스, 글자, 로고, 워터마크

```
high fashion campaign portrait, Korean woman in her twenties with wet look slicked back black hair, staring straight into the camera, neutral expression, sharp silver graphic eyeliner, metallic silver high neck top, wearing sculptural over ear headphones with a twisting ribbon headband rising above her head, glossy black ear cups and band with a monochrome galaxy pattern of white smoky wisps and tiny stars, a thin glowing warm white light ring around the ear cup, matte black leather cushions, pitch black backdrop, strong rim light, high contrast, photorealistic --iw 1.5 --ar 3:4 --style raw --stylize 150 --no sunglasses, text, logo, watermark
```

## 헤드밴드가 깨지는 문제 수정 (2026-12-10)

결과 8장: 헤드밴드가 리본 · 비닐 조각처럼 머리 위로 날리고, 연기 덩어리가 붙고, 몇 장은 헤드폰이 목에 걸림. `--iw` 는 오류로 적용되지 않음.

원인 (프롬프트 문구 → 결과):
- `twisting ribbon headband rising above her head` → 말 그대로 "리본이 머리 위로 솟음". 8장 모두 띠가 위로 날림.
- `white smoky wisps` → 무늬가 아니라 실제 연기 · 구름 덩어리로 그려짐 (밴드 위 · 머리 옆).
- `wet look` 머리 → 젖은 머리카락 가닥과 밴드가 섞임.
- 이어컵 위치를 안 적음 → 목에 걸린 헤드폰 (위 왼쪽 · 아래 왼쪽).
- `--iw` 미적용 = 제품 이미지가 반영되지 않음 → 미드저니는 글만으로 모양을 추측.

`--iw` 는 Image Prompt 칸에 이미지가 있을 때만 쓰는 값이다. 칸이 비어 있으면 오류가 나므로 뺀다. 아래는 글만으로 모양을 고정하는 판이다.

### 헤드폰 묘사 블록 (1 · 2 · 3안 공통으로 교체)

> 한국어 (확인용): 귀에 착용한 오버이어 헤드폰, 한쪽 귀에서 다른 쪽 귀까지 정수리 위를 매끈하게 넘어가는 끊김 없는 하나의 단단한 헤드밴드, 표면에 은은한 회색 대리석 무늬가 인쇄된 검은 광택 마감, 귀를 덮는 둥근 검은 광택 이어컵 두 개, 각 이어컵에 가는 웜 화이트 발광 링, 매트한 검은 가죽 쿠션, 헤드폰 전체가 깔끔한 좌우 대칭의 한 제품

```
wearing over ear headphones on her ears, one solid continuous headband arching smoothly over the top of her head from ear to ear, a single rigid band with a glossy black finish and a subtle grey marble pattern printed on its surface, two round glossy black ear cups covering her ears, each ear cup with a thin glowing warm white light ring, matte black leather cushions, the whole headphone is one clean symmetrical product
```

### 3안 수정판 (강렬한 정면)

> 한국어 (확인용): 하이패션 캠페인 인물 사진, 깔끔하게 뒤로 넘긴 흑발의 20대 한국인 여성, 카메라를 정면으로 응시, 무표정, 날카로운 은색 그래픽 아이라이너, 은색 금속 질감 하이넥 상의, (헤드폰 묘사 블록), 머리 위 여백까지 헤드밴드 전체가 프레임 안에 보임, 새까만 배경, 강한 림 라이트, 높은 대비, 사실적인 사진 / 제외: 리본, 날리는 띠, 테이프 조각, 찢어진 비닐, 연기, 스카프, 목에 건 헤드폰, 끊어진 헤드밴드, 선글라스, 글자, 로고, 워터마크

```
high fashion campaign portrait, Korean woman in her twenties with neat slicked back black hair, staring straight into the camera, neutral expression, sharp silver graphic eyeliner, metallic silver high neck top, wearing over ear headphones on her ears, one solid continuous headband arching smoothly over the top of her head from ear to ear, a single rigid band with a glossy black finish and a subtle grey marble pattern printed on its surface, two round glossy black ear cups covering her ears, each ear cup with a thin glowing warm white light ring, matte black leather cushions, the whole headphone is one clean symmetrical product, the entire headband visible within the frame with space above her head, pitch black backdrop, strong rim light, high contrast, photorealistic --ar 3:4 --style raw --stylize 100 --no ribbon, floating strips, loose tape, torn plastic, smoke, scarf, headphones around neck, broken headband, sunglasses, text, logo, watermark
```

### 이미 나온 결과를 살리는 법

얼굴 · 이어컵이 좋은 한 장 (예: 위 줄 2번째, 아래 줄 2번째) → Editor → Vary Region 으로 머리 위 띠 부분만 선택 → 위 프롬프트 그대로. 띠만 다시 그려진다.
꼬인 리본 모양은 단단한 밴드가 먼저 나온 뒤 Vary Region 으로 `a single gentle S curve on one side of the headband` 를 더해 한 단계씩.

## 제품 컷 한 장만 첨부하는 판 (2026-12-10)

첨부: 컨셉 헤드폰 제품 컷 (구리빛 링 · 남색 성운 판) → Image Prompt 칸 하나만. Style Reference · 다른 칸은 비운다.
`--iw` 는 쓰지 않는다 (Image Prompt 칸에 이미지가 있으면 기본 가중치 1 이 자동 적용). 업로드한 이미지가 Image Prompt 칸 (스타일 참조 칸이 아님) 에 들어갔는지 확인.

> 한국어 (확인용): 하이패션 캠페인 인물 사진, 깔끔하게 뒤로 넘긴 흑발의 20대 한국인 여성, 카메라를 정면으로 응시, 무표정, 날카로운 은색 그래픽 아이라이너, 은색 금속 질감 하이넥 상의, 귀에 착용한 조형적인 오버이어 헤드폰, 한쪽 귀에서 다른 쪽 귀까지 정수리 위를 넘어가는 끊김 없는 하나의 단단한 헤드밴드, 안쪽은 매트한 미드나잇 네이비 쿠션 아치 · 바깥쪽은 짙은 남색과 연기 같은 구리색 성운 무늬가 표면에 인쇄된 광택 밴드, 같은 성운 무늬의 둥근 광택 이어컵, 각 이어컵을 두르는 가는 구리빛 발광 링, 매트한 남색 가죽 쿠션, 헤드폰 전체가 하나의 단단한 제품, 머리 위 여백까지 헤드밴드 전체가 프레임 안에 보임, 새까만 배경, 강한 림 라이트, 높은 대비, 사실적인 사진 / 제외: 리본, 날리는 띠, 찢어진 비닐, 연기, 스카프, 목에 건 헤드폰, 끊어진 헤드밴드, 회색 배경, 선글라스, 글자, 로고, 워터마크

```
high fashion campaign portrait, Korean woman in her twenties with neat slicked back black hair, staring straight into the camera, neutral expression, sharp silver graphic eyeliner, metallic silver high neck top, wearing sculptural over ear headphones on her ears, one solid continuous headband arching over the top of her head from ear to ear, an inner matte midnight navy padded arch and an outer glossy band with a deep navy and smoky copper nebula pattern printed on its surface, round glossy ear cups with the same nebula pattern, a thin glowing copper light ring around each ear cup, matte navy leather cushions, the whole headphone is one solid product, the entire headband visible within the frame with space above her head, pitch black backdrop, strong rim light, high contrast, photorealistic --ar 3:4 --style raw --stylize 100 --no ribbon, floating strips, torn plastic, smoke, scarf, headphones around neck, broken headband, grey background, sunglasses, text, logo, watermark
```

조절: 사람 없이 헤드폰만 나오면 맨 앞에 `close up portrait of a woman,` 을 더한다. 회색 배경이 남으면 `pitch black backdrop` 을 문장 앞쪽 (인물 묘사 바로 뒤) 으로 옮긴다.

## 마음에 든 결과 (주근깨 · 젖은 머리 · 은색 홀터넥) 고치기 (2026-12-10)

그 컷의 실제 설정: `--chaos 10 --weird 13 --stylize 150`. chaos · weird 는 형태를 무작위로 흔든다 → 헤드밴드가 더 쉽게 깨진다. 이번엔 둘 다 뺀다.
새로 생성하면 얼굴이 바뀌므로 이 이미지를 Editor 에서 고친다.

### 1단계: 줌아웃 (상반신까지)

Editor 에서 이 이미지를 열고 캔버스를 넓힌다 (이미지를 작게 줄여 둘레를 비우거나 Zoom Out 2x). 비율 3:4 유지. 프롬프트는 장면 전체:

> 한국어 (확인용): 하이패션 캠페인 사진, 허리 위 상반신 미디엄 숏, 젖은 듯 뒤로 넘겨 어깨 아래로 흘러내리는 흑발의 20대 한국인 여성, 주근깨, 카메라 정면 응시, 무표정, 날카로운 은색 그래픽 아이라이너, 맨 어깨와 팔이 드러나는 은색 금속 질감 홀터넥 하이넥 상의, 귀에 착용한 오버이어 헤드폰, 정수리 위를 귀에서 귀까지 넘어가는 끊김 없는 하나의 단단한 검은 광택 헤드밴드, 둥근 검은 광택 이어컵에 가는 웜 화이트 발광 링, 매트한 검은 가죽 쿠션, 머리 위 여백, 새까만 배경, 강한 림 라이트, 높은 대비, 사실적인 사진 / 제외: 리본, 날리는 띠, 찢어진 비닐, 연기, 끊어진 헤드밴드, 선글라스, 글자, 로고, 워터마크

```
high fashion campaign photo, medium shot from the waist up, Korean woman in her twenties with wet look black hair slicked back and falling past her shoulders, freckles, staring straight into the camera, neutral expression, sharp silver graphic eyeliner, metallic silver halter high neck top with bare shoulders and arms, wearing over ear headphones on her ears, one solid continuous glossy black headband arching smoothly over the top of her head from ear to ear, round glossy black ear cups with a thin glowing warm white light ring, matte black leather cushions, space above her head, pitch black backdrop, strong rim light, high contrast, photorealistic --ar 3:4 --style raw --stylize 100 --no ribbon, floating strips, torn plastic, smoke, broken headband, sunglasses, text, logo, watermark
```

### 2단계: 헤드밴드만 다시 (Vary Region)

줌아웃한 결과를 Editor 로 열고 정수리 위의 깨진 띠 부분만 선택 (이어컵 · 얼굴은 선택하지 않음). 위와 같은 프롬프트를 그대로 넣는다.
한 번에 하려면: Editor 에서 캔버스를 넓히면서 깨진 띠를 지우개로 지우고 같은 프롬프트로 한 번에 제출.

조절: 밴드가 또 깨지면 `--stylize 50`. 밴드가 너무 단순하면 그 뒤 Vary Region 으로 `subtle grey marble pattern printed on the headband surface` 를 더한다.
