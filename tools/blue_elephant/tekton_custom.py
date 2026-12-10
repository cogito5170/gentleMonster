"""TEKTON 'OWN CUSTOM' 제품 페이지 문구 3안 (Royal Fern 제품 화면 배치) -> PDF 3쪽.
python3 tools/blue_elephant/tekton_custom.py
원본 custom_source.jpg 를 손본다(그리지 않음): 왼쪽 5px 앱 테두리를 잘라내고,
사용자의 제목 'OWN CUSTOME' 에서 철자 오류인 끝 글자 E 를 지운 뒤 가운데로 다시 맞춘다.
그 위아래에 용도 한 줄과 설명 두 줄을 얹는다.
"""
import pathlib, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/blue_elephant_portfolio/tekton'
BG = (246, 243, 236)

src = Image.open(OUT / 'custom_source.jpg').convert('RGB')
im = src.crop((6, 0, src.width, src.height))           # 1024 x 524
W, H = im.size
title = im.crop((137, 80, 357, 113))                    # OWN CUSTOM (E 는 x 363~375)
im.paste(BG, (130, 78, 390, 115))
im.paste(title, (137 + 10, 80))                         # 가운데(약 256)로
im.save(OUT / 'custom_base.png')
CX = 256

OPTIONS = [
    ('A', "FOR PLAY THAT'S ALL YOURS", ['Choose your own pattern &amp; color,', 'made for the way you play']),
    ('B', 'FOR PARENTS &amp; KIDS, TOGETHER', ['Design one for each of you,', 'and make every game your own']),
    ('C', 'FOR EVERY STYLE &amp; EVERY DAY', ['Pick a pattern, color &amp; finish', "to make a controller that's truly yours"]),
]

def sheet(eyebrow, desc):
    return (f'<div class="sheet"><div class="t eb">{eyebrow}</div>'
            f'<div class="t d" style="top:122px">{desc[0]}</div>'
            f'<div class="t d" style="top:138px">{desc[1]}</div></div>')

html = f'''<!doctype html><meta charset="utf-8"><style>
@page{{size:{W}px {H}px;margin:0}}
html,body{{margin:0}}
.sheet{{position:relative;width:{W}px;height:{H}px;overflow:hidden;
  background:url(custom_base.png) 0 0/{W}px {H}px no-repeat;break-after:page}}
.t{{position:absolute;left:{CX - 200}px;width:400px;text-align:center;font-family:Inter;
  line-height:1;white-space:nowrap;color:#1a1a1a}}
.eb{{top:63px;font-size:10.5px;font-weight:500;letter-spacing:.09em}}
.d{{font-size:12px;letter-spacing:.01em;color:#2b2b2b}}
</style><body>{''.join(sheet(e, d) for _, e, d in OPTIONS)}</body>'''
(OUT / 'custom_options.html').write_text(html)
subprocess.run(['/opt/node22/bin/node', str(ROOT / 'tools/p1_layout/print_pdf.mjs'),
                str(OUT / 'custom_options.html'), str(OUT / 'tekton_own_custom_ABC.pdf'),
                str(OUT / 'tekton_own_custom')], check=True)
