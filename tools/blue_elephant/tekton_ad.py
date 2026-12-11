"""TEKTON 포스터 광고 수정안 (진단 1쪽 + A/B/C 3안 + 비교 1쪽) -> PDF.
python3 tools/blue_elephant/tekton_ad.py
사진은 사용자의 ad_source.jpg 를 자르고 배치만 한다(새 그림 없음).
왼쪽 = 제품 사진, 오른쪽 = 벽돌 벽 목업. 목업의 포스터 안쪽 칸: x 1007~1419, y 157~748.
"""
import pathlib, subprocess
from PIL import Image
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/blue_elephant_portfolio/tekton'
FONTS = ROOT / 'tools/p1_layout/fonts'
src = Image.open(OUT / 'ad_source.jpg').convert('RGB')
src.crop((6, 0, 864, 928)).save(OUT / 'ad_photo.png')   # 왼쪽 6px 어두운 가장자리 제외
SW = 858
src.crop((880, 0, 1648, 928)).save(OUT / 'ad_wall.png')
top = np.array(src.crop((6, 0, 864, 6))).reshape(-1, 3).mean(0).astype(int)
PBG = '#%02X%02X%02X' % tuple(top)           # 사진 위쪽 바탕과 같은 색
PW, PH = 700, 1004                           # 포스터 비율 = 목업 칸 412:591
WALL = dict(x=127, y=157, w=412, h=591)
OR, MG, VI, BLUE = '#F7A400', '#F2009E', '#6A00F4', '#252D90'

def cube(h):
    return (f'<svg width="{h}" height="{h}" viewBox="0 0 100 100" style="display:block">'
            f'<polygon points="50,6 90,28 50,50 10,28" fill="{OR}"/>'
            f'<polygon points="10,28 50,50 50,96 10,74" fill="{MG}"/>'
            f'<polygon points="50,50 90,28 90,74 50,96" fill="{VI}"/></svg>')

def logo(x, y, h, color='#111'):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;align-items:center;gap:{h*.28}px">'
            f'{cube(h)}<span style="font:700 {h*.78}px/1 InstrB;letter-spacing:.03em;color:{color}">'
            f'TEKTON<span style="font-size:.35em">.</span></span></div>')

def bar(y, h=8):
    return (f'<div style="position:absolute;left:0;top:{y}px;width:{PW}px;height:{h}px;display:flex">'
            f'<i style="flex:1;background:{OR}"></i><i style="flex:1;background:{MG}"></i>'
            f'<i style="flex:1;background:{VI}"></i></div>')

def photo(x, y, scale, sx=0, sy=0, fade_top=0, fade_side=0):
    w, h = SW * scale, 928 * scale
    masks = []
    if fade_top:
        masks.append(f'linear-gradient(to bottom,transparent 0,#000 {fade_top}px)')
    if fade_side:
        masks.append(f'linear-gradient(to right,transparent 0,#000 {fade_side}px,#000 {w-fade_side}px,transparent {w}px)')
    m = ''
    if masks:
        m = (f'-webkit-mask-image:{",".join(masks)};'
             + ('-webkit-mask-composite:source-in;' if len(masks) > 1 else ''))
    return (f'<img src="ad_photo.png" style="position:absolute;left:{x - sx*scale}px;top:{y - sy*scale}px;'
            f'width:{w}px;height:{h}px;{m}">')

def t(x, y, txt, font, color='#111', extra=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;font:{font};color:{color};{extra}">{txt}</div>'

MONO = '400 12px/1.35 Mono'
FEATS = [('01', '3D SOUND'), ('02', 'ERGONOMIC DESIGN'), ('03', 'DEEPER IMMERSION'), ('04', 'HAPPY FAMILY TIME')]

def poster_a():
    s = 700 / SW
    feats = ''.join(t(556, 430 + i*62, f'{n}<br>{l}', MONO, '#222', 'width:130px') for i, (n, l) in enumerate(FEATS[:3]))
    return (f'<div class="poster" style="background:{PBG}">'
            + photo(0, 252, s, fade_top=90)
            + logo(44, 44, 30)
            + t(44, 112, 'MAKE YOUR<br>EVERY DAY<br>FUN!', '700 80px/.96 InstrB', '#0E0E0E', 'letter-spacing:-.01em')
            + feats
            + t(556, 900, 'LIFE STYLE<br>TEKTON GAME CONSOLE', '400 11px/1.4 Mono', '#555', 'width:140px')
            + bar(PH - 8) + '</div>')

def poster_b():
    s = 0.707
    return (f'<div class="poster" style="background:{PBG}">'
            + photo(44, 410, s, sy=40, fade_side=80)
            + f'<div style="position:absolute;left:0;top:0;width:{PW}px;height:402px;background:{BLUE}"></div>'
            + bar(402)
            + logo(44, 44, 30, '#fff')
            + t(44, 128, 'LIFE STYLE', '700 92px/1 InstrB', '#fff', 'letter-spacing:-.005em')
            + t(46, 246, 'A console that lives in your space.', '400 26px/1.3 InstrR', '#fff')
            + t(46, 330, 'TEKTON GAME CONSOLE', '400 12px/1 Mono', '#C9CCF2', 'letter-spacing:.08em')
            + t(540, 820, 'OWN CUSTOM<br>Make your own<br>edition.', '400 12px/1.45 Mono', '#222', 'width:130px')
            + '</div>')

def poster_c():
    s = 700 / 647
    grid = ''.join(t(30 + i*162, 936, f'{n}<br>{l}', '400 11px/1.4 Mono', '#222', 'width:150px')
                   for i, (n, l) in enumerate(FEATS))
    return (f'<div class="poster" style="background:{PBG}">'
            + photo(0, 0, s, sx=144)
            + bar(0)
            + f'<div style="position:absolute;left:36px;top:690px;transform-origin:0 0;transform:rotate(-90deg);'
              f'font:700 150px/1 InstrB;color:{VI};letter-spacing:.01em;white-space:nowrap">TEKTON</div>'
            + t(574, 40, 'MAKE<br>YOUR<br>EVERY<br>DAY<br>FUN!', '700 30px/1.02 InstrB', '#0E0E0E')
            + f'<div style="position:absolute;left:30px;top:922px;width:640px;height:1px;background:#222"></div>'
            + grid + '</div>')

POSTERS = {'A': poster_a, 'B': poster_b, 'C': poster_c}

def flat(k, x, y, h):
    sc = h / PH
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{PW*sc}px;height:{h}px;overflow:hidden;'
            f'box-shadow:0 10px 30px rgba(0,0,0,.35)"><div style="transform:scale({sc});transform-origin:0 0">'
            f'{POSTERS[k]()}</div></div>')

def wall(k, x, y, h):
    sc = h / 928
    ps = WALL['w'] / PW
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{768*sc}px;height:{h}px;overflow:hidden">'
            f'<div style="position:relative;width:768px;height:928px;transform:scale({sc});transform-origin:0 0">'
            f'<img src="ad_wall.png" style="position:absolute;left:0;top:0;width:768px;height:928px">'
            f'<div style="position:absolute;left:{WALL["x"]}px;top:{WALL["y"]}px;width:{WALL["w"]}px;height:{WALL["h"]}px;overflow:hidden">'
            f'<div style="transform:scale({ps});transform-origin:0 0">{POSTERS[k]()}</div>'
            f'<div style="position:absolute;inset:0;background:linear-gradient(135deg,rgba(15,25,30,.20) 0%,rgba(0,0,0,0) 38%);'
            f'box-shadow:inset 0 7px 9px -5px rgba(0,0,0,.45),inset 6px 0 8px -5px rgba(0,0,0,.35)"></div>'
            f'</div></div></div>')

KO = "font-family:KO;"
def head(tag, title):
    return (t(100, 64, tag, '400 15px/1 Mono', '#9A9A9A', 'letter-spacing:.12em')
            + t(100, 92, title, '400 38px/1.2 KO', '#F2F2F2'))

def bullets(x, y, w, items, size=19):
    out = ''
    for i, (h, b) in enumerate(items):
        out += (f'<div style="position:absolute;left:{x}px;top:{y + i*150}px;width:{w}px;{KO}color:#EDEDED">'
                f'<div style="font:400 14px/1 Mono;color:#8A8A8A;margin-bottom:10px">{i+1:02d}</div>'
                f'<div style="font-size:{size+3}px;margin-bottom:8px">{h}</div>'
                f'<div style="font-size:{size-2}px;line-height:1.55;color:#A9A9A9">{b}</div></div>')
    return out

pages = []
# 1 진단
pages.append(head('TEKTON POSTER — REDESIGN PROPOSAL', '현재 광고: 제품은 보이지만, 말하는 것이 없다')
    + f'<img src="ad_source.jpg" style="position:absolute;left:100px;top:210px;width:1180px">'
    + bullets(1370, 210, 480, [
        ('메시지가 없다', '제목도 문구도 없어, 무엇을 말하는 광고인지 알 수 없습니다.'),
        ('브랜드가 없다', 'TEKTON 로고와 세 가지 색이 빠져 있어, 누구의 광고인지 기억에 남지 않습니다.'),
        ('색 대비가 약하다', '흰 바탕 위 흑백 제품. 벽 앞에서 깨끗하지만, 멀리서는 빈 액자처럼 보입니다.'),
        ('정보가 없다', '사운드 · 디자인 · 커스텀 등 제품의 장점이 하나도 드러나지 않습니다.')]))

DESC = {
 'A': ('PROPOSAL A — TYPE FIRST', 'A안. 큰 제목으로 말하기', [
    ('웹사이트 제목을 포스터로', '"MAKE YOUR EVERY DAY FUN!"을 빈 왼쪽 위 여백에 크게 둡니다. 웹사이트와 같은 문장이라 캠페인이 한 목소리가 됩니다.'),
    ('로고 + 세 가지 색 띠', '왼쪽 위에 로고, 아래 끝에 주황 · 자홍 · 보라 띠를 둬 브랜드를 바로 알아보게 합니다.'),
    ('장점은 작게 오른쪽에', '3D SOUND · ERGONOMIC DESIGN · DEEPER IMMERSION을 제품 옆 빈칸에 작게 세웁니다.')]),
 'B': ('PROPOSAL B — COLOR BLOCK', 'B안. 브랜드 색 면으로 끌어당기기', [
    ('위 40%를 브랜드 블루로', '웹사이트 제품 사진의 짙은 블루를 그대로 써, 멀리서도 색 면이 먼저 눈에 들어옵니다.'),
    ('LIFE STYLE 메시지', '소개 페이지의 제목과 "A console that lives in your space."를 그대로 가져와 이야기를 잇습니다.'),
    ('세 가지 색 띠가 경계', '색 면과 사진 사이를 로고의 세 가지 색 띠로 나눠, 단순하지만 브랜드다운 경계를 만듭니다.')]),
 'C': ('PROPOSAL C — BRAND MARK', 'C안. 로고를 크게, 장점을 정보로', [
    ('세로로 크게 TEKTON', '사진 왼쪽 빈 여백에 TEKTON을 보라색으로 세로로 크게 세웁니다. 거리에서 이름이 가장 먼저 읽힙니다.'),
    ('네 가지 장점을 표로', '아래 띠에 01 3D SOUND부터 04 HAPPY FAMILY TIME까지 번호를 매겨 정리합니다.'),
    ('제목은 오른쪽 위에 작게', '"MAKE YOUR EVERY DAY FUN!"을 한 단어씩 쌓아, 제품 옆 좁은 칸에 리듬 있게 넣습니다.')]),
}
for k in 'ABC':
    tag, title, items = DESC[k]
    pages.append(head(tag, title) + flat(k, 100, 190, 820) + wall(k, 720, 190, 820)
                 + bullets(1470, 190, 390, items, 18))

# 5 비교
H5 = 640
W5, G5 = 768 * H5 / 928, 48
X5 = (1920 - 3 * W5 - 2 * G5) / 2
cmp = head('COMPARISON', '세 안을 벽에 걸었을 때 — 거리에서는 C안을 추천합니다')
for i, k in enumerate('ABC'):
    x = X5 + i * (W5 + G5)
    cmp += wall(k, x, 200, H5) + t(x, 200 + H5 + 22, f'{DESC[k][1]}', '400 22px/1 KO', '#EDEDED')
cmp += t(X5, 960, 'C안: 이름 · 색 · 장점이 한 번에 읽혀, 지나가며 보는 거리 포스터에 가장 강합니다.  A안은 웹사이트와의 통일감, B안은 색 면의 주목도가 장점입니다.',
         '400 17px/1 KO', '#A9A9A9')
pages.append(cmp)

html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:InstrB;src:url({FONTS}/InstrumentSans-Bold.ttf)}}
@font-face{{font-family:InstrR;src:url({FONTS}/InstrumentSans-Regular.ttf)}}
@font-face{{font-family:Mono;src:url({FONTS}/IBMPlexMono-Regular.ttf)}}
@font-face{{font-family:KO;src:local("WenQuanYi Zen Hei")}}
@page{{size:1920px 1080px;margin:0}}
html,body{{margin:0}}
.sheet{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#141414;break-after:page}}
.poster{{position:relative;width:{PW}px;height:{PH}px;overflow:hidden}}
</style><body>{''.join(f'<div class="sheet">{p}</div>' for p in pages)}</body>'''
(OUT / 'ad_proposal.html').write_text(html)
subprocess.run(['/opt/node22/bin/node', str(ROOT / 'tools/p1_layout/print_pdf.mjs'),
                str(OUT / 'ad_proposal.html'), str(OUT / 'tekton_ad_proposal.pdf'),
                str(OUT / 'tekton_ad')], check=True)
