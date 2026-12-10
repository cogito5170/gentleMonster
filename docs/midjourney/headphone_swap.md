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
