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

## 2차: 완성 컷의 반바지 재질만 면으로 (2026-12-17)

완성 컷: 납작한 덮개 · 고무 밴드 · 스냅 단추 · 길이는 맞음. 재질이 스쿠버 · 네오프렌처럼 두껍고 매끈한 판 같음 (주름 없음, 모서리가 각짐). 색은 제품보다 약간 밝고 회색 기.

### 추천: 완성 컷을 바탕으로 수정

- 모양 (포켓 · 허리 · 길이) 은 이미 맞았다. 처음 (1 + 2번) 부터 다시 하면 카고 포켓 · 색 문제를 다시 넘어야 한다.
- 바꿀 것은 원단 표면 하나 → 범위를 반바지로 좁혀 Vary Region 이 가장 작은 변경.
- Retexture 는 이미지 전체 질감을 바꾼다 (아이 얼굴 · 티셔츠까지) → 쓰지 않는다.

### 첨부 · 순서

1. 완성 컷을 Editor 로 연다.
2. 두 아이의 반바지를 함께 선택 (두 벌의 재질이 같게 나오도록). 티셔츠 밑단 · 손 · 다리는 선택하지 않는다.
3. Editor 에서 참조를 붙일 수 있으면 2번 제품 컷 → Image Prompt 칸. 1번은 필요 없다. `--iw` 는 쓰지 않는다.
4. 4장 중 포켓이 납작하게 유지된 것을 고른다. 한 아이만 깨지면 그 아이만 다시.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 둘 다 베이지색 기린 프린트 티셔츠, 둘 다 같은 짙은 남색 면 반바지, 부드러운 면 트윌 원단에 가는 사선 결이 보임, 무광, 허리 · 가랑이 · 다리 옆에 자연스러운 잔주름, 몸을 따라 부드럽게 접히고 늘어짐, 얇고 가벼운 원단 (두껍거나 빳빳하지 않음), 허리 전체 고무 밴드가 살짝 주름지며 모임, 가운데 은색 금속 스냅 단추 하나, 다리 양옆에 주머니 몸통 없이 박음질된 납작한 직사각형 덮개 (단추 없음), 여자아이는 한 손을 옆 주머니에 넣음, 따뜻한 햇빛, 사실적인 사진 / 제외: 네오프렌, 스쿠버 원단, 합성 광택, 빳빳한 원단, 매끈한 판, 카고 주머니, 덧댄 주머니, 덮개 단추, 허리 끈, 검은 반바지, 데님

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, both in beige giraffe print t shirts, both wearing the same deep navy blue cotton shorts, soft cotton twill fabric with a visible fine diagonal weave, matte surface, natural small wrinkles at the waist, crotch and sides of the legs, the fabric folds and drapes softly with the body, lightweight and not stiff, a full elastic waistband gathered with soft ripples, a single silver metal snap button at the center, on the side of each leg a flat rectangular flap stitched directly onto the fabric with no pocket bag and no button, the girl has one hand tucked into the side pocket, warm sunlight, photorealistic --style raw --stylize 50 --no neoprene, scuba fabric, synthetic sheen, stiff fabric, smooth plastic surface, cargo pocket, patch pocket, button on flap, drawstring, black shorts, denim
```

### 조절

- 주름이 과하면 (구겨진 느낌): `natural small wrinkles` → `a few soft creases`.
- 결이 안 보이면: `visible fine diagonal weave` 앞에 `close woven brushed cotton,` 을 더한다.
- 포켓이 다시 입체로 나오면: 선택 범위를 덮개 아래까지 넓히지 말고, 허리 밴드 ~ 밑단 안쪽만 선택.
- 미드저니로 안 되면 (확실한 방법): 포토샵에서 반바지만 선택 → 면 트윌 질감 이미지를 Overlay 15~25% 로 얹고, Burn/Dodge 로 허리 · 가랑이 주름 그림자를 그린다. 모양 · 색은 그대로 두고 재질만 바뀐다.

## 3차: 티셔츠 빼 입기 · 포켓 0.9배 · 단추 0.85배 · 남자아이 단추 (2026-12-17)

현재 컷: 두 아이 모두 티셔츠를 넣어 입음, 면 반바지 재질 · 납작한 덮개는 맞음. 여자아이 단추가 큼, 남자아이 단추 없음.

### 먼저 알아둘 것

- 빼 입으면 티셔츠 밑단이 허리 밴드를 덮어 단추가 가려진다 → 티셔츠를 짧고 박시하게, 밑단이 허리 밴드 윗선에 걸쳐 단추가 살짝 보이게 적는다.
- 미드저니는 0.9배 · 0.85배 같은 비율을 이해하지 못한다 ("small", "slightly smaller" 정도만). 정확한 비율이 필요하면 크기 조절은 포토샵이 확실하다.

### 추천 순서

| 단계 | 할 것 | 도구 |
|---|---|---|
| 1 | 티셔츠 빼 입기 + 남자아이 단추 + 여자아이 단추 작게 (같은 허리 영역) | 미드저니 Vary Region |
| 2 | 포켓 덮개 작게 | 미드저니 Vary Region, 또는 포토샵 90% |
| (대안) | 단추 85% · 덮개 90% 정확히 | 포토샵 Ctrl+T, 남은 틈은 Content-Aware Fill |

### 1단계: 티셔츠 빼 입기 + 단추 (Vary Region)

선택: 두 아이의 티셔츠 아랫부분 (배 아래) ~ 허리 밴드. 얼굴 · 팔은 선택하지 않는다. 여자아이 손이 걸치면 손 가장자리까지만.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 둘 다 베이지색 기린 프린트 티셔츠를 바지 밖으로 빼 입음, 티셔츠 밑단이 반바지 위에 느슨하고 고르게 내려옴, 짧고 박시한 핏이라 밑단이 허리 밴드 윗선에서 끝남, 둘 다 짙은 남색 면 트윌 반바지 (고무 밴드 허리), 남자아이 반바지 허리 가운데에 작은 은색 금속 스냅 단추, 여자아이 반바지에도 같은 작은 은색 스냅 단추, 단추는 작고 티셔츠 밑단 아래로 살짝 보임, 여자아이는 한 손을 옆 주머니에 넣음, 따뜻한 햇빛, 사실적인 사진 / 제외: 넣어 입은 티셔츠, 큰 단추, 단추 없음, 카고 주머니, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, both wearing beige giraffe print t shirts worn untucked, the t shirt hem hangs loosely and evenly over the top of the shorts, short boxy fit with the hem ending right at the top of the waistband, both wearing deep navy cotton twill shorts with an elastic waistband, the boy's shorts have a small silver metal snap button at the center of the waistband, the girl's shorts have the same small silver snap button, the buttons are small and just visible below the t shirt hem, the girl has one hand tucked into the side pocket, warm sunlight, photorealistic --style raw --stylize 50 --no tucked in shirt, large button, missing button, cargo pocket, watermark
```

(`--no` 에 `text` 는 넣지 않는다. 티셔츠 기린 프린트의 글자까지 지워질 수 있다.)

### 2단계: 포켓 덮개 작게 (Vary Region)

선택: 두 아이 다리 옆의 덮개만 (덮개보다 조금 넓게).

> 한국어 (확인용): 해 질 녘 공원에 서 있는 어린 한국인 아이 둘, 베이지 기린 티셔츠를 빼 입음, 짙은 남색 면 트윌 반바지, 다리 양옆에 주머니 몸통 없이 박음질된 작고 납작한 직사각형 덮개 (단추 없음), 덮개는 아담하고 조금 더 좁고 짧음, 원단과 같은 색 스티치, 따뜻한 햇빛, 사실적인 사진 / 제외: 큰 덮개, 카고 주머니, 덧댄 주머니, 덮개 단추, 워터마크

```
photo of two young Korean children standing in a park at golden hour, beige giraffe print t shirts worn untucked, deep navy cotton twill shorts, on the side of each leg a small flat rectangular flap stitched directly onto the fabric with no pocket bag and no button, the flap is compact, slightly narrower and shorter, tonal stitching, warm sunlight, photorealistic --style raw --stylize 50 --no large flap, cargo pocket, patch pocket, button on flap, watermark
```

### 포토샵으로 정확히 (대안)

1. 덮개: 올가미로 덮개 선택 → 새 레이어로 복사 (Ctrl+J) → Ctrl+T 에서 W · H 90% → 원래 덮개 자리는 Content-Aware Fill 로 원단처럼 채운다.
2. 여자아이 단추: 같은 방법으로 85%.
3. 남자아이 단추: 여자아이 단추 레이어를 복제해 남자아이 허리 가운데로 옮기고, 햇빛 방향에 맞게 밝기만 조정.

## 4차: 티셔츠 빼 입기만 다시 (2026-12-17)

3차 결과: 티셔츠가 여전히 넣어 입은 상태.

### 안 바뀐 이유

- 프롬프트가 서로 부딪혔다: "빼 입음" 과 함께 "밑단이 허리 밴드 윗선에서 끝남 · 단추가 밑단 아래로 보임" 을 적었다 → 허리 밴드가 다 보이는 그림 = 넣어 입은 모습과 같다.
- 선택 범위가 티셔츠 안쪽뿐이면, 밑단이 내려올 자리 (반바지 윗부분) 를 미드저니가 그릴 수 없다.

### 이번에 바꾼 것

- 단추 · 허리 밴드 노출 요구를 뺀다. 빼 입으면 허리 밴드와 단추는 가려지는 것이 맞다.
- 밑단 길이를 "엉덩이 높이, 허리 밴드를 완전히 덮음" 으로 적는다.
- `--no` 에 넣어 입기 · 반만 넣기 · 보이는 허리 밴드를 넣는다.

### 순서

1. 현재 컷을 Editor 로 연다. 한 아이씩 한다.
2. Vary Region 선택: 가슴 아래 ~ 반바지 위쪽 1/3 (허리 밴드 전체 + 밑단이 내려올 자리). 얼굴 · 다리는 선택하지 않는다. 여자아이는 주머니에 넣은 손목까지 포함.
3. 그래도 넣어 입은 채로 나오면: 지우개 (Erase) 로 허리 밴드 부분을 지운 뒤 같은 프롬프트로 제출 → 그 자리를 새로 그릴 수밖에 없다.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 둘 다 베이지색 기린 프린트 반팔 티셔츠를 바지 밖으로 빼 입음 (넣어 입지 않음), 엉덩이 높이까지 오는 보통 길이의 편한 핏, 티셔츠 밑단이 곧고 느슨하게 내려와 반바지 허리 밴드를 완전히 덮음, 원단이 자연스럽게 늘어짐, 아래로 짙은 남색 면 반바지가 보임, 여자아이는 한 손을 옆 주머니에 넣고 티셔츠 밑단이 손목 위로 살짝 덮임, 따뜻한 햇빛, 사실적인 사진 / 제외: 넣어 입은 티셔츠, 반만 넣어 입기, 보이는 허리 밴드, 벨트, 크롭 티셔츠, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, both wearing beige giraffe print short sleeve t shirts worn untucked and hanging outside the shorts, regular hip length relaxed fit, the straight t shirt hem falls loosely over the shorts and fully covers the waistband, the fabric hangs naturally, deep navy cotton shorts visible below the hem, the girl has one hand tucked into the side pocket with the t shirt hem resting lightly over her wrist, warm sunlight, photorealistic --style raw --stylize 50 --no tucked in shirt, half tuck, front tuck, visible waistband, belt, cropped t shirt, watermark
```

`--no` 에 `text` 는 넣지 않는다 (기린 프린트 글자 보호).

## 5차: 여자아이 반바지를 남자아이와 같게, 무릎이 가려지게 (2026-12-17)

조건: 얼굴 · 상의 · 하의 스타일 그대로 (티셔츠는 넣어 입은 지금 상태 유지). 여자아이 반바지만 남자아이와 같은 길이 · 통 · 덮개 크기로, 무릎이 보이지 않게.

현재: 여자아이 반바지가 더 짧고 (무릎이 다 보임) 통이 넓고 덮개가 크다. 남자아이 반바지는 무릎 바로 위까지.

### 방법: Editor → Vary Region, 여자아이 반바지만

- 선택: 여자아이 허리 밴드 바로 아래 ~ 무릎 아래 (밑단이 내려올 자리 포함). 허리 밴드 · 단추 · 주머니에 넣은 손 · 티셔츠 · 얼굴은 선택하지 않는다 → 그대로 남는다.
- 남자아이 무릎도 보인다면 같은 프롬프트로 남자아이 밑단 주변만 한 번 더.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 왼쪽 남자아이 · 오른쪽 여자아이, 둘 다 베이지색 기린 프린트 티셔츠를 짙은 남색 면 트윌 반바지에 넣어 입음, 두 반바지는 같은 디자인 · 같은 길이, 밑단이 무릎 바로 아래까지 내려와 무릎이 완전히 가려지는 무릎 길이, 곧고 편한 통, 다리 옆에 주머니 몸통 · 단추 없이 박음질된 작고 납작한 직사각형 덮개, 여자아이는 한 손을 옆 주머니에 넣음, 흰 양말과 운동화, 따뜻한 햇빛, 사실적인 사진 / 제외: 보이는 무릎, 짧은 반바지, 넓게 퍼지는 통, 큰 덮개, 카고 주머니, 덮개 단추, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, a boy on the left and a girl on the right, both in beige giraffe print t shirts tucked into deep navy cotton twill shorts, both shorts are the same design and the same length, knee length shorts with the hem falling just below the knee so the knees are fully covered, straight relaxed legs, a small flat rectangular flap stitched on the side of each leg with no pocket bag and no button, the girl has one hand tucked into the side pocket, white socks and sneakers, warm sunlight, photorealistic --style raw --stylize 50 --no visible knees, short shorts, wide flared shorts, large flap, cargo pocket, button on flap, watermark
```

조절: 밑단이 무릎 위에서 멈추면 선택 범위를 무릎 아래 종아리 위쪽까지 넓힌다 (빈자리가 있어야 길게 그린다). 너무 길어 7부처럼 되면 `just below the knee` → `right at the knee`.

## 6차: 여자아이 티셔츠 목둘레만 덜 파이게 (2026-12-17)

현재: 여자아이 티셔츠 목둘레가 남자아이보다 넓고 깊게 파여 목 · 쇄골이 많이 보임. 나머지는 그대로 둔다.

### 방법: Editor → Vary Region, 여자아이 목둘레만

- 선택: 여자아이 목 아래쪽 ~ 가슴 윗부분 (지금 목둘레 선을 감싸고, 새 깃이 올라올 목 아래쪽 조금 포함). 턱 · 얼굴 · 머리카락 · 어깨선 · 기린 프린트는 선택하지 않는다 → 그대로 남는다.
- 선택이 작을수록 다른 부분이 덜 바뀐다.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 둘 다 베이지색 기린 프린트 반팔 티셔츠, 여자아이 티셔츠는 남자아이와 같은 기본 라운드넥, 목둘레가 목 아래쪽에 가깝게 높이 붙어 목이 덜 드러남, 좁은 같은 색 시보리 깃, 쇄골이 보이지 않음, 짙은 남색 면 반바지, 따뜻한 햇빛, 사실적인 사진 / 제외: 깊게 파인 목, 넓은 목둘레, 보트넥, 브이넥, 드러난 쇄골, 오프숄더, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, both in beige giraffe print short sleeve t shirts, the girl's t shirt has the same classic crew neck as the boy's, a high neckline sitting close to the base of her neck so less of the neck shows, a narrow ribbed collar band in a matching tone, collarbones not visible, deep navy cotton shorts, warm sunlight, photorealistic --style raw --stylize 50 --no scoop neck, wide neckline, boat neck, v neck, exposed collarbone, off shoulder, watermark
```

조절: 깃이 너무 올라와 목폴라처럼 되면 `a high neckline sitting close to the base of her neck` → `a regular crew neckline`. 목둘레가 그대로면 선택 범위를 목 아래쪽으로 조금 더 넓힌다.

## 7차: 두 아이 반바지 포켓 덮개만 작게 (2026-12-17)

현재: 덮개가 넓고 두꺼워 카고 주머니처럼 보임 (특히 여자아이 오른쪽 다리). 나머지는 그대로.

### 방법 A: Editor → Vary Region (덮개만)

- 선택: 네 개의 덮개를 한 번에 (두 아이 · 양쪽 다리). 덮개보다 조금 넓게 원단까지 포함해야 줄어든 자리를 원단으로 채운다.
- 선택하지 않음: 손 · 팔 (남자아이 덮개는 손 바로 옆), 허리 밴드, 밑단, 티셔츠.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 베이지 기린 프린트 티셔츠를 짙은 남색 면 트윌 반바지에 넣어 입음, 다리 옆 허벅지 중간에 작고 좁은 납작한 직사각형 덮개, 카고 주머니보다 훨씬 작음, 다리에 평평하게 붙어 있음, 주머니 몸통 없음, 단추 없음, 같은 색 스티치, 따뜻한 햇빛, 사실적인 사진 / 제외: 큰 덮개, 넓은 덮개, 카고 주머니, 덧댄 주머니, 입체 주머니, 덮개 단추, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, beige giraffe print t shirts tucked into deep navy cotton twill shorts, on the side of each leg at mid thigh a small narrow flat rectangular flap, much smaller than a cargo pocket, lying flat against the leg, no pocket bag, no button, tonal stitching, warm sunlight, photorealistic --style raw --stylize 50 --no large flap, wide flap, cargo pocket, patch pocket, bellows pocket, button on flap, watermark
```

### 방법 B: 포토샵 (크기를 정확히, 다른 부분 변화 0)

1. 덮개 하나를 올가미로 선택 → Ctrl+J → Ctrl+T 로 W · H 80~90%, 원래 자리 중심에 맞춤.
2. 아래 원래 덮개 레이어에서 커진 테두리 부분을 선택 → Content-Aware Fill 로 원단처럼 채움.
3. 네 개 모두 같은 비율로.

권장: "다른 부분이 바뀌지 않게" 가 조건이면 B. A 는 선택 영역 안에서 원단 결 · 색이 조금 달라질 수 있다.

## 8차: 포켓 덮개 모서리를 둥글게 (fillet, 2026-12-17)

현재: 덮개 모서리가 직각. 다른 부분 · 허리 단추는 그대로.

### 방법 A: Editor → Vary Region (덮개만)

- 선택: 네 개의 덮개만, 덮개 테두리보다 조금 넓게. 허리 밴드 · 단추 · 손 · 팔 · 티셔츠는 선택하지 않는다 → 단추는 그대로 남는다.

> 한국어 (확인용): 해 질 녘 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 베이지 기린 프린트 티셔츠를 짙은 남색 면 트윌 반바지에 넣어 입음, 다리 옆 허벅지 중간에 작고 납작한 덮개, 네 모서리가 부드럽게 둥근 모양 (모서리 반경이 큼), 둥근 모서리를 따라 같은 색 스티치, 다리에 평평하게 붙음, 주머니 몸통 없음, 단추 없음, 따뜻한 햇빛, 사실적인 사진 / 제외: 각진 모서리, 날카로운 모서리, 큰 덮개, 카고 주머니, 덮개 단추, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at golden hour, beige giraffe print t shirts tucked into deep navy cotton twill shorts, on the side of each leg at mid thigh a small flat flap with softly rounded corners, a generous corner radius on all four corners, tonal stitching following the rounded edge, lying flat against the leg, no pocket bag, no button, warm sunlight, photorealistic --style raw --stylize 50 --no square corners, sharp corners, large flap, cargo pocket, button on flap, watermark
```

아래 두 모서리만 둥글게: `a generous corner radius on all four corners` → `the two bottom corners rounded, the top edge straight`.

### 방법 B: 포토샵 (모양 정확히, 다른 부분 변화 0)

1. 둥근 사각형 도구 (Path 모드) 로 덮개 크기에 맞춰 그리고, 모서리 반경을 덮개 높이의 1/3 정도로.
2. 덮개를 Ctrl+J 로 복사 → 그 패스로 벡터 마스크 → 모서리 바깥이 잘림.
3. 원래 레이어에서 잘려 나간 네 모서리만 선택 → Content-Aware Fill 로 바지 원단처럼 채움.
4. 스티치가 모서리에서 끊기면 Brush 1px · 밝은 남색으로 곡선을 따라 점선만 이어 준다.

## 9차: 모서리 둥글게 — 전혀 다른 이미지가 나온 원인과 재구성 (2026-12-17)

결과: 덮개 · 밑단에 베이지색 테두리 (파이핑) 가 생김, 남자아이 목 시보리 색 · 티셔츠 프린트가 바뀜, 하늘 · 나무까지 전체 색이 주황 · 세피아로 바뀜.

### 원인

- 전체 색이 바뀌었다 = 이미지 전체가 다시 생성됨. Vary Region 이면 선택하지 않은 곳은 원본 픽셀 그대로다.
  → "약하게 변형 / 강하게 변형" (Vary Subtle / Strong) 이나 리믹스로 돌렸거나, 선택 범위가 너무 컸을 가능성.
- 베이지 테두리: `tonal stitching following the rounded edge` 의 "edge" 를 해 질 녘 빛 속에서 밝은 테두리로 그림. 테두리 색을 남색으로 못 박고, 파이핑 · 테두리를 `--no` 로 막아야 한다.
- 프롬프트에 두 아이 · 티셔츠 · 공원을 다 적어서, 범위가 넓으면 그 부분까지 다시 그린다.

### 재구성

바탕: 모서리를 고치기 전 이미지 (7차 결과, 덮개가 직각인 컷). 이번 결과는 쓰지 않는다.

1. 그 이미지를 열고 "편집 (Editor)" 으로 들어간다. "약하게 · 강하게 변형" 버튼은 쓰지 않는다 (전체 재생성).
2. 지우개 (Erase) 로 덮개 네 개만 칠한다. 덮개보다 아주 조금만 넓게. 허리 · 단추 · 손 · 밑단 · 티셔츠는 칠하지 않는다.
3. 프롬프트는 덮개 부분만 짧게 적는다 (아이 · 티셔츠 · 공원 묘사를 빼서 다른 곳을 건드릴 여지를 없앤다).

> 한국어 (확인용): 해 질 녘 빛 속 아이의 짙은 남색 면 트윌 반바지 옆면, 반바지와 같은 남색 원단으로 된 작고 납작한 주머니 덮개, 네 모서리가 부드럽게 둥긂, 덮개 가장자리도 반바지와 같은 남색, 같은 색 스티치가 거의 보이지 않을 만큼 은은함, 대비색 테두리 없음, 다리에 평평하게 붙음, 사실적인 사진 / 제외: 대비색 파이핑, 베이지 테두리, 바이어스 테두리, 외곽선, 밝은 가장자리, 각진 모서리, 덮개 단추, 카고 주머니, 워터마크

```
the side of a child's deep navy cotton twill shorts in warm golden hour light, a small flat pocket flap made of the same navy fabric as the shorts, all four corners softly rounded, the flap edge is the same navy color as the shorts, subtle tonal stitching barely visible, no contrast trim, lying flat against the leg, photorealistic --style raw --stylize 50 --no contrast piping, beige trim, binding, outline, light colored edge, square corners, button on flap, cargo pocket, watermark
```

### 가장 확실한 방법

수정이 여러 번 반복되며 미드저니가 계속 다른 곳을 건드리므로, 이 마지막 디테일은 8차의 포토샵 방법 (둥근 사각형 패스 → 벡터 마스크 → 잘린 모서리 Content-Aware Fill) 을 권한다. 다른 픽셀은 하나도 바뀌지 않는다.

## 10차: 시간대를 낮으로 (2026-12-17)

현재: 해 질 녘 — 주황 · 세피아 색, 낮은 해, 땅에 길게 누운 그림자.

시간대는 이미지 전체의 빛이다 → Vary Region 처럼 일부만 바꾸는 방법은 맞지 않는다 (아이들만 주황빛으로 남는다).

### A. 포토샵 Camera Raw (권장: 얼굴 · 옷 · 디테일 변화 0)

Filter › Camera Raw Filter. 시작 값:

| 항목 | 값 | 이유 |
|---|---|---|
| Temperature | −20 ~ −30 | 주황 색온도 → 중립 |
| Tint | −5 | 붉은 기 빼기 |
| Exposure | +0.3 | 낮의 밝기 |
| Highlights | −20 | 하늘 · 흰 신발이 날지 않게 |
| Shadows | +30 | 낮의 열린 그림자 |
| Vibrance | −10 | 해 질 녘 진한 채도 줄이기 |
| HSL Orange Saturation | −20 | 피부 · 티셔츠의 주황 빼기 |
| HSL Green Hue / Saturation | +10 / +10 | 낮의 맑은 초록 |

한계: 길게 누운 그림자 (낮은 해) 는 남는다 → "늦은 오후 낮" 정도로 읽힌다. 땅 그림자는 Brush 마스크로 Shadows +40 정도 올려 옅게 할 수 있다.

### B. 미드저니 Editor → Retexture (한낮의 짧은 그림자까지, 다만 세부가 조금 바뀔 수 있음)

Retexture 는 구도 · 형태를 유지하고 빛 · 색 · 질감을 다시 그린다. 얼굴 · 프린트 · 덮개가 조금 달라질 수 있다. "약하게 · 강하게 변형" 은 쓰지 않는다.

> 한국어 (확인용): 한낮 공원 아스팔트 길에 서 있는 어린 한국인 아이 둘의 사진, 왼쪽 남자아이 · 오른쪽 여자아이, 베이지 기린 프린트 티셔츠를 작은 납작한 덮개가 있는 짙은 남색 면 트윌 반바지에 넣어 입음, 흰 양말과 운동화, 머리 위에서 내리쬐는 밝고 맑은 낮빛, 발밑의 짧고 부드러운 그림자, 중립적인 화이트 밸런스, 실제 색, 싱그러운 초록 나무와 잔디, 옅은 파란 하늘, 사실적인 사진 / 제외: 골든 아워, 노을, 주황 색조, 따뜻한 색 번짐, 긴 그림자, 세피아, 워터마크

```
photo of two young Korean children standing on an asphalt path in a park at midday, a boy on the left and a girl on the right, beige giraffe print t shirts tucked into deep navy cotton twill shorts with small flat pocket flaps, white socks and sneakers, bright clear daylight from high overhead, short soft shadows under their feet, neutral white balance, true colors, fresh green trees and grass, pale blue sky, photorealistic --style raw --stylize 50 --no golden hour, sunset, orange tint, warm color cast, long shadows, sepia, watermark
```

긴 그림자가 그대로 남으면 Retexture 가 원본 형태를 따른 것이다 → 결과에서 땅 그림자 부분만 Vary Region 으로 `plain sunlit asphalt with short shadows under their feet` 를 넣어 다시.

## 11차: 낮 컷의 반바지를 광택 없는 면으로 (2026-12-17)

현재 (낮 컷): 반바지 표면이 매끈한 저지처럼 살짝 반들거림. 제품 (2번) 은 광택 없는 면 직물, 결이 고르고 평평함.

### 2번 제품 컷을 첨부할까 — 통째로는 넣지 않는다

- Image Prompt 칸에 넣으면 내용 (펼쳐 놓은 반바지 모양 · 큰 덮개) 까지 끌려온다 → 1차 때 카고 포켓이 다시 생긴 원인.
- 누끼 배경의 회색 체크무늬가 사진에 박혀 있어, Style Reference 로 넣어도 체크무늬 · 스튜디오 빛이 섞일 수 있다.
- 그래서 원단만 잘라낸 조각 (`docs/midjourney/kids_shorts_fabric_swatch.jpg`, 제품 컷 다리 부분 330 px 정사각을 1024 px 로) 을 Style Reference 칸에만 넣는다 → 색 · 무광 질감만 전달된다. `--sw 100`.
- Editor 에서 Style Reference 를 붙일 수 없으면 첨부 없이 글만으로.

### 순서

1. 낮 컷을 Editor 로 연다 ("약하게 · 강하게 변형" 은 쓰지 않음).
2. 두 아이 반바지를 함께 선택. 허리 밴드 · 단추 · 덮개 · 손 · 티셔츠 · 다리는 선택하지 않는다 (원단 면만).
3. 원단 조각 → Style Reference 칸. 아래 프롬프트.

> 한국어 (확인용): 아이의 짙은 남색 반바지 원단, 광택 없는 면 직물, 매트하고 평평한 표면, 고르고 촘촘한 결, 반사광 없음, 부드러운 잔주름 몇 개, 밝은 낮빛, 사실적인 사진 / 제외: 광택, 새틴, 반들거림, 저지, 폴리에스터 광, 나일론, 스웨트 원단, 워터마크

```
deep navy blue children's shorts fabric, matte cotton woven twill, flat non reflective surface, even tight weave, no shine, a few soft natural creases, bright daylight, photorealistic --sw 100 --style raw --stylize 50 --no sheen, satin, glossy, shiny, jersey, polyester shine, nylon, sweatpants fabric, watermark
```

Style Reference 를 못 붙이면 `--sw 100` 을 지운다.

### 확실한 대안 (포토샵)

반바지 선택 → Camera Raw 에서 Clarity −10, Highlights −30, Texture +15 (반사광을 누르고 결을 살림). 형태 · 색은 그대로.

## 12차: 결과가 원단 이미지만 나온 원인과 수정 (2026-12-17)

결과: 아이 사진이 아니라 남색 원단 결만 꽉 찬 2:1 이미지 4장.

### 원인 (스크린샷 설정 기준)

1. 프롬프트가 원단만 묘사했다. 11차 프롬프트는 Editor 에서 반바지 영역만 칠했을 때 쓰는 용도였다. 영역 선택 없이 전체에 쓰면 "원단 사진" 을 그대로 만든다.
2. 스타일 칸의 원단 조각이 `--sw 100` 으로 화면 전체를 원단으로 끌고 갔다.
3. 설정에 `chaos 10 · weird 13` 이 계속 남아 있다 (이전 작업의 값). 형태를 흔든다.
4. 화면 버전 표시는 v9, 입력창은 "무엇을 바꾸고 싶으신가요?" — 바꿀 내용을 문장으로 적는 편집 방식으로 보인다 (이 방식의 세부 동작은 확인하지 못함).

### 수정

- 스타일 칸의 원단 조각을 뺀다 (X). 첨부 파일 칸의 낮 컷은 그대로 둔다.
- "매개변수 지우기" 로 chaos · weird 를 지운다.
- 프롬프트는 "나머지는 그대로, 반바지 원단만 바꾼다" 를 문장으로.

> 한국어 (확인용): 사진은 그대로 유지, 같은 아이들 · 얼굴 · 자세 · 티셔츠 · 배경 · 낮빛. 두 아이의 남색 반바지 원단만 광택 없는 면 트윌로 바꿈, 평평하고 빛을 반사하지 않는 표면, 고르고 촘촘한 결, 부드러운 잔주름 몇 개. 남색 색상 · 모양 · 고무 밴드 허리 · 스냅 단추 · 포켓 덮개는 그대로 / 제외: 광택, 새틴, 반들거림, 저지

```
Keep the photo exactly the same, the same two children, faces, poses, t shirts, background and daylight. Change only the fabric of both navy shorts to matte cotton woven twill with a flat non reflective surface, an even tight weave and a few soft natural creases, keeping the same navy color, shape, elastic waistband, snap button and pocket flaps --style raw --stylize 50 --no sheen, satin, glossy, shiny, jersey
```

아이들까지 바뀌면: 이 편집 방식 대신 Editor (영역 칠하기) 로 반바지만 칠하고 11차 프롬프트를 쓴다 (그때는 원단 조각을 스타일 칸에 넣어도 칠한 영역에만 적용된다). 그래도 안 되면 포토샵 Camera Raw (Clarity −10 · Highlights −30 · Texture +15).

## 13차: 티셔츠 빼 입기, 기장은 포켓 덮개 위까지 (2026-12-17)

현재 (낮 · 무광 면 컷): 두 아이 모두 티셔츠를 넣어 입음. 허리 밴드 아래로 한 뼘쯤 내려온 허벅지 중간에 덮개가 있음.
목표: 빼 입되, 밑단이 허리 밴드를 덮고 덮개보다 위에서 끝나게 (덮개가 다 보이게).

12차와 같은 편집 방식 ("무엇을 바꾸고 싶으신가요?") 으로. 첨부 파일 칸에 현재 컷만, 스타일 칸은 비우고, 매개변수 지우기 (chaos · weird 없이).

> 한국어 (확인용): 사진은 그대로 유지, 같은 아이들 · 얼굴 · 자세 · 반바지 · 포켓 덮개 · 배경 · 낮빛. 두 아이의 베이지 기린 티셔츠만 바지 밖으로 빼 입은 모습으로 바꿈, 밑단이 곧고 느슨하게 내려와 고무 밴드 허리를 덮음, 기장은 엉덩이 위쪽에서 끝나 반바지 옆의 포켓 덮개보다 확실히 위, 포켓 덮개는 완전히 보임. 기린 프린트 · 색 · 목둘레는 그대로 / 제외: 넣어 입은 티셔츠, 반만 넣기, 긴 티셔츠, 덮개를 가리는 밑단

```
Keep the photo exactly the same, the same two children, faces, poses, navy shorts, pocket flaps, background and daylight. Change only the beige giraffe t shirts so both are worn untucked, the straight hem hangs loosely over the shorts and covers the elastic waistband, the hem ends at the upper hip, clearly above the pocket flaps on the sides of the shorts, and the pocket flaps stay fully visible. Keep the giraffe print, color and neckline the same --style raw --stylize 50 --no tucked in shirt, half tuck, long t shirt, hem covering the pockets
```

조절: 밑단이 덮개를 가리면 `ends at the upper hip` → `ends just below the waistband`. 다시 넣어 입은 채로 나오면 `worn untucked` 앞에 `pulled out of the shorts and` 를 더한다.

## 14차: 여자아이 주머니에서 손 빼기 (2026-12-17)

현재: 티셔츠 빼 입기 완료. 여자아이 오른손 (화면 오른쪽) 이 티셔츠 밑 주머니에 들어가 있음.
같은 편집 방식, 첨부 파일 칸에 현재 컷만, 스타일 칸 비움, chaos · weird 없음.

> 한국어 (확인용): 사진은 그대로 유지, 같은 아이들 · 얼굴 · 자세 · 티셔츠 · 반바지 · 포켓 덮개 · 배경 · 낮빛. 여자아이의 오른손만 주머니에서 빼서, 팔이 몸 옆으로 편하게 내려오고 손은 손가락이 자연스럽게 살짝 굽은 채 허벅지 옆에 보임, 남자아이처럼 차분한 자세, 팔은 몸에서 조금 떨어져 반바지 옆의 포켓 덮개가 가려지지 않음 / 제외: 주머니에 넣은 손, 숨은 손, 주먹, 손가락 추가 · 누락, 뒤틀린 손

```
Keep the photo exactly the same, the same two children, faces, poses, t shirts, navy shorts, pocket flaps, background and daylight. Change only the girl's right hand, take it out of the pocket so her arm hangs relaxed at her side with the hand visible next to her thigh, fingers naturally and slightly curled, a calm pose like the boy's, the arm held slightly away from the body so the pocket flap on the side of her shorts stays visible --style raw --stylize 50 --no hand in pocket, hidden hand, fist, extra fingers, missing fingers, distorted hand
```

조절: 손가락이 어색하면 그 결과에서 손만 칠해 (영역 편집) `a small relaxed child's hand with five natural fingers` 로 다시. 팔이 덮개를 가리면 `slightly away from the body` → `a little further away from the body`.

## 15차: 두 아이 얼굴을 다른 컷의 얼굴로 교체 (2026-12-17)

바탕: 지금까지 고친 최종 컷 (낮 · 무광 면 · 티셔츠 빼 입기).
얼굴 컷: 파란 벽 앞, 배낭 멘 남자아이 (짧은 흑발, 둥근 얼굴, 입 다문 미소) · 진회색 티셔츠 여자아이 (헝클어지게 묶은 긴 갈색 머리, 계란형 얼굴, 차분한 무표정).

미드저니에는 얼굴만 정확히 옮기는 기능이 없다 (`--cref` · `--oref` 는 쓰지 않음, `--iw` 는 오류). 미드저니로는 "비슷한 얼굴" 까지다. 똑같아야 하면 B (Gemini) 나 C (포토샵).

### A. 미드저니 편집 (비슷하게)

첨부:
- 첨부 파일 칸: 1) 최종 컷 (바꿀 바탕), 2) 얼굴 컷 — 두 장을 넣을 수 있을 때.
- 스타일 칸은 비운다 (얼굴 컷을 넣으면 파란 벽 · 낮은 해 빛이 옮겨 온다).
- 영역 편집을 쓸 수 있으면 두 아이의 얼굴 + 머리카락만 칠한다 (머리 모양도 닮음에 크게 작용). 머리는 그대로 두려면 얼굴만.

> 한국어 (확인용): 사진은 그대로 유지, 같은 자세 · 옷 · 반바지 · 배경 · 낮빛. 두 아이의 얼굴만 두 번째 이미지의 아이들 얼굴로 바꿈. 남자아이: 짧고 곧은 흑발에 살짝 흐트러진 앞머리, 둥근 얼굴과 통통한 볼, 진한 갈색 눈, 입을 다문 옅은 미소, 밝은 황갈색 피부. 여자아이: 느슨하게 뒤로 묶고 잔머리가 날리는 긴 짙은 갈색 머리, 계란형 얼굴, 곧고 가는 눈썹, 아몬드형 눈, 차분한 무표정, 밝은 피부. 얼굴은 정오의 빛에 맞춤 / 제외: 다른 얼굴, 성인 얼굴, 과한 보정, 뒤틀린 얼굴

```
Keep the photo exactly the same, the same poses, clothes, shorts, background and midday light. Replace only the faces of the two children with the faces of the children in the second image. The boy has short straight black hair with a slightly messy fringe, a round face with full cheeks, dark brown eyes, a gentle closed mouth smile and light tan skin. The girl has long dark brown hair loosely tied back with wispy flyaway strands, an oval face, straight thin eyebrows, almond shaped eyes, a calm neutral expression and fair skin. Match the faces to the bright midday light --style raw --stylize 50 --no different face, adult face, heavy retouching, distorted face
```

### B. Gemini 얼굴 교체 (똑같이, 권장)

두 이미지를 순서대로 첨부하고 아래를 입력 (Gemini 는 한국어 입력 가능).

> 첫 번째 사진은 그대로 두고 두 아이의 얼굴만 두 번째 사진의 아이들 얼굴로 바꿔 주세요. 왼쪽 남자아이에는 두 번째 사진 왼쪽 남자아이의 얼굴과 머리 모양, 오른쪽 여자아이에는 두 번째 사진 오른쪽 여자아이의 얼굴과 머리 모양을 넣어 주세요. 자세, 옷, 반바지, 배경, 빛과 색감, 이미지 크기는 바꾸지 말고, 얼굴의 밝기와 색을 첫 번째 사진의 한낮 햇빛에 맞춰 주세요.

### C. 포토샵 (손으로 정확히)

1. 얼굴 컷에서 얼굴 (+ 머리) 을 올가미로 따서 최종 컷 위 레이어로.
2. Ctrl+T 로 크기 · 각도를 원래 얼굴에 맞춤 (눈 · 입 위치 기준), 레이어 마스크로 가장자리를 부드럽게.
3. 빛 맞추기: 얼굴 컷은 낮은 해의 따뜻한 빛 → Camera Raw 로 Temperature −10 정도, Match Color (Image › Adjustments) 로 원래 피부 톤에 맞춤.

주의: 얼굴 컷이 실제 아이 사진이라면 보호자 동의 · 사용 권리를 확인한다 (생성 이미지끼리라면 해당 없음).
