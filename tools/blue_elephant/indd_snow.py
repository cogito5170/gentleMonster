"""블루엘리펀트 SNOW 제안 쪽 — InDesign 파일 (1920 × 1080 pt, PDF 와 같은 크기).

  python3 tools/blue_elephant/indd_snow.py

  docs/blue_elephant_portfolio/snow/indesign/snow_page.idml   (+ Links/ · Document Fonts/ · 기준 PDF, 그리고 ../snow_indesign.zip)
순서: snow_page.py 의 HTML 을 확대(zoom) 없이 → html2idml_extract.mjs(mm, 96dpi) → 좌표 · 크기를 4/3 배(px → pt) → html2idml.py.
왼쪽 세로 'P/ 02 | Proposal' 은 아래에서 위로 읽는 회전 글 상자로 넣는다.
"""
import json
import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, 'tools/jaju_layout'))

import snow_page as sp  # noqa: E402
import html2idml  # noqa: E402

DIR = os.path.join(sp.DIR, 'indesign')
NAME = 'snow_page'
K = 4 / 3                                   # 1 CSS px → 1 pt (1920 px 쪽 = 1920 pt)
BOXES = ('rect', 'box', 'container', 'frame', 'img', 'vis')


def scale(it):
    for k in BOXES:
        if isinstance(it.get(k), dict):
            it[k] = {a: v * K for a, v in it[k].items()}
    if it.get('pts'):
        it['pts'] = [[x * K, y * K] for x, y in it['pts']]
    for k in ('sw', 'lead'):
        if isinstance(it.get(k), (int, float)):
            it[k] *= K
    for r in it.get('runs', []):
        r['size'] *= K
        if r.get('stroke'):
            r['stroke'] *= K
    return it


def main():
    sp.main()                                                   # PDF 도 함께 새로
    os.makedirs(sp.TMP, exist_ok=True)
    css = sp.CSS.replace(f"html{{zoom:{4 / 3}}}", '')
    h = os.path.join(sp.TMP, 'snow_page_indd.html')
    with open(h, 'w', encoding='utf-8') as f:
        f.write(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>SNOW proposal</title><style>{css}</style></head>"
                f"<body><div class='sheet'>{sp.page()}</div></body></html>")
    items = os.path.join(sp.TMP, 'snow_page_items.json')
    subprocess.run(['node', os.path.join(REPO, 'tools/jaju_layout/html2idml_extract.mjs'), h, items], check=True)
    pages = json.load(open(items))
    for it in pages[0]['items']:
        if it['kind'] == 'text' and it['box']['x'] < 20 and it['box']['h'] > it['box']['w'] * 1.5:   # 왼쪽 끝 세로 글(P/ 02 · Proposal)
            b = it['box']
            it['rot'], it['vis'] = -90, dict(b)
            it['box'] = dict(x=b['x'], y=b['y'], w=b['h'], h=b['w'])
            it['wrap'] = False
        if it['kind'] == 'text' and it.get('align') == 'center' and it.get('container') and not it.get('rot'):
            c = it['container']                                 # 가운데 맞춤 글은 담는 상자 폭 그대로(글꼴이 바뀌어도 한 줄로, 가운데에)
            it['box'] = dict(x=c['x'], y=it['box']['y'], w=c['w'], h=it['box']['h'])
            it['wrap'] = False
        scale(it)
    json.dump(pages, open(items, 'w'))
    if os.path.isdir(DIR):
        shutil.rmtree(DIR)
    os.makedirs(os.path.join(DIR, 'Document Fonts'))
    W, H = sp.W * 25.4 / 72, sp.H * 25.4 / 72                   # 1920 × 1080 pt → mm
    doc = html2idml.build(items, os.path.join(DIR, NAME + '.idml'), 1, 1, W, H)
    print(len(doc.stories), 'text frames ·', len(doc.links), 'links ·', len(doc.pstyles), 'paragraph styles')
    for f in ('InstrumentSans-Regular.ttf', 'InstrumentSans-Bold.ttf', 'InstrumentSans-OFL.txt', 'IBMPlexMono-Regular.ttf', 'IBMPlexMono-OFL.txt'):
        shutil.copyfile(os.path.join(sp.FONTS, f), os.path.join(DIR, 'Document Fonts', f))
    shutil.copyfile(os.path.join(sp.DIR, 'snow_page.pdf'), os.path.join(DIR, NAME + '.pdf'))
    zp = os.path.join(sp.DIR, 'snow_indesign.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(DIR):
            for f in sorted(files):
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, sp.DIR))
    print('wrote', DIR, zp)


if __name__ == '__main__':
    main()
