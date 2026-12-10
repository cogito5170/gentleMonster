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
