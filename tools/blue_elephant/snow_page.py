"""블루엘리펀트 포트폴리오 — Resume 앞 쪽: 스노우(SNOW) 앱 홈 아이콘 제안 (1920 × 1080 pt, Resume 쪽과 같은 무드).

  python3 tools/blue_elephant/snow_page.py   ->  docs/blue_elephant_portfolio/snow/snow_page.pdf · snow_page.png

사용자: "Resume 페이지의 앞 페이지에 위치할 페이지를 제작 중이다. 스노우에게 어플을 다음과 같이 변경할 것을 제시한다.
이를 Resume 페이지와 무드가 맞도록 수정한 후 pdf로 제시하라."
바탕: 사용자 시안(source_proposal.jpg) — Before · After 홈 화면, 새 아이콘 다섯(고화질 모드 · 템플릿 · 원터치 체형보정 · 미래2세 리턴즈 · 나만의 이모티콘), 'Proposed to SNOW'.
무드: Resume 쪽과 같게 — 밝은 회색 #F5F5F5, 옅은 큰 제목 위 진한 제목, 산세리프 굵은 머리 · 이탤릭 회색 부제 · 회색 본문, 왼쪽 세로 'P/ nn | 이름'.
화면 · 아이콘은 사용자 시안에서 잘라 낸 그림(해상도 그대로). 무엇을 바꿨는지 설명 글은 시안에서 읽은 것 — 사용자 확인 필요.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../..'))
FONTS = os.path.join(REPO, 'tools/p1_layout/fonts')
DIR = os.path.join(REPO, 'docs/blue_elephant_portfolio/snow')
TMP = os.path.join(REPO, 'out/blue_elephant')
PRINT = os.path.join(REPO, 'tools/p1_layout/print_pdf.mjs')
W, H = 1920, 1080
PAGE = 'P/ 02'
INK, GREY, LIGHT, BG = '#1E1E1E', '#6B6B6B', '#E4E4E4', '#F5F5F5'

ICONS = [('icon_hq', 'High Quality', '고화질 모드'), ('icon_template', 'Template', '템플릿'),
         ('icon_body', 'One-touch Body', '원터치 체형보정'), ('icon_baby', 'Future Baby', '미래2세 리턴즈'),
         ('icon_emoji', 'My Emoticon', '나만의 이모티콘')]
POINTS = [('01', 'From symbol to result', 'Generic glyphs become photo thumbnails, so each menu shows what it makes before the tap.'),
          ('02', 'One visual language', 'The grid now speaks in the same photographic tone as the trend cards below it.'),
          ('03', 'Same layout, less to learn', 'Grid, labels and order stay as they are — only the icons change.')]


def rounded_icon(name, size=416, inset=4, radius=0.23):
    """아이콘 잘라 낸 그림의 회색 모서리를 덜어 내고 둥근 모서리를 투명으로 구워 넣는다(PDF · InDesign 이 같게)."""
    from PIL import Image, ImageDraw
    src = os.path.join(DIR, name + '.png')
    out = os.path.join(DIR, name + '_r.png')
    im = Image.open(src).convert('RGB')
    w, h = im.size
    s = min(w, h) - 2 * inset
    im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=int(size * 4 * radius), fill=255)
    im.putalpha(m.resize((size, size), Image.LANCZOS))
    im.save(out)
    return name + '_r'


def img(name):
    return f"file://{os.path.join(DIR, name + '.png')}"


# 바뀐 칸: 원본 화면(371 × 804) 안의 아이콘 가운데 px — 아이콘 번호(ICONS 순서)와 짝
CHANGED = [(322, 214), (231, 295), (140, 377), (231, 214), (322, 295)]   # 고화질 · 템플릿 · 체형보정 · 미래2세 · 이모티콘
ACCENT = '#00B8E0'                                                      # SNOW 앱의 하늘색
# 격자 (Resume 쪽과 같은 두 단): 왼쪽 단 x 208 · 오른쪽 단 x 970, 머리 줄 y 330 · 내용 윗선 y 410 · 아랫선 y 970
LX, RX, HEAD, TOP, BOT = 208, 970, 330, 410, 970
PHH = BOT - TOP                                                         # 화면 높이 560
PW = round(PHH * 371 / 804)                                             # 화면 폭 258 (원본 비율)
PX = (LX, LX + PW + 72)
ICON, ISTEP = 104, 148                                                  # 아이콘 다섯을 한 줄로


def marks(x0, after):
    k = PW / 371
    o = ''
    for n, (cx, cy) in enumerate(CHANGED, 1):
        bx, by = x0 + (cx - 44) * k, TOP + (cy - 30) * k
        o += f"<div class='mk{' on' if after else ''}' style='left:{bx:.1f}px;top:{by:.1f}px;width:{88 * k:.1f}px;height:{76 * k:.1f}px'></div>"
        if after:
            o += f"<span class='num sm' style='left:{bx + 88 * k - 8:.1f}px;top:{by - 8:.1f}px'>{n}</span>"
    return o


def page():
    o = ["<p class='ghost'>Proposal.</p><p class='title'>Proposal.</p>",
         "<p class='sub'>Proposed to SNOW — SNOW app home screen</p>",
         f"<div class='side'><span>{PAGE}</span><i></i><span>Proposal</span></div>"]
    for i, (key, label, sub) in enumerate((('before', 'Before', 'Generic glyphs'), ('after', 'After', 'Photo thumbnails'))):
        x = PX[i]
        o += [f"<p class='h2' style='left:{x}px;top:{HEAD}px'>{label}</p>",
              f"<p class='date' style='left:{x + 2}px;top:{HEAD + 46}px'>{sub}</p>",
              f"<div class='ph{' dim' if i == 0 else ''}' style='left:{x}px;top:{TOP}px;width:{PW}px;height:{PHH}px'><img src='{img(key)}'></div>",
              marks(x, i == 1)]
    o.append(f"<p class='arrow' style='left:{PX[0] + PW + 22}px;top:{TOP + PHH / 2 - 22}px'>→</p>")
    # 오른쪽 단 — New icons (머리 · 아이콘 줄은 왼쪽과 같은 높이)
    o += [f"<p class='h2' style='left:{RX}px;top:{HEAD}px'>New icons</p>",
          f"<p class='date' style='left:{RX + 2}px;top:{HEAD + 46}px'>Five tiles, numbered as on the After screen</p>"]
    for i, (key, en, ko) in enumerate(ICONS):
        x = RX + i * ISTEP
        o += [f"<div class='ic' style='left:{x}px;top:{TOP}px'><img src='{img(rounded_icon(key))}'></div>",
              f"<span class='num' style='left:{x + ICON - 12}px;top:{TOP - 10}px'>{i + 1}</span>",
              f"<p class='ien' style='left:{x - 20}px;top:{TOP + ICON + 14}px'>{en}</p>",
              f"<p class='iko' style='left:{x - 20}px;top:{TOP + ICON + 37}px'>{ko}</p>"]
    # Why — 위는 아이콘 이름 아래, 마지막 줄 바닥은 화면 아랫선(BOT)에 맞춤
    o.append(f"<p class='h2 s' style='left:{RX}px;top:{BOT - 300}px'>Why</p>")
    for i, (n, h, t) in enumerate(POINTS):
        o.append(f"<div class='pt' style='left:{RX}px;top:{BOT - 246 + i * 88}px'><b>{n}</b><div><p class='pth'>{h}</p><p class='ptb'>{t}</p></div></div>")
    o.append(f"<div class='rule' style='left:{RX}px;top:{BOT - 322}px;width:{4 * ISTEP + ICON}px'></div>")
    return ''.join(o)


CSS = f"""
@font-face{{font-family:Inst;font-weight:400;src:url('file://{FONTS}/InstrumentSans-Regular.ttf')}}
@font-face{{font-family:Inst;font-weight:700;src:url('file://{FONTS}/InstrumentSans-Bold.ttf')}}
@font-face{{font-family:Mono;src:url('file://{FONTS}/IBMPlexMono-Regular.ttf')}}
@page{{size:{W}pt {H}pt;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
html{{zoom:{4 / 3}}}
.sheet{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{BG};font-family:Inst,sans-serif}}
.sheet>*{{position:absolute;white-space:nowrap}}
.ghost{{left:176px;top:62px;font-size:168px;font-weight:700;color:{LIGHT};transform:scaleX(.74);transform-origin:0 0;line-height:1}}
.title{{left:230px;top:150px;font-size:92px;font-weight:700;color:{INK};letter-spacing:-1px;line-height:1}}
.sub{{left:234px;top:262px;font-size:15px;color:{GREY};letter-spacing:.3px}}
.side{{left:24px;top:470px;width:16px;display:flex;flex-direction:column;align-items:center;gap:12px}}
.side span{{writing-mode:vertical-rl;transform:rotate(180deg);font-family:Mono,monospace;font-size:12px;letter-spacing:1px;color:#9A9A9A}}
.side i{{width:12px;height:1px;background:#BDBDBD}}
.h2{{font-size:36px;font-weight:700;color:{INK};line-height:1}}.h2.s{{font-size:28px}}
.date{{font-size:14.5px;font-style:italic;color:{GREY}}}
.ph{{border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 0 0 1px #DDDDDD,0 18px 40px rgba(0,0,0,.08)}}
.ph img{{width:100%;height:100%;display:block}}
.ph.dim{{opacity:.55;box-shadow:0 0 0 1px #DDDDDD}}
.mk{{border:1.6px dashed #9A9A9A;border-radius:10px}}.mk.on{{border:2.4px solid {ACCENT};background:rgba(0,184,224,.08)}}
.num.sm{{width:18px;height:18px;font-size:10.5px}}
.num{{width:22px;height:22px;border-radius:50%;background:{ACCENT};color:#fff;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;font-family:Inst,sans-serif}}
.arrow{{font-size:44px;color:#BDBDBD;line-height:1}}
.ic{{width:104px;height:104px}}
.ic img{{width:104px;height:104px;display:block}}
.ien{{width:144px;text-align:center;font-size:15px;color:#3A3A3A}}
.iko{{width:144px;text-align:center;font-size:12.5px;color:#9A9A9A;font-family:'WenQuanYi Zen Hei',sans-serif}}
.pt{{display:flex;gap:18px;white-space:normal;width:{4 * ISTEP + ICON}px}}
.rule{{height:1px;background:#DADADA}}
.pt b{{font-family:Mono,monospace;font-weight:400;font-size:13px;color:#9A9A9A;padding-top:3px}}
.pth{{font-size:18px;font-weight:700;color:{INK};margin-bottom:6px}}
.ptb{{font-size:15px;line-height:20px;color:{GREY}}}
"""


def main():
    os.makedirs(TMP, exist_ok=True)
    h = os.path.join(TMP, 'snow_page.html')
    with open(h, 'w', encoding='utf-8') as f:
        f.write(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>SNOW proposal</title><style>{CSS}</style></head>"
                f"<body><div class='sheet'>{page()}</div></body></html>")
    # 1920 × 1080 pt (일러스트레이터에서 1920 × 1080 px) — CSS px 를 4/3 배로 키워 pt 와 맞춘다
    subprocess.run(['node', PRINT, h, os.path.join(DIR, 'snow_page.pdf'), os.path.join(TMP, 'snow_page')], check=True)
    from PIL import Image
    Image.open(os.path.join(TMP, 'snow_page_1.png')).resize((W, H)).save(os.path.join(DIR, 'snow_page.png'))


if __name__ == '__main__':
    main()
