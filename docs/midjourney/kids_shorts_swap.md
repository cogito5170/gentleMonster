# 아이 둘의 반바지를 제품 반바지로 바꾸기 (미드저니 V7 Editor, 2026-12-17)

1번: 공원 아스팔트 길, 해 질 녘, 기린 프린트 티셔츠 · 회색 스웨트 반바지를 입은 남자아이 (왼쪽) · 여자아이 (오른쪽), 16:9 가로.
2번: 제품 컷 — 남색 반바지 (누끼).
3번: 1차 결과 — 포켓이 입체 카고 포켓 (주머니 몸통 + 덮개 + 단추) 으로 생성되고, 색이 검정에 가까운 어두운 남색.

## 제품에서 확인한 디테일 (2번)

- 색: 남색. 제품 컷 원단 표본 RGB 약 (17, 33, 60) ≈ #11213C, 밝은 면 (26, 41, 70). 3번 결과는 약 (10, 26, 41) — 더 어둡고 초록 · 검정 쪽.
- 허리: 전체 고무 밴드, 가운데 은색 금속 스냅 단추 하나, 끈 없음.
- 앞: 가짜 지퍼 덮개 스티치 (같은 색 실).
- 옆 위: 사선 슬래시 포켓 입구.
- 옆 허벅지: 납작한 직사각형 덮개만 박음질되어 있음. 덮개 아래 주머니 몸통이 없고, 단추도 없다.
- 원단: 매끈한 무광 직물 (트윌), 통이 넓고 곧은 다리, 무릎 바로 위 길이.

## 왜 3번처럼 나왔나

- "flap" · "pocket" 을 쓰면 미드저니는 카고 바지의 입체 주머니를 떠올린다 → 주머니 몸통 · 단추가 함께 생긴다. 덮개가 "몸통 없이 납작하게 붙어 있다" 를 글로 막아야 한다.
- 색을 "navy" 만 쓰면 해 질 녘 그늘 속에서 검정에 가깝게 눌린다 → "검정 아님, 푸른 기가 있는 남색" 을 적는다.

## 첨부

- 1번 → Editor 로 연다 (고칠 바탕).
- 2번 → Image Prompt 칸 (Editor 에서 참조 이미지를 붙일 수 있을 때). `--iw` 는 쓰지 않는다 (앞서 오류).

## 순서

1. 1번을 Editor 로 열고 한 아이씩 Vary Region. 반바지만 (허리 밴드 ~ 밑단) 선택. 티셔츠 밑단 · 손 · 다리는 선택하지 않는다. 여자아이는 주머니에 넣은 손 주변까지 살짝 포함.
2. 아래 프롬프트를 그대로 넣고 제출. 4장 중 포켓이 납작한 것을 고른다.
3. 고른 결과를 다시 Editor 로 열고 다른 아이도 같은 방법으로.

## 프롬프트

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 왼쪽은 남자아이 · 오른쪽은 여자아이, 둘 다 베이지색 기린 프린트 티셔츠 · 흰 양말 · 운동화, 둘 다 같은 남색 무릎 위 길이 반바지, 매끈한 무광 트윌 직물, 푸른 기가 도는 짙은 남색 (검정 아님), 허리 전체 고무 밴드에 가운데 은색 금속 스냅 단추 하나, 같은 색 실로 박은 가짜 지퍼 덮개 스티치, 사선 옆 주머니 입구, 다리 양옆에 주머니 몸통 없이 원단에 바로 박음질된 납작한 직사각형 덮개 하나씩 (단추 없음, 다리에 평평하게 붙음), 넓고 곧은 다리, 여자아이는 한 손을 사선 옆 주머니에 넣음, 부드럽고 따뜻한 햇빛, 사실적인 사진 / 제외: 카고 주머니, 덧댄 주머니, 입체 주머니, 덮개 단추, 허리 끈, 검은 반바지, 데님, 스웨트 반바지

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, a boy on the left and a girl on the right, both in beige giraffe print t shirts, white socks and sneakers, both wearing the same navy blue shorts that end just above the knee, smooth matte woven twill fabric, deep navy blue with a clear blue tone, not black, a full elastic waistband with a single silver metal snap button at the center, a faux fly with tonal topstitching, slanted side slash pockets at the hips, on the side of each leg a single flat rectangular flap stitched directly onto the fabric with no pocket bag underneath and no button, the flap lies completely flat against the leg, straight wide legs, the girl has one hand tucked into the slanted side pocket, soft warm sunlight, photorealistic --style raw --stylize 50 --no cargo pocket, patch pocket, bellows pocket, button on flap, drawstring, black shorts, denim, sweat shorts
```

## 조절

- 포켓이 또 입체로 나오면: `on the side of each leg ... flat against the leg` 를 지우고 `a thin flat tab sewn on each side seam at mid thigh` 로 바꾼다 (flap 이라는 말 자체를 뺀다). 그래도 나오면 덮개를 아예 빼고 생성한 뒤 Vary Region 으로 덮개 부분만 작게 다시.
- 색이 여전히 검게 나오면: `deep navy blue` → `true navy blue, medium dark`. 또는 결과에서 포토샵으로 반바지만 선택해 밝기 · 색을 #11213C 쪽으로 맞춘다 (색 보정은 미드저니보다 확실).
- 제품 디테일을 똑같이 보여야 하는 상세 페이지 · 광고라면: 미드저니는 비슷하게만 그린다. 2번 누끼를 각 아이 다리에 맞춰 포토샵에서 합성 (워프 · 그림자 · 햇빛 톤 맞춤) 하는 편이 확실하다.
