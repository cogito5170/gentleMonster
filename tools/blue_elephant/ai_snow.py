"""블루엘리펀트 SNOW 제안 쪽 — 일러스트레이터 파일 (1920 × 1080 px).

  python3 tools/blue_elephant/ai_snow.py
    ->  docs/blue_elephant_portfolio/snow/snow_page.svg   (일러스트레이터에서 층별 벡터, 사진은 안에 넣음)
        docs/blue_elephant_portfolio/snow/snow_page_ai.pdf (SVG 를 그대로 찍은 PDF, 1920 × 1080 pt — 일러스트레이터에서 1920 × 1080 px)
순서: snow_page.py 의 HTML(확대 없이) → svg_from_html.py.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import snow_page as sp  # noqa: E402
import svg_from_html  # noqa: E402


def main():
    sp.main()
    css = sp.CSS.replace(f"html{{zoom:{4 / 3}}}", '')
    h = os.path.join(sp.TMP, 'snow_page_ai.html')
    with open(h, 'w', encoding='utf-8') as f:
        f.write(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>SNOW proposal</title><style>{css}</style></head>"
                f"<body><div class='sheet'>{sp.page()}</div></body></html>")
    svg = os.path.join(sp.DIR, 'snow_page.svg')
    svg_from_html.main(h, svg, sp.W, sp.H)
    # 사진을 연결한 판: snow_page_linked/ (snow_page.svg + images/) 와 zip
    import shutil, zipfile
    ld = os.path.join(sp.DIR, 'snow_page_linked')
    if os.path.isdir(ld):
        shutil.rmtree(ld)
    os.makedirs(ld)
    svg_from_html.main(h, os.path.join(ld, 'snow_page.svg'), sp.W, sp.H, linked=True)
    with zipfile.ZipFile(ld + '.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(ld):
            for f in sorted(files):
                z.write(os.path.join(root, f), os.path.relpath(os.path.join(root, f), sp.DIR))
    # 확인용 PDF — SVG 를 1920 × 1080 pt 쪽에 그대로
    body = open(svg, encoding='utf-8').read().split('?>', 1)[1]
    face = (f"@font-face{{font-family:'Instrument Sans';font-weight:400;src:url('file://{sp.FONTS}/InstrumentSans-Regular.ttf')}}"
            f"@font-face{{font-family:'Instrument Sans';font-weight:700;src:url('file://{sp.FONTS}/InstrumentSans-Bold.ttf')}}"
            f"@font-face{{font-family:'IBM Plex Mono';src:url('file://{sp.FONTS}/IBMPlexMono-Regular.ttf')}}"
            "@font-face{font-family:'Pretendard';src:local('WenQuanYi Zen Hei')}")
    h2 = os.path.join(sp.TMP, 'snow_page_svgview.html')
    with open(h2, 'w', encoding='utf-8') as f:
        f.write(f"<!doctype html><html><head><meta charset=utf-8><title>SNOW svg</title><style>{face}@page{{size:{sp.W}pt {sp.H}pt;margin:0}}"
                f"*{{margin:0;padding:0}}.sheet{{width:{sp.W}pt;height:{sp.H}pt;overflow:hidden}}.sheet svg{{display:block;width:{sp.W}pt;height:{sp.H}pt}}"
                f"</style></head><body><div class='sheet'>{body}</div></body></html>")
    subprocess.run(['node', sp.PRINT, h2, os.path.join(sp.DIR, 'snow_page_ai.pdf'), os.path.join(sp.TMP, 'snow_svgview')], check=True)


if __name__ == '__main__':
    main()
