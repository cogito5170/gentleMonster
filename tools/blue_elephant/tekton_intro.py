"""TEKTON 소개 페이지 (Royal Fern 사례 배치): 왼쪽은 사용자의 휴대폰 화면 그대로,
오른쪽 어두운 면에 소개문 (제목 LIFESTYLE). python3 tools/blue_elephant/tekton_intro.py
원본 intro_source.jpg 의 오른쪽 가이드선(x 904~907)과 위쪽 3px 앱 테두리는 덮는다.
"""
import pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/blue_elephant_portfolio/tekton'
W, H = 1830, 1032
SPLIT = 904                 # 왼쪽(검정) / 오른쪽(어두운 갈색) 경계
PANEL = '#1C1314'
TX = SPLIT + 136            # 사례: 오른쪽 면 너비의 약 14% 안쪽

P1 = ('TEKTON sees play as part of a lifestyle, not just a pastime. Its consoles are designed '
      'to fit naturally into life at home, from a laugh on the sofa to a game between parent and child.')
P2 = ('This became the starting point for the website. My task was to create a warm, minimal '
      'website for TEKTON that shows each product as part of everyday life and lets users '
      'explore the whole lineup with ease.')

html = f'''<!doctype html><meta charset="utf-8"><style>
@page{{size:{W}px {H}px;margin:0}}
html,body{{margin:0}}
.sheet{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000}}
.left{{position:absolute;left:0;top:3px;width:{SPLIT}px;height:{H-3}px;
  background:url(intro_source.jpg) 0 -3px/{W}px {H}px no-repeat}}
.right{{position:absolute;left:{SPLIT}px;top:0;right:0;bottom:0;background:{PANEL}}}
.t{{position:absolute;left:{TX}px;font-family:Inter;color:#F4F1EA;white-space:nowrap;line-height:1}}
.p{{position:absolute;left:{TX}px;width:690px;font-family:Inter;font-size:19.5px;
  line-height:1.38;letter-spacing:.005em}}
</style><body><div class="sheet"><div class="left"></div><div class="right"></div>
<div class="t" style="top:86px;font-size:64px;font-weight:400;letter-spacing:.02em">LIFESTYLE</div>
<div class="t" style="top:168px;font-size:33px;font-weight:400;letter-spacing:.02em">TEKTON GAME CONSOLE</div>
<div class="t" style="top:240px;font-size:17px;font-weight:500;letter-spacing:.04em">WEBSITE DESIGN</div>
<div class="t" style="top:267px;font-size:17px;font-weight:500;letter-spacing:.04em">ONLINE STORE</div>
<div class="p" style="top:692px;color:#F4F1EA">{P1}</div>
<div class="p" style="top:845px;color:#5A5050">{P2}</div>
</div></body>'''
(OUT / 'intro_page.html').write_text(html)
subprocess.run(['/opt/node22/bin/node', str(ROOT / 'tools/p1_layout/print_pdf.mjs'),
                str(OUT / 'intro_page.html'), str(OUT / 'tekton_intro.pdf'),
                str(OUT / 'tekton_intro')], check=True)
