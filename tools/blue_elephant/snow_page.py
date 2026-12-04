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


def img(name):
    return f"file://{os.path.join(DIR, name + '.png')}"


def page():
    phones = ''
    for i, (key, label) in enumerate((('before', 'Before'), ('after', 'After'))):
        x = 190 + i * 320
        phones += (f"<div class='ph' style='left:{x}px;top:404px'><img src='{img(key)}'></div>"
                   f"<p class='cap' style='left:{x}px;top:{404 + 580 + 14}px'>{label}</p>")
    icons = ''
    for i, (key, en, ko) in enumerate(ICONS):
        r, c = divmod(i, 3)
        x, y = 975 + c * 190, 282 + r * 180
        icons += (f"<div class='ic' style='left:{x}px;top:{y}px'><img src='{img(key)}'></div>"
                  f"<p class='ien' style='left:{x - 20}px;top:{y + 122}px'>{en}</p>"
                  f"<p class='iko' style='left:{x - 20}px;top:{y + 146}px'>{ko}</p>")
    pts = ''.join(f"<div class='pt' style='top:{752 + i * 82}px'><b>{n}</b><div><p class='pth'>{h}</p><p class='ptb'>{t}</p></div></div>"
                  for i, (n, h, t) in enumerate(POINTS))
    return f"""
<p class='ghost'>Proposal.</p><p class='title'>Proposal.</p>
<p class='sub'>Proposed to SNOW — Home screen icon redesign</p>
<div class='side'><span>{PAGE}</span><i></i><span>Proposal</span></div>
<p class='h2' style='left:190px;top:318px'>Home screen</p>
<p class='date' style='left:192px;top:366px'>SNOW app &nbsp;|&nbsp; Before — After</p>
{phones}
<p class='h2' style='left:970px;top:160px'>New icons</p>
<p class='date' style='left:972px;top:210px'>An icon set for the home grid</p>
{icons}
<p class='h2 s' style='left:970px;top:700px'>Why</p>
{pts}"""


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
.sub{{left:234px;top:262px;font-size:15px;color:{GREY};letter-spacing:.3px;display:none}}
.side{{left:24px;top:470px;width:16px;display:flex;flex-direction:column;align-items:center;gap:12px}}
.side span{{writing-mode:vertical-rl;transform:rotate(180deg);font-family:Mono,monospace;font-size:12px;letter-spacing:1px;color:#9A9A9A}}
.side i{{width:12px;height:1px;background:#BDBDBD}}
.h2{{font-size:36px;font-weight:700;color:{INK};line-height:1}}.h2.s{{font-size:28px}}
.date{{font-size:14.5px;font-style:italic;color:{GREY}}}
.ph{{width:268px;height:580px;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 0 0 1px #DDDDDD,0 18px 40px rgba(0,0,0,.08)}}
.ph img{{width:100%;height:100%;display:block}}
.cap{{font-size:20px;font-weight:700;color:{INK};letter-spacing:.2px}}
.ic{{width:112px;height:112px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 1px #E2E2E2}}
.ic img{{width:120px;height:120px;margin:-4px;display:block;object-fit:cover}}
.ien{{width:152px;text-align:center;font-size:15px;color:#3A3A3A}}
.iko{{width:152px;text-align:center;font-size:12.5px;color:#9A9A9A;font-family:'WenQuanYi Zen Hei',sans-serif}}
.pt{{left:970px;display:flex;gap:18px;white-space:normal;width:760px}}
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
