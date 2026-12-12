# 빨간 재킷 아이 둘 — 전신으로 넓히기 (미드저니 V7 Editor, 2026-12-12)

원본: 버드나무 아래 풀밭, 빨간 후드 재킷을 입은 아이 둘 (왼쪽 주황 버킷햇 · 오른쪽 후드 씀), 엉덩이 아래에서 잘림, 거의 1:1. 아래 가운데에 "마우스를 올려보세요" 안내 배지가 얹혀 있다.

원칙: 새로 생성 (Imagine) 하지 않는다. 얼굴 · 재킷 소재 · 제품은 원본 픽셀을 그대로 두고, Editor 에서 아래로 캔버스를 넓혀 다리 · 신발 · 풀밭만 새로 채운다. 재킷 · 얼굴 영역은 지우거나 선택하지 않는다.

## 순서

1. Editor 에서 원본을 연다.
2. 비율을 2:3 으로 바꾸고 원본을 캔버스 위쪽에 붙인다 (아래가 비게). 머리 위도 조금 비우려면 원본을 살짝 아래로.
3. 아래 가운데 안내 배지를 지우개로 지운다 (바지 끝부분만, 재킷 밑단은 건드리지 않음).
4. 아래 프롬프트로 제출. 4장 중 다리 비율 · 신발이 자연스러운 것을 고른다.

## 프롬프트

> 한국어 (확인용): 전신 사진, 버드나무 가지가 늘어진 공원 풀밭에 나란히 서 있는 어린 한국인 아이 둘, 머리부터 발끝까지 모두 보임, 둘 다 같은 빨간 후드 재킷 (매끈하고 무광인 방수 나일론 직물, 얇게 솜을 넣은 평평한 면, 회색 금속 스냅 단추, 가슴에 작은 자수 로고), 재킷의 소재 · 색 · 질감 · 핏은 원본과 똑같이 유지, 짙은 남색 바지, 단순한 흰 운동화, 왼쪽 아이는 주황 버킷햇을 쓰고 두 손을 모음, 오른쪽 아이는 후드를 쓰고 한 손을 가슴에, 발밑은 푸른 풀밭, 뒤로 흐린 나무 울타리와 나무, 부드럽고 흐린 날의 자연광, 사실적인 사진 / 제외: 패딩, 퀼팅, 플리스, 털, 가죽, 광택 나는 소재, 다른 옷, 글자, 안내 문구, 워터마크

```
full body photo, two young Korean children standing side by side on green grass in a park under hanging willow branches, visible from head to toe, both wearing the same red hooded jacket made of smooth matte water resistant woven nylon with thin flat padding, grey metal snap buttons and a small embroidered chest logo, the jacket fabric, color, texture and fit stay exactly the same as the original, dark navy pants, simple white sneakers, the child on the left wears an orange bucket hat with hands clasped together, the child on the right wears the hood up with one hand on the chest, green grass under their feet, blurred wooden fence and trees behind them, soft overcast natural light, photorealistic --style raw --stylize 50 --no puffer, quilted, fleece, fur, leather, glossy fabric, different clothing, text, caption, watermark
```

## 조절

- 재킷이 새로 그려졌다면 재킷 영역까지 선택 · 지운 것. 재킷 아래쪽 경계 밑만 비우고 다시.
- 다리가 너무 길거나 짧으면 원본을 캔버스에서 조금 위 · 아래로 옮겨 빈 영역 크기를 바꾼다 (2:3 → 3:4 로 줄이면 무릎 아래가 짧아짐).
- 신발을 원본 제품에 맞추려면 `simple white sneakers` 를 실제 신발 묘사로 바꾼다.
- 바지 끝의 작은 자수 (오른쪽 아이) 는 원본에 남아 있으니 지우지 않는다.
