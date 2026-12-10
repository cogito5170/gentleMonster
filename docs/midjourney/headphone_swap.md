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
