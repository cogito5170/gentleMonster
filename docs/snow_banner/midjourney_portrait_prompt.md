# SNOW 홈 아이콘 — 메이크업한 한국인 여성 상반신 (미드저니 V7)

참고: 사용자가 보낸 아이콘 세 장 (스튜디오 촬영현장 · 연말 인생 프사 · 피부 톤). 정사각형, 밝은 배경, 광이 도는 피부, 가슴 위까지.

## 붙여 넣기 전 점검 (앞선 사례에서 난 오류)

| # | 증상 | 원인 | 막는 법 |
|---|---|---|---|
| 1 | Invalid parameter | `--` 가 자동 고침으로 `—` (긴 줄표) 가 됨 (메모 앱 · 카톡 · 워드) | 코드 칸에서 바로 복사. 엔터 전에 `--` 두 칸인지 확인 |
| 2 | URL 오류 · 글자가 그림에 들어감 | `<이미지 URL>` 같은 자리표시가 남음 (신세계 책 목업 판) | 이미지는 칸에 첨부, 글에는 URL 자리표시를 넣지 않는다 |
| 3 | 파라미터 오류 | V7 에 없는 `--cref` · `--cw` · `--oref` · `--ow` (캐릭터 mj42) | 쓰지 않는다 |
| 4 | 파라미터 오류 · 무시됨 | 칸이 비었는데 `--iw` (이미지 프롬프트) · `--sw` (스타일 참조) | 이미지를 넣은 칸의 값만 쓴다 |
| 5 | 엉뚱한 해석 · 깨진 글자 | 한글 · 따옴표 · 세미콜론 · `::` (`::` 는 가중치 문법) | 영어 한 줄, 쉼표로만 끊는다 |
| 6 | 일부만 전송 | 여러 줄로 붙여 넣음 | 한 줄로. 파라미터는 맨 뒤, 그 뒤에 마침표 없음 |
| 7 | 참고 사진 속 사람이 섞임 | 참고 사진을 Image Prompt 칸에 넣음 | 분위기만 따올 거면 Style Reference 칸에만 |
| 8 | 글자가 엉망 | 미드저니는 철자를 못 씀 | `--no text`, 글자는 후보정에서 |

## 문장 순서 (한국어로 생각 → 영어로 입력)

용도 · 비율 → 인물 → 메이크업 → 헤어 → 의상 → 포즈 · 표정 → 구도 → 배경 → 조명 → 마감 → 파라미터

한국어는 짜고 확인하는 용도다. 미드저니 칸에는 영어만 넣는다.

### 기본형

한국어 (확인용):

> 앱 아이콘용 정사각형 사진, 20대 초반 한국인 여성의 상반신 인물 사진, 맑고 윤기 있는 피부와 자연스러운 한국식 뷰티 메이크업, 촉촉한 코랄 립, 긴 흑발 웨이브, 아이보리 오프숄더 니트, 한 손을 볼에 살짝 대고 카메라를 바라보는 차분한 표정, 가슴 위까지 오는 중앙 구도, 밝은 회백색 스튜디오 배경, 부드러운 뷰티 조명, 사실적인 사진, 글자 없음

영어 (붙여 넣기용):

```
square photo for an app icon, upper body portrait of a young Korean woman in her early twenties, clear glowing skin with natural Korean beauty makeup, soft coral glossy lips, long black wavy hair, ivory off shoulder knit top, one hand gently touching her cheek, calm gaze into the camera, centered framing from the chest up, bright off white studio background, soft beauty lighting, photorealistic --ar 1:1 --style raw --stylize 100 --no text, logo, watermark
```

### 참고 아이콘별로 바꿔 넣는 부분 (헤어 ~ 배경)

| 참고 | 한국어 | 영어 |
|---|---|---|
| 연말 인생 프사 | 긴 생머리에 작은 빨간 핀, 빨간 니트, 딸기 올린 작은 케이크를 들고 손가락을 입술 가까이, 새하얀 배경 | long straight black hair with a small red hair clip, red knit top, holding a small cake topped with a strawberry, one finger near her lips, pure white background |
| 피부 톤 | 검은 비니, 일자 앞머리, 얼굴을 세로로 반 나눠 왼쪽은 원래 피부 · 오른쪽은 밝고 고른 피부, 가운데 가는 흰 선 | black beanie, straight bangs, frame split vertically down the face, left half natural skin, right half brighter even skin tone, thin white line in the middle |
| 스튜디오 촬영현장 | 촬영 현장 비하인드, 오른쪽 앞에 흐릿한 사진가의 카메라, 뒤에 스튜디오 조명 | behind the scenes of a photo shoot, photographer camera blurred in the right foreground, studio lights in the background |

## 조절

- SNOW 톤에 맞추기: 참고 아이콘 하나를 Style Reference 칸에 넣고 맨 뒤에 `--sw 150` 을 더한다. Image Prompt 칸에는 넣지 않는다 (그 모델 얼굴이 섞인다).
- 너무 그림 같으면 `--stylize 50`, 너무 밋밋하면 `--stylize 200`.
- 얼굴이 흐리거나 많이 다듬어진 느낌이면 `--no illustration, doll face` 를 `--no` 뒤에 쉼표로 더한다.

## 고화질 모드 — 화질이 깨진 판 (전 · 후 대비용)

원본: 미드저니로 만든 아이보리 오프숄더 니트 상반신 (손을 볼에). 아이콘은 피부 톤처럼 세로 반 나눔: 왼쪽 깨진 판 · 오른쪽 원본.

### A. Editor → Retexture (원본 구도 유지, 권장)

원본을 Editor 에 올리고 Retexture 로:

> 한국어 (확인용): 저해상도 사진, 심하게 픽셀이 깨짐, 각진 JPEG 압축 깨짐, 살짝 흐림, 디지털 노이즈, 칙칙하고 바랜 색, 오래된 휴대폰 카메라 화질

```
low resolution photo, heavily pixelated, blocky jpeg compression artifacts, soft blur, digital noise, dull washed out colors, old phone camera quality --style raw --stylize 0
```

### B. Imagine + Image Prompt (얼굴이 바뀔 수 있음)

원본 → Image Prompt 칸. `--ar` 은 원본과 같게.

> 한국어 (확인용): 긴 흑발 웨이브의 젊은 한국인 여성, 아이보리 오프숄더 니트, 한 손을 볼에 괴고 카메라를 바라봄, 흰 배경, 원본과 같은 포즈와 구도, 저해상도 사진, 심하게 픽셀이 깨짐, 각진 JPEG 압축 깨짐, 살짝 흐림, 디지털 노이즈, 칙칙하고 바랜 색, 오래된 휴대폰 카메라 화질 / 제외: 보정, 선명한 디테일

```
low resolution photo of a young Korean woman with long black wavy hair, ivory off shoulder knit top, one hand resting on her cheek, looking into the camera, white background, same pose and framing, heavily pixelated, blocky jpeg compression artifacts, soft blur, digital noise, dull washed out colors, old phone camera quality --iw 3 --ar 1:1 --style raw --stylize 0 --no retouching, sharp details
```

### C. 포토샵 (얼굴 · 구도가 똑같음, 가장 확실)

1. 원본 복제 → Image Size 15% (Nearest Neighbor) → 다시 원래 크기 (Bilinear)
2. Filter › Noise › Add Noise 3–5%, Hue/Saturation 채도 −20
3. JPEG 품질 3–5 로 저장 후 다시 열기 (블록 깨짐)
4. 왼쪽 반 = 깨진 판, 오른쪽 반 = 원본, 가운데 흰 선 2px

## 원터치 체형보정 — 사진 아이콘

기존 픽토그램 (분홍 원피스 + 양옆에서 조이는 파란 화살표) 의 뜻을 사진으로: 분홍 원피스를 입은 여성, 허리선이 보이는 무릎 위 구도.
화살표는 넣지 않는다 (사진 · 픽토그램이 섞이는 것이 원래 문제). 첨부는 선택: 연말 인생 프사 아이콘 → Style Reference 칸 + `--sw 150`. Image Prompt 칸은 비운다.

> 한국어 (확인용): 앱 아이콘용 정사각형 사진, 20대 초반 한국인 여성의 무릎 위 인물 사진, 맑고 윤기 있는 피부와 자연스러운 한국식 뷰티 메이크업, 긴 흑발 생머리, 몸에 맞는 분홍 민소매 미니 원피스 (아래로 퍼지는 치마), 똑바로 서서 두 손을 허리에 가볍게 올림, 균형 잡힌 자연스러운 몸매, 카메라를 보며 옅은 미소, 중앙 구도, 새하얀 배경, 밝고 부드러운 뷰티 조명, 사실적인 사진 / 제외: 글자, 로고, 워터마크, 화살표, 지나치게 마른 몸

```
square photo for an app icon, knee up portrait of a young Korean woman in her early twenties, clear glowing skin with natural Korean beauty makeup, long straight black hair, fitted pink sleeveless mini dress with a flared skirt, standing straight with both hands resting lightly on her waist, balanced natural figure, soft smile looking into the camera, centered framing, pure white background, bright soft beauty lighting, photorealistic --ar 1:1 --style raw --stylize 100 --no text, logo, watermark, arrows, extreme thinness
```

전 · 후 대비로 만들 때: 미드저니로 둘을 따로 만들면 사람이 바뀐다. 위 결과 한 장을 포토샵 Liquify 로 허리 · 팔 라인만 살짝 줄인 판을 만들어 왼쪽 원본 · 오른쪽 보정, 가운데 흰 선 2px.
