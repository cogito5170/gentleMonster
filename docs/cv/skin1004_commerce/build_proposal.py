"""Gentle Monster 공간 오브제 CV (.indd) -> CRAVER SKIN1004 커머스 디자이너 인턴: proposal sheet (PDF) + Markdown.

    python3 docs/cv/skin1004_commerce/build_proposal.py
    -> docs/cv/skin1004_commerce/SKIN1004_CV_proposal.pdf / .md   (apply_skin1004_commerce.jsx makes these changes in InDesign)

'Now' column = the .indd the applicant sent (콘텐츠_디자인_이력서.indd, its saved page previews = the GM 공간 오브제 판).
Posting = company analysis K0 (claude/gracious-edison-inoq0z:docs/company_analysis/craver/01_scope_posting.md).
Proposed text comes only from the applicant's cover letter for this posting (정혁주_자기소개서.pdf, Q1-Q3).
"""
import html
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TITLE = "이력서 (젠틀몬스터 공간 오브제 판) → SKIN1004 커머스 디자이너 인턴 · 수정 제안"
SUB = ("기준: 크레이버 SKIN1004 커머스 디자이너(체험형 인턴) 공고 · 제안 글은 정혁주_자기소개서.pdf 1~3번에서만 · "
       "레이아웃 · 사진 · 글꼴은 그대로, 글자 수는 지금 칸에 맞게")

POSTING = [
    ("하는 일", "자사몰 · 마켓플레이스 배너 · 썸네일 · 광고 이미지", "ABOUT 제목 · KEYWORDS 01 정보 구조화 · PROFILE 3 커머스 소재"),
    ("하는 일", "기존 디자인을 국가 · 채널 언어와 규격에 맞게 베리에이션", "PROFILE 3 '국가와 채널에 맞춘' · KEYWORDS 03 브랜드 일관성"),
    ("하는 일", "템플릿 · 에셋 정리, 게시 전 문구 · 규격 · 이미지 확인", "한 줄 소개 · KEYWORDS 04 정리 · 경력의 카페 창고 정리 (3분 → 1분)"),
    ("필수", "Photoshop · Illustrator 기본 편집 · 레이아웃", "SKILLS 흐름 줄 맨 앞 · 배지 Ps · Ai 바로잡음"),
    ("필수", "제품 특징 · 혜택을 쉽게 보이게", "KEYWORDS 01 · 02 (메인 메시지 먼저, 기준 먼저)"),
    ("필수", "의도를 설명하고 피드백을 반영해 디벨롭", "KEYWORDS 03 다른 안 '반복과 피드백' · FIVE VISION 04 소통 (그대로)"),
    ("우대", "배너 · 상세 · 광고 이미지 경험 (개인 과제 포함)", "PROFILE 2 가상 브랜드의 웹페이지와 광고 이미지 (TEKTON)"),
    ("우대", "생성형 AI 로 시안 탐색 · 생성 · 보정", "SKILLS 의 AI '이미지 생성 · 편집' (그대로)"),
]

# (zone, place, now, proposal, posting reason, cover-letter source)
CHANGES = [
    ("사이드바", "직무 줄 1", "SPACE OBJECT DESIGNER", "COMMERCE DESIGNER", "공고 직무명", "—"),
    ("사이드바", "직무 줄 2", "젠틀몬스터 공간 오브제 디자이너", "SKIN1004 커머스 디자이너 인턴 지원", "공고 제목", "—"),
    ("사이드바", "한 줄 소개", "오브제가 공간 속에서 하나의 장면이 되게 하려는 지원자", "누구나 찾아 쓰도록, 기준부터 정리하는 지원자",
     "템플릿 · 에셋 정리", "2번 소제목 '누구나 찾아 쓰도록, 기준부터 정리하는 사람'"),
    ("ABOUT", "제목 (2줄)", "건축에서 배운 감각으로 / 공간을 디자인하는 지원자", "핵심 메시지를 / 한눈에 읽히게 구조화하는 지원자",
     "특징 · 혜택을 쉽게", "1번 소제목 '핵심 메시지를 한눈에 읽히게 구조화한 경험'"),
    ("ABOUT", "PROFILE 1", "어릴 적부터의 옷에 대한 관심", "설계 패널로 익힌 정보 구조화", "레이아웃 · 정보 위계",
     "1번 'A1 패널 2장을 구성하며 … 정보 구조화와 운영 기준을 체득'"),
    ("ABOUT", "PROFILE 2", "건축으로 배운 공간에 대한 이해와 구현", "가상 브랜드의 웹페이지와 광고 이미지 제작", "우대 '배너 · 광고 이미지 경험'",
     "3번 '웹페이지와 광고 이미지 제작까지 직접 수행한 개인 가상 프로젝트'"),
    ("ABOUT", "PROFILE 3", "아트 오브제와 가구, 마감재 기획을 목표로", "국가와 채널에 맞춘 커머스 소재 제작을 목표로", "베리에이션 · 커머스 소재",
     "1번 '국가와 채널 규격에 맞춰 변형' · '정확한 커머스 소재 제작'"),
    ("ABOUT", "INTERESTS 3", "공간의 실내 마감", "레퍼런스 수집 · 분류", "시안 탐색", "3번 '레퍼런스를 유형별로 나누고' · '레퍼런스 수집'"),
    ("KEYWORDS", "01 제목 · 설명", "기획 / 리서치와 분석으로 컨셉을 세우고, 하나의 생각을 끝까지 형태로 밀고 갑니다",
     "정보 구조화 / 메인 메시지는 가장 크게, 부가 정보는 중요도에 따라 크기와 위치를 정합니다", "특징 · 혜택을 쉽게",
     "1번 '메인 메시지는 가장 크게 배치하고, 부가 정보는 크기와 위치를 조정해'"),
    ("KEYWORDS", "02 제목 · 설명", "사전 확인 / 모델링, 렌더링, 콜라주를 통해 실현 이전에 시각적으로 확인합니다",
     "기준 설정 / 작업 전에 톤과 그리드, 색상과 폰트 기준을 먼저 정하고 배치합니다", "가이드에 맞춘 제작",
     "1번 '패널의 톤과 그리드를 먼저 정해 작업 기준' · '색상과 폰트의 기준을 고정'"),
    ("KEYWORDS", "03 제목 · 설명", "패션에 대한 안목 / 스타일을 가리지 않고 입어 보며 기른 안목 — 원단 · 디자인 · 색감",
     "브랜드 일관성 / 로고와 색은 화면마다 같게, 상품명 · 특징은 읽히는 순서에 맞춰 둡니다", "규격이 바뀌어도 같은 브랜드로",
     "3번 '브랜드 요소는 화면마다 같게 두고, 정보 요소는 읽히는 순서에 맞춰'"),
    ("KEYWORDS", "04 제목 · 설명", "다양한 툴의 사용 / 건축학과에서 배운 다양한 툴을 바탕으로 작업이 가능합니다",
     "정리 / 물품마다 자리를 정해, 누구나 쉽게 찾고 유지할 수 있는 구조를 만듭니다", "템플릿 · 에셋 정리",
     "2번 '물품마다 자리가 정해지지 않은 구조' · '누구나 쉽게 찾고 그대로 유지할 수 있는 구조'"),
    ("EDUCATION", "마지막 줄", "2026.11  젠틀몬스터 공간 오브제 디자이너 지원", "2026.12  SKIN1004 커머스 디자이너 인턴 지원", "—",
     "다른 회사 이름을 남기지 않음 · 날짜는 실제 지원 달로"),
    ("EXPERIENCE", "인턴 설명 1", "실물 모형 제작 → 문화역서울284 기획전시 《돌봄의 (뒤가 잘림)",
     "실물 모형 제작 → 문화역서울284 《돌봄의 디자인》 전시", "—", "잘린 줄 고침 ('기획전시'를 빼 한 줄에)"),
    ("EXPERIENCE", "카페 설명", "창고 수납 정리 구축 · 테이블 및 식물 재배치로 인한 공간 개선",
     "창고 물품을 용도 · 빈도별로 정리해 찾는 시간 3분 → 1분 이내", "에셋 정리 · 운영",
     "2번 '용도와 사용 빈도에 따라 나누고' · '3분 이상 → 1분 이내'"),
    ("SKILLS", "흐름 줄", "Rhino(3D) → Enscape(렌더) → Photoshop → Illustrator → InDesign → AI",
     "Photoshop → Illustrator → InDesign → AI → Rhino(3D) → Enscape(렌더)", "필수 'Photoshop · Illustrator'", "툴은 그대로, 순서만"),
    ("SKILLS", "배지 글자", "Ac · Rh · En / Ps · Ai · Id (이름과 어긋남)", "Ps · Ai · Id / En · Rh · AI", "필수 툴 배지가 틀리면 바로 보임",
     "스크립트가 이름 옆 배지를 찾아 고침"),
]
ALTS = [
    ("한 줄 소개", ["① 누구나 찾아 쓰도록, 기준부터 정리하는 지원자 (기본 · 2번 소제목)",
                  "② 핵심 메시지가 한눈에 읽히게 구조화하는 지원자 (1번 소제목 — ABOUT 제목 ①과 겹치니 제목은 ②나 ③으로)",
                  "③ 고객이 먼저 이해할 내용을 분명하게 보여주는 지원자 (1번 첫 문장)"]),
    ("ABOUT 제목", ["① 핵심 메시지를 / 한눈에 읽히게 구조화하는 지원자 (기본 · 1번 소제목)",
                   "② 톤과 그리드를 먼저 정해 / 메시지를 정리하는 지원자 (1번 둘째 문단)",
                   "③ 고객이 먼저 이해할 내용을 / 분명하게 보여주는 지원자 (1번 첫 문장 — 한 줄 소개 ③과 겹치지 않게)"]),
    ("KEYWORDS 03", ["① 브랜드 일관성 — 로고와 색은 화면마다 같게, 상품명 · 특징은 읽히는 순서에 맞춰 둡니다 (기본 · 3번)",
                    "② 반복과 피드백 — 레퍼런스 수집, 화면 제작, 피드백 반영을 4~5회 반복해 완성도를 높입니다 (3번 · 필수 '피드백 반영')"]),
]
KEEP = ["이름 · 사진 · 연락처", "INTERESTS 1 · 2 '패션 · 사진 촬영' (사실이고, 이미지 작업과 이어짐)",
        "FIVE VISION 다섯 줄 (04 소통 = 필수 '의도 설명 · 피드백')", "NUMBERS (5 · 7 · 6 · 1)",
        "학력 1–5행", "경력: 인턴 설명 2 '현장 실측 · 모델링 …'", "SKILLS 툴 6종 · 동그라미 칸 순서 · 설명 글"]
CHECK = ["EDUCATION 마지막 줄 날짜 — '2026.12' 로 바꿨습니다. 실제 지원 달이 다르면 그 달로",
         "인턴 기간 '2026.08 – 08' — 한 달이면 '2026.08', 아니면 끝 달",
         "뷰티 · 이커머스 관심은 자기소개서에 없어 넣지 않았습니다 (지어내지 않음)",
         "포트폴리오에 커머스 결과물(배너 · 상세페이지)이 없습니다 — 비율 · 규격 비교 페이지를 넣을지는 따로 정해 주세요",
         "FIVE VISION 은 그대로 두었습니다. 이 공고에 맞춰 바꾸려면 알려 주세요"]


def esc(s):
    return html.escape(s)


def build_html():
    rows = "".join(f"<tr><td class=b>{esc(a)}</td><td class=b>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in POSTING)
    ch = "".join(
        f"<tr><td class=b>{esc(z)}</td><td>{esc(p)}</td><td class=g>{esc(n)}</td><td class=r>{esc(nw)}</td><td>{esc(y)}</td><td class=g>{esc(s)}</td></tr>"
        for z, p, n, nw, y, s in CHANGES)
    alts = "".join(f"<div class=alt><b>{esc(k)}</b><ul>" + "".join(
        f"<li class={'r' if o.startswith('①') else ''}>{esc(o)}</li>" for o in v) + "</ul></div>" for k, v in ALTS)
    keep = "".join(f"<li>{esc(s)}</li>" for s in KEEP)
    chk = "".join(f"<li>{esc(s)}</li>" for s in CHECK)
    css = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans CJK KR','WenQuanYi Zen Hei',sans-serif;color:#1a1a1a;-webkit-print-color-adjust:exact}
.sheet{width:297mm;height:210mm;padding:11mm 12mm;page-break-after:always;overflow:hidden;position:relative}
h1{font-size:14pt;font-weight:700;margin-bottom:1.6mm}
.sub{font-size:7pt;color:#666;margin-bottom:5mm}
h2{font-size:9pt;font-weight:700;margin:3mm 0 1.6mm}
table{width:100%;border-collapse:collapse;font-size:6.6pt;line-height:1.42}
th{text-align:left;font-weight:700;border-bottom:.35mm solid #1a1a1a;padding:1mm 1.4mm 1mm 0}
td{border-bottom:.2mm solid #ddd;padding:1.1mm 1.4mm 1.1mm 0;vertical-align:top}
.b{font-weight:700}.g{color:#777}.r{color:#C0392B;font-weight:700}
.cols{display:flex;gap:10mm;font-size:6.8pt;line-height:1.5}
.cols>div{flex:1}
ul{padding-left:3.5mm}
.alt{font-size:6.8pt;line-height:1.55;margin-bottom:1.6mm}
.alt ul{margin-top:.6mm}
.foot{position:absolute;left:12mm;bottom:7mm;font-size:6pt;color:#999}
li.r{font-weight:400}
"""
    p1 = f"""<div class=sheet><h1>{esc(TITLE)}</h1><div class=sub>{esc(SUB)}</div>
<h2>공고 → 이력서에서 답하는 자리</h2>
<table><tr><th style="width:9%">항목</th><th style="width:38%">공고</th><th>이력서 자리 (제안 반영 후)</th></tr>{rows}</table>
<h2 style="margin-top:6mm">다른 안 — 스크립트를 실행하면 처음 창에서 고릅니다 (빨간 글이 기본)</h2>{alts}
<div class=cols style="margin-top:4mm"><div><h2>그대로 둔 것</h2><ul>{keep}</ul></div>
<div><h2 style="color:#C0392B">확인해 주실 것</h2><ul>{chk}</ul></div></div>
<div class=foot>apply_skin1004_commerce.jsx 가 이 표대로 바꾸고 '…_SKIN1004 COMMERCE.indd' 로 따로 저장합니다 · 1/2</div></div>"""
    p2 = f"""<div class=sheet><h1>바꿀 글</h1><div class=sub>빨간 글 = 바뀐 뒤 · 회색 = 지금 (보내 주신 .indd)</div>
<table><tr><th style="width:7%">구역</th><th style="width:8%">자리</th><th style="width:25%">지금</th><th style="width:25%">제안</th>
<th style="width:12%">공고 근거</th><th>자기소개서 출처</th></tr>{ch}</table>
<div class=foot>정혁주 · SKIN1004 커머스 디자이너 인턴 · 이력서 수정 제안 · 2/2</div></div>"""
    return f"<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{p1}{p2}</body></html>"


def markdown():
    md = ["# " + TITLE, "", SUB, "", "## 공고 → 이력서 자리", "", "| 항목 | 공고 | 이력서 자리 |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in POSTING]
    md += ["", "## 바꿀 글", "", "| 구역 | 자리 | 지금 | 제안 | 공고 근거 | 자기소개서 출처 |", "|---|---|---|---|---|---|"]
    md += [f"| {z} | {p} | {n} | **{b}** | {y} | {s} |" for z, p, n, b, y, s in CHANGES]
    md += ["", "## 다른 안 (스크립트 첫 창에서 선택)", ""]
    for k, opts in ALTS:
        md += [f"- **{k}**"] + [f"  - {o}" for o in opts]
    md += ["", "## 그대로 둔 것", ""] + [f"- {s}" for s in KEEP] + ["", "## 확인해 주실 것", ""] + [f"- {s}" for s in CHECK]
    return "\n".join(md) + "\n"


def main():
    h = HERE / "_proposal.html"
    h.write_text(build_html(), encoding="utf-8")
    pdf = HERE / "SKIN1004_CV_proposal.pdf"
    subprocess.run(["/opt/node22/bin/node", str(ROOT / "tools/p1_layout/print_pdf.mjs"), str(h), str(pdf), str(HERE / "_prev")], check=True)
    h.unlink()
    (HERE / "SKIN1004_CV_proposal.md").write_text(markdown(), encoding="utf-8")
    print(pdf)


if __name__ == "__main__":
    main()
