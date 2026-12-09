"""TEKTON 모바일 웹 시안: 사용자의 화면(mobile_source.jpg) 아래 빈 크림색 영역에
Royal Fern 사례처럼 '용도 한 줄 · 제품명 · 설명 두 줄' 문구를 얹어 PDF 로 낸다.
python3 tools/blue_elephant/tekton_mobile.py
"""
import pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/blue_elephant_portfolio/tekton'
W, H = 632, 1156            # 원본 이미지 px
CX = (82 + 541) / 2         # 사진 틀 가운데
TOP = 897                   # 사진 아래 크림색 영역 시작

EYEBROW = 'FOR HOME &amp; EVERYDAY PLAY'
TITLE = 'WAVE CONTROLLER'
DESC = ['Bold wave pattern &amp; precise control,', 'made to bring a little joy to your every day']

def line(txt, y, size, weight, track, color='#141414', sx=0.9):
    return (f'<div class="l" style="top:{y}px;font-size:{size}px;font-weight:{weight};'
            f'letter-spacing:{track}em;color:{color}"><span style="transform:scaleX({sx})">{txt}</span></div>')

body = ''.join([
    line(EYEBROW, TOP + 72, 15.5, 400, 0.06),
    line(TITLE, TOP + 96, 30, 400, 0.02),
    line(DESC[0], TOP + 141, 13.5, 400, 0.01, '#2a2a2a', 0.95),
    line(DESC[1], TOP + 159, 13.5, 400, 0.01, '#2a2a2a', 0.95),
])

html = f'''<!doctype html><meta charset="utf-8"><style>
@page{{size:{W}px {H}px;margin:0}}
html,body{{margin:0}}
.sheet{{position:relative;width:{W}px;height:{H}px;overflow:hidden;
  background:url(mobile_source.jpg) 0 0/{W}px {H}px no-repeat}}
.l{{position:absolute;left:{CX - 230}px;width:460px;text-align:center;
  font-family:Inter;line-height:1;white-space:nowrap}}
.l span{{display:inline-block;transform-origin:50% 50%}}
</style><body><div class="sheet">{body}</div></body>'''
(OUT / 'mobile_text.html').write_text(html)
subprocess.run(['/opt/node22/bin/node', str(ROOT / 'tools/p1_layout/print_pdf.mjs'),
                str(OUT / 'mobile_text.html'), str(OUT / 'tekton_mobile.pdf'),
                str(OUT / 'tekton_mobile')], check=True)
