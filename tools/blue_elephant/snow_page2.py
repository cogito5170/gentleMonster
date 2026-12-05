"""블루엘리펀트 포트폴리오 — B612 제안 2쪽 (폴더 이름은 snow 그대로): 앱을 켜자마자 뜨는 전면 광고 → 홈 상단 배너 (1920 × 1080 pt).

  python3 tools/blue_elephant/snow_page2.py   ->  docs/blue_elephant_portfolio/snow/snow_page2.pdf · snow_page2.png

사용자: "(변경_제안.ai) 일러스트 파일이 완성된 폼이다. 제안 2페이지를 제작하고자 한다. 어플을 실행하면 2번 페이지의 광고가 뜨고, 1번의 홈 화면이 나온다.
유저 입장에서 어플을 키자마자 광고가 나오는 것과 5초 동안 스킵을 하지 못한다는 점이 불편했다. 이를 해결하고자 상단에 배너를 만들고 광고가 뜨게 수정하였다.
완성된 폼에 맞추어 제안 2페이지를 제작해라. pdf 파일로 보내라."
폼(p2/form_page1.ai, 사용자가 일러스트레이터에서 완성한 1쪽)에서 잰 자리를 그대로 쓴다(pt = px):
  제목 'Proposal.' x 97 · 위 50 (Arial Bold 약 114pt), 부제 y 169 (Arial 약 18pt, 넓은 자간)
  'Before' x 107 · 'After' x 496 · 위 242 (Arial Bold 약 52pt), 부제 이탤릭 y 302 (약 20pt)
  휴대폰 화면 304 × 659, x 107 · 496, y 344, 둥근 모서리 · 흰 바탕, 사이 화살표(→) x 437 · y 639
  오른쪽 단 머리 x 972 · 위 238 (약 48pt), 부제 이탤릭 y 293, 내용 줄 y 334–500, 가는 선 y 541 (x 958–1762, #DADADA)
  'Why' x 962 · 위 578 (약 41pt), 항목 01 · 02 · 03 의 위 662 · 767 · 872 (번호 18pt 회색, 제목 Arial Bold 약 27pt, 본문 약 21pt 회색)
  바탕 #F5F5F5, 강조 하늘색 #26B8E0 (1쪽 번호 원과 같음)
글자 크기는 폼의 낱말 폭으로 잰 값(제목 90.4 · Before 42.4 · 오른쪽 머리 39 · Why 33.4 · 항목 제목 21.4 · 본문 17.9 · 부제 15 / 자간 1.6 · 이탤릭 16.5). Arial 이 이 환경에 없어 같은 폭의 Liberation Sans 로 그렸다 — 일러스트레이터에서 열면 Arial 로 맞추면 된다.
화면 그림은 사용자가 보낸 화면 캡처(p2/launch_ad.jpg · home_before.jpg · home_banner.jpg).
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../..'))
DIR = os.path.join(REPO, 'docs/blue_elephant_portfolio/snow')
SRC = os.path.join(DIR, 'p2')
TMP = os.path.join(REPO, 'out/blue_elephant')
PRINT = os.path.join(REPO, 'tools/p1_layout/print_pdf.mjs')
LIB = '/usr/share/fonts/truetype/liberation'
W, H = 1920, 1080
INK, GREY, MUTE, BG, RULE, ACCENT = '#1E1E1E', '#6B6B6B', '#9A9A9A', '#F5F5F5', '#DADADA', '#26B8E0'
PX, PY, PW, PHH = (107, 496), 344, 304, 659        # 휴대폰 화면 자리 (폼과 같음)
K = PW / 924                                       # 화면 캡처(924 × 2000) px → 쪽 pt

STEPS = [  # 오른쪽 '실행 흐름' — (그림, 영어, 한국어, 표시)
    ('Before', [('launch_ad', 'Full-screen ad', '5초 스킵 불가', 'mk'), ('home_before', 'Home', '홈', '')]),
    ('After', [('home_banner', 'Home + banner', '홈 + 상단 배너 광고', 'on')]),
]
WHY = [('01', 'Home comes first (Launch)',
        'Opening the app no longer starts with a full-screen ad. The home screen comes first, so users reach what they came for straight away.'),
       ('02', 'No forced wait (5-second skip)',
        'The full-screen ad could not be skipped for five seconds. As a banner at the top, it never blocks the screen or makes anyone wait.'),
       ('03', 'The ad stays in view (Top banner)',
        'The same 18 Pro ad now sits at the top of home, the first thing seen on every visit, and opens with a single tap.')]


def src(name):
    return f"file://{os.path.join(SRC, name + '.jpg')}"


def phone(x, name, mark=None):
    o = f"<div class='ph' style='left:{x}px;top:{PY}px;width:{PW}px;height:{PHH}px'><img src='{src(name)}'></div>"
    if mark == 'skip':      # 전면 광고의 '4 건너뛰기' — 5초 동안 누를 수 없는 단추 (점선, 1쪽의 Before 표시와 같음)
        bx, by, bw, bh = x + 722 * K, PY + 128 * K, 182 * K, 66 * K
        o += f"<div class='mk' style='left:{bx - 4:.1f}px;top:{by - 4:.1f}px;width:{bw + 8:.1f}px;height:{bh + 8:.1f}px'></div>"
    if mark == 'banner':    # 홈 위의 배너 (하늘색 실선 + 번호, 1쪽의 After 표시와 같음)
        bh = 198 / 975 * PHH
        o += f"<div class='mk on' style='left:{x}px;top:{PY}px;width:{PW}px;height:{bh:.1f}px;border-radius:18px 18px 6px 6px'></div>"
        o += f"<span class='num' style='left:{x + PW - 13}px;top:{PY - 11}px'>1</span>"
    return o


def page():
    o = ["<p class='title'>Proposal 02.</p>",
         "<p class='sub'>Proposed to B612 — App launch ad</p>"]
    for i, (label, sub, name, mark) in enumerate((('Before', 'Ad on launch · no skip for 5 s', 'launch_ad', 'skip'),
                                                  ('After', 'Ad as a top banner', 'home_banner', 'banner'))):
        x = PX[i]
        o += [f"<p class='h2' style='left:{x}px;top:242px'>{label}</p>",
              f"<p class='date' style='left:{x + 2}px;top:302px'>{sub}</p>",
              phone(x, name, mark)]
    o.append("<p class='arrow' style='left:437px;top:633px'>→</p>")
    # 오른쪽 단 — 실행 흐름 (1쪽 'New icons' 자리)
    o += ["<p class='h2 r' style='left:972px;top:238px'>Launch flow</p>",
          "<p class='date' style='left:974px;top:293px'>Screens between opening the app and the home screen</p>"]
    tw, th, ty = 56, 121, 334                      # 작은 화면 (휴대폰 비율)
    x = 972
    for gi, (group, steps) in enumerate(STEPS):
        o.append(f"<p class='grp' style='left:{x}px;top:{ty + th / 2 - 12}px'>{group}</p>")
        x += 92
        for si, (name, en, ko, mk) in enumerate(steps):
            o += [f"<div class='th{' dim' if mk == 'mk' else ''}' style='left:{x}px;top:{ty}px;width:{tw}px;height:{th}px'><img src='{src(name)}'></div>",
                  f"<p class='ien' style='left:{x + tw + 14}px;top:{ty + 34}px'>{en}</p>",
                  f"<p class='iko' style='left:{x + tw + 14}px;top:{ty + 60}px'>{ko}</p>"]
            if mk == 'on':
                o.append(f"<span class='num' style='left:{x + tw - 12}px;top:{ty - 10}px'>1</span>")
            x += tw + 14 + 150
            if si < len(steps) - 1:
                o.append(f"<p class='arrow s' style='left:{x - 34}px;top:{ty + th / 2 - 17}px'>→</p>")
        if gi == 0:
            o.append(f"<div class='vr' style='left:{x - 10}px;top:{ty}px;height:{th}px'></div>")
            x += 30
    o.append(f"<p class='cnt' style='left:972px;top:{ty + th + 22}px'>1 screen before home &nbsp;→&nbsp; home first</p>")
    o.append(f"<div class='rule' style='left:958px;top:541px;width:804px'></div>")
    # Why
    o.append("<p class='h2 w' style='left:962px;top:578px'>Why</p>")
    for i, (n, h, t) in enumerate(WHY):
        y = 662 + i * 105
        o += [f"<p class='wn' style='left:962px;top:{y + 5}px'>{n}</p>",
              f"<p class='wh' style='left:1002px;top:{y}px'>{h}</p>",
              f"<p class='wb' style='left:1002px;top:{y + 34}px'>{t}</p>"]
    return ''.join(o)


CSS = f"""
@font-face{{font-family:Arial;font-weight:400;src:url('file://{LIB}/LiberationSans-Regular.ttf')}}
@font-face{{font-family:Arial;font-weight:700;src:url('file://{LIB}/LiberationSans-Bold.ttf')}}
@font-face{{font-family:Arial;font-style:italic;src:url('file://{LIB}/LiberationSans-Italic.ttf')}}
@page{{size:{W}pt {H}pt;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
html{{zoom:{4 / 3}}}
.sheet{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{BG};font-family:Arial,sans-serif}}
.sheet>*{{position:absolute;white-space:nowrap}}
.title{{left:97px;top:50px;font-size:90.4px;line-height:127.5px;font-weight:700;color:{INK};letter-spacing:-1px}}
.sub{{left:102px;top:169px;font-size:15px;line-height:20px;color:{GREY};letter-spacing:1.6px}}
.h2{{font-size:42.4px;line-height:59px;font-weight:700;color:{INK}}}.h2.r{{font-size:39px;line-height:54px}}.h2.w{{font-size:33.4px;line-height:46px}}
.date{{font-size:16.5px;line-height:22px;font-style:italic;color:{GREY}}}
.ph{{border-radius:16px;overflow:hidden;background:#fff}}.ph img,.th img{{width:100%;height:100%;display:block;object-fit:cover;object-position:top}}
.th{{border-radius:8px;overflow:hidden;background:#fff;box-shadow:0 0 0 1px #E2E2E2}}.th.dim{{opacity:.6}}
.mk{{border:2px dashed {MUTE};border-radius:10px}}.mk.on{{border:3px solid {ACCENT};background:rgba(38,184,224,.06)}}
.num{{width:24px;height:24px;border-radius:50%;background:{ACCENT};color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}}
.tag{{width:100px;text-align:right;font-size:13px;font-style:italic;color:{GREY}}}
.arrow{{font-size:56px;line-height:60px;color:#BDBDBD}}.arrow.s{{font-size:30px;line-height:32px}}
.grp{{font-size:16.2px;font-weight:700;color:{INK}}}
.ien{{font-size:16.2px;color:#3A3A3A}}.iko{{font-size:12.5px;color:{MUTE};font-family:'WenQuanYi Zen Hei',sans-serif}}
.vr{{width:1px;background:{RULE}}}
.cnt{{font-size:15px;font-style:italic;color:{GREY}}}
.rule{{height:1px;background:{RULE}}}
.wn{{font-size:15.5px;line-height:20.6px;color:{MUTE}}}
.wh{{font-size:21.4px;line-height:29.8px;font-weight:700;color:{INK}}}
.wb{{width:760px;white-space:normal;font-size:17.9px;line-height:21.6px;color:{GREY}}}
"""


def main():
    os.makedirs(TMP, exist_ok=True)
    h = os.path.join(TMP, 'snow_page2.html')
    with open(h, 'w', encoding='utf-8') as f:
        f.write(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>B612 proposal 2</title><style>{CSS}</style></head>"
                f"<body><div class='sheet'>{page()}</div></body></html>")
    subprocess.run(['node', PRINT, h, os.path.join(DIR, 'snow_page2.pdf'), os.path.join(TMP, 'snow_page2')], check=True)
    from PIL import Image
    Image.open(os.path.join(TMP, 'snow_page2_1.png')).resize((W, H)).save(os.path.join(DIR, 'snow_page2.png'))


if __name__ == '__main__':
    main()
