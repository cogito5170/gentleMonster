"""HTML 쪽(.sheet 하나) → 일러스트레이터용 SVG. html2idml_extract.mjs 가 뽑은 목록(사각형 · 원 · 선 · 다각형 · 사진 · 글)을 SVG 요소로 옮긴다.

  python3 tools/blue_elephant/svg_from_html.py <page.html> <out.svg> <W px> <H px>

- 좌표: 추출 목록의 mm 를 CSS px 로(96dpi) — HTML 쪽이 W × H px 이면 SVG 도 W × H px.
- 글: 줄마다 <text>, 섞인 글꼴 · 색은 <tspan>. 기준선 = 글 상자 위 + 글꼴 ascent(글꼴 파일에서 잼). CSS scaleX(장평)는 transform 으로.
- 왼쪽 끝 세로 글(writing-mode)은 아래에서 위로 읽도록 rotate(-90).
- 사진: base64 로 SVG 안에 넣는다(파일 하나로 열림) — 또는 linked=True 면 images/ 폴더에 두고 연결. 일러스트레이터는 xlink:href 만 읽는다. 상자보다 크면 clipPath 로 자르고, 큰 화면(폭 200px 이상)은 둥근 모서리 18px.
- 글꼴 이름은 일러스트레이터에서 찾을 수 있는 이름으로: Instrument Sans · IBM Plex Mono · 한국어는 Pretendard.
"""
import base64
import json
import os
import re
import subprocess
import sys

from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../..'))
FONTS = os.path.join(REPO, 'tools/p1_layout/fonts')
PX = 25.4 / 96
LINKED = None   # set() 이면 사진을 images/ 로 연결 (일러스트레이터는 xlink:href 만 읽는다)
FONT_FILES = {('Inst', 400): 'InstrumentSans-Regular.ttf', ('Inst', 700): 'InstrumentSans-Bold.ttf', ('Mono', 400): 'IBMPlexMono-Regular.ttf'}
KO_FILE = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'


def fam_of(css):
    f = css.split(',')[0].strip().strip('"\'')
    return {'Inst': 'Instrument Sans', 'Mono': 'IBM Plex Mono'}.get(f, 'Pretendard'), f


def ascent(run):
    _, key = fam_of(run['family'])
    w = 700 if run['weight'] >= 600 else 400
    path = os.path.join(FONTS, FONT_FILES.get((key, w), FONT_FILES.get((key, 400), ''))) if key in ('Inst', 'Mono') else KO_FILE
    size = run['size'] / 0.75                      # pt → px
    try:
        a, d = ImageFont.truetype(path, 1000).getmetrics()
        return size * a / 1000
    except OSError:
        return size * 0.8


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def rgba(c):
    m = re.match(r'rgba?\(([^)]+)\)', c or '')
    if not m:
        return None
    v = [float(x) for x in m.group(1).replace('/', ',').split(',')]
    a = v[3] if len(v) > 3 else 1
    return f'rgb({int(v[0])},{int(v[1])},{int(v[2])})', a


def px(b):
    return {k: v / PX for k, v in b.items()}


def convert(items, W, H):
    o, defs, n = [], [], 0
    for it in items:
        k = it['kind']
        if k == 'rect':
            r = px(it['rect'])
            f = rgba(it.get('fill')) if it.get('fill') else None
            s = rgba(it.get('stroke')) if it.get('stroke') and it.get('sw') else None
            if not f and not s:
                continue
            fill = f'fill="{f[0]}" fill-opacity="{f[1] * it.get("fop", 1):.3f}"' if f and f[1] > 0 else 'fill="none"'
            st = (f'stroke="{s[0]}" stroke-width="{it["sw"] / PX:.2f}"' + (' stroke-dasharray="4 3"' if it.get('dashed') else '')) if s and s[1] > 0 else ''
            if it.get('oval'):
                o.append(f'<ellipse cx="{r["x"] + r["w"] / 2:.2f}" cy="{r["y"] + r["h"] / 2:.2f}" rx="{r["w"] / 2:.2f}" ry="{r["h"] / 2:.2f}" {fill} {st}/>')
            else:
                rx = 18 if r['w'] > 200 and r['h'] > 400 else (10 if s and it.get('dashed') or (s and r['w'] < 120) else 0)
                o.append(f'<rect x="{r["x"]:.2f}" y="{r["y"]:.2f}" width="{r["w"]:.2f}" height="{r["h"]:.2f}" rx="{rx}" {fill} {st} opacity="{it.get("opacity", 1):.3f}"/>')
        elif k == 'line':
            c = rgba(it.get('stroke'))
            if c:
                pts = ' '.join(f'{x / PX:.2f},{y / PX:.2f}' for x, y in it['pts'])
                o.append(f'<polyline points="{pts}" fill="none" stroke="{c[0]}" stroke-width="{it["sw"] / PX:.2f}" stroke-opacity="{c[1] * it.get("sop", 1):.3f}"/>')
        elif k == 'poly':
            c = rgba(it.get('fill'))
            if c:
                pts = ' '.join(f'{x / PX:.2f},{y / PX:.2f}' for x, y in it['pts'])
                o.append(f'<polygon points="{pts}" fill="{c[0]}"/>')
        elif k == 'image':
            fr, im = px(it['frame']), px(it['img'])
            if LINKED:   # 사진을 옆 폴더(images/)에 두고 연결
                href = 'images/' + os.path.basename(it['src'])
                LINKED.add(it['src'])
            else:        # 사진을 SVG 안에 넣음
                mime = 'image/png' if it['src'].lower().endswith('.png') else 'image/jpeg'
                href = f"data:{mime};base64,{base64.b64encode(open(it['src'], 'rb').read()).decode()}"
            n += 1
            rx = 18 if fr['w'] > 200 and fr['h'] > 400 else 0
            defs.append(f'<clipPath id="c{n}"><rect x="{fr["x"]:.2f}" y="{fr["y"]:.2f}" width="{fr["w"]:.2f}" height="{fr["h"]:.2f}" rx="{rx}"/></clipPath>')
            name = os.path.splitext(os.path.basename(it['src']))[0]
            o.append(f'<g id="{name}" clip-path="url(#c{n})" opacity="{it.get("opacity", 1):.3f}"><image x="{im["x"]:.2f}" y="{im["y"]:.2f}" '
                     f'width="{im["w"]:.2f}" height="{im["h"]:.2f}" preserveAspectRatio="none" xlink:href="{href}"/></g>')
        elif k == 'text':
            b = px(it['box'])
            r0 = it['runs'][0]
            size0 = r0['size'] / 0.75
            vertical = b['x'] < 80 and b['h'] > b['w'] * 1.5
            anchor = {'center': 'middle', 'right': 'end', 'end': 'end'}.get(it.get('align'), 'start')
            if it.get('container') and anchor != 'start':
                c = px(it['container'])
                tx = c['x'] + c['w'] / 2 if anchor == 'middle' else c['x'] + c['w']
            else:
                tx = b['x']
            spans = ''
            for r in it['runs']:
                fam, _ = fam_of(r['family'])
                col = rgba(r['color']) or ('rgb(0,0,0)', 1)
                ls = f' letter-spacing="{r["ls"] * r["size"] / 0.75:.2f}"' if r.get('ls') else ''
                txt = r['text'].upper() if r.get('upper') else r['text']
                ital = ' font-style="italic"' if r['italic'] else ''
                spans += (f'<tspan font-family="{fam}" font-size="{r["size"] / 0.75:.2f}" font-weight="{700 if r["weight"] >= 600 else 400}"'
                          f'{ital} fill="{col[0]}"{ls}>{esc(txt)}</tspan>')
            op = it.get('opacity', 1)
            if vertical:
                cx, by = b['x'] + b['w'] / 2 + size0 * 0.35, b['y'] + b['h']
                o.append(f'<text transform="translate({cx:.2f} {by:.2f}) rotate(-90)" opacity="{op:.3f}">{spans}</text>')
                continue
            base = b['y'] + ascent(r0)
            hs = it.get('hscale', 1)
            tr = f' transform="translate({tx:.2f} 0) scale({hs:.3f} 1) translate({-tx:.2f} 0)"' if hs < .99 else ''
            o.append(f'<text x="{tx:.2f}" y="{base:.2f}" text-anchor="{anchor}"{tr} opacity="{op:.3f}">{spans}</text>')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}px" height="{H}px" viewBox="0 0 {W} {H}">'
            f'<defs>{"".join(defs)}</defs>\n' + '\n'.join(o) + '\n</svg>\n')


def main(html, out, W, H, linked=False):
    global LINKED
    LINKED = {'_'} if linked else None
    items = out + '.items.json'
    subprocess.run(['node', os.path.join(REPO, 'tools/jaju_layout/html2idml_extract.mjs'), html, items], check=True)
    pg = json.load(open(items))[0]
    bg = rgba(pg.get('bg'))
    body = convert(pg['items'], W, H)
    if bg and bg[1] > 0:
        body = body.replace('</defs>\n', f'</defs>\n<rect id="BACKGROUND" x="0" y="0" width="{W}" height="{H}" fill="{bg[0]}"/>\n', 1)
    open(out, 'w', encoding='utf-8').write(body)
    os.remove(items)
    if linked:
        import shutil
        d = os.path.join(os.path.dirname(out), 'images')
        os.makedirs(d, exist_ok=True)
        for src in LINKED - {'_'}:
            shutil.copyfile(src, os.path.join(d, os.path.basename(src)))
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
