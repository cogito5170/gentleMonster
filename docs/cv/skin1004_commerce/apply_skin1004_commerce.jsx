// apply_skin1004_commerce.jsx — 이력서(.indd, 젠틀몬스터 공간 오브제 판)를 SKIN1004 커머스 디자이너 인턴 내용으로 바꾸는 InDesign 스크립트
//
// 쓰는 법: InDesign 에서 '콘텐츠_디자인_이력서.indd' 를 연 뒤
//   창 > 유틸리티 > 스크립트 → '사용자' 폴더를 오른쪽 클릭 > Finder에서 표시 → 이 파일을 그 폴더에 넣고 패널에서 두 번 클릭.
// 하는 일: 처음 창에서 한 줄 소개 · ABOUT 제목 · KEYWORDS 03 의 안을 고른 뒤, 글자만 바꿉니다
//   (틀 · 글꼴 · 색 · 사진은 그대로, 바꾼 글은 원래 글의 서식을 이어받음).
//   SKILLS 배지 글자를 옆의 툴 이름에 맞춥니다 (Ps · Ai · Id · En · Rh · AI).
//   크기가 어긋난 두 곳을 같은 급에 맞춥니다: KEYWORDS 01 제목(→ 02 제목 크기), SKILLS 제목(→ ABOUT 제목 크기).
//   넘치는 틀만 오른쪽으로 조금 넓힙니다 — 옆 칸(INTERESTS 등)이나 사이드바 1/3 선에 닿기 전까지만.
//   끝에 '젠틀몬스터 · 오브제 · JAJU · VMD' 등 다른 회사 · 직무가 남은 곳을 찾아 알려 줍니다.
//   한 번의 실행 취소(⌘Z)로 되돌릴 수 있고, 같은 폴더에 '…_SKIN1004 COMMERCE.indd' 로 따로 저장합니다(원본 그대로).
// 근거: SKIN1004_CV_proposal.pdf — 크레이버 SKIN1004 커머스 디자이너(체험형 인턴) 공고 + 정혁주_자기소개서.pdf 1~3번.

#target indesign

(function () {
    var SIDE = ["누구나 찾아 쓰도록, 기준부터 정리하는 지원자",
                "핵심 메시지가 한눈에 읽히게 구조화하는 지원자",
                "고객이 먼저 이해할 내용을 분명하게 보여주는 지원자"];
    var ABOUT = [["핵심 메시지를", "한눈에 읽히게 구조화하는 지원자"],
                 ["톤과 그리드를 먼저 정해", "메시지를 정리하는 지원자"],
                 ["고객이 먼저 이해할 내용을", "분명하게 보여주는 지원자"]];
    var KW3 = [["브랜드 일관성", "로고와 색은 화면마다 같게, 상품명 · 특징은 읽히는 순서에 맞춰 둡니다"],
               ["반복과 피드백", "레퍼런스 수집, 화면 제작, 피드백 반영을 4~5회 반복해 완성도를 높입니다"]];

    if (app.documents.length === 0) { alert("먼저 이력서 .indd 를 열어 주세요."); return; }
    var doc = app.activeDocument;

    // ── 안 고르기 ──
    function labels(a) { var o = []; for (var i = 0; i < a.length; i++) o.push((i + 1) + ". " + (a[i] instanceof Array ? a[i].join(" / ") : a[i])); return o; }
    var dlg = app.dialogs.add({name: "SKIN1004 커머스 디자이너 인턴으로 바꾸기", canCancel: true});
    var col = dlg.dialogColumns.add();
    col.staticTexts.add({staticLabel: "한 줄 소개 (사이드바, 이름 아래)"});
    var dSide = col.dropdowns.add({stringList: labels(SIDE), selectedIndex: 0, minWidth: 460});
    col.staticTexts.add({staticLabel: "ABOUT 제목 (2줄)"});
    var dAbout = col.dropdowns.add({stringList: labels(ABOUT), selectedIndex: 0, minWidth: 460});
    col.staticTexts.add({staticLabel: "KEYWORDS 03"});
    var dKw3 = col.dropdowns.add({stringList: labels(KW3), selectedIndex: 0, minWidth: 460});
    col.staticTexts.add({staticLabel: "레이아웃은 그대로이고, 끝나면 '_SKIN1004 COMMERCE' 이름으로 따로 저장합니다."});
    if (!dlg.show()) { dlg.destroy(); return; }
    var side_ = SIDE[dSide.selectedIndex], about = ABOUT[dAbout.selectedIndex], kw3 = KW3[dKw3.selectedIndex];
    dlg.destroy();

    // [찾을 글(여럿이면 차례로 시도 — 젠틀몬스터 판이 먼저, 그 뒤는 자주 · 아더에러 판), 바꿀 글, 옵션]
    // side: "left" 사이드바만 / "right" 오른쪽만, whole: 문단 전체가 그 글일 때만, spaced: 자간 넓은 영문,
    // regex: 찾을 글이 GREP 식, word: 앞뒤에 한글이 붙지 않은 낱말만, optional: 없어도 됨
    var CHANGES = [
        // 사이드바
        [["SPACE OBJECT DESIGNER", "ROUNDING VMD", "VISUAL INTERN"], "COMMERCE DESIGNER", {spaced: true}],
        [["젠틀몬스터 공간 오브제 디자이너", "JAJU 라운딩 VMD 지원", "아더에러 VISUAL 인턴 지원"], "SKIN1004 커머스 디자이너 인턴 지원", {side: "left"}],
        [["오브제가[^\\r]*?지원자", "건축에서\\s*배운\\s*공간감과[^\\r]*?지원자", "한\\s*장면이[^\\r]*?지원자",
          "스쳐\\s*지나가던[^\\r]*?지원자", "분위기를\\s*이미지로[^\\r]*?지원자"], side_, {side: "left", regex: true}],
        // ABOUT
        [["건축에서 배운 감각으로", "일상의 불편에서", "스쳐 지나가던 일상을"], about[0], {side: "right"}],
        [["공간을 디자인하는 지원자", "진열의 가능성을 찾다", "사진으로 관찰하는 건축학도"], about[1], {side: "right"}],
        [["어릴\\s*적\\s*부터의\\s*옷에\\s*대한\\s*관심", "옷에\\s*대한\\s*관심은\\s*건축보다\\s*먼저"], "설계 패널로 익힌 정보 구조화", {regex: true}],
        [["건축으로\\s*배운\\s*공간에[^\\r\\n]*", "건축으로\\s*공간의\\s*크기와[^\\r\\n]*", "평소\\s*찍은\\s*사진과[^\\r\\n]*"],
         "가상 브랜드의 웹페이지와 광고 이미지 제작", {regex: true}],
        [["아트\\s*오브제와[^\\r\\n]*?목표로", "옷과\\s*매장이[^\\r\\n]*?목표로", "촬영과\\s*보정으로[^\\r\\n]*?목표로"],
         "국가와 채널에 맞춘 커머스 소재 제작을 목표로", {regex: true}],
        [["공간의 실내 마감", "건축물의 실내 마감재와 마감 방식", "실내 마감재와 마감 방식", "해외 레퍼런스 리서치"], "레퍼런스 수집 · 분류", {whole: true}],
        [["패션 · 공간"], "패션", {whole: true, optional: true}],
        [["가구와 조명 수집"], "사진 촬영", {whole: true, optional: true}],
        // KEYWORDS — 설명 먼저, 제목은 낱말 단위로
        [["리서치와\\s*분석으로[^\\r\\n]*", "일상의\\s*작은\\s*불편[^\\r\\n]*", "학부\\s*리서치를[^\\r\\n]*"],
         "메인 메시지는 가장 크게, 부가 정보는 중요도에 따라 크기와 위치를 정합니다", {regex: true}],
        [["기획", "일상의 불편", "영어 리서치"], "정보 구조화", {word: true}],
        [["[^\\r\\n]*실현\\s*이전에\\s*시각적으로\\s*확인합니다", "상품\\s*하나보다[^\\r\\n]*", "포토샵\\s*·\\s*일러스트[^\\r\\n]*"],
         "작업 전에 톤과 그리드, 색상과 폰트 기준을 먼저 정하고 배치합니다", {regex: true}],
        [["사전 확인", "공간감", "이미지 보정"], "기준 설정", {word: true}],
        [["스타일을 가리지 않고[^\\r\\n]*"], kw3[1], {regex: true}],
        [["패션에 대한 안목"], kw3[0], {word: true, side: "right"}],
        [["건축학과에서\\s*배운\\s*다양한[^\\r\\n]*", "진열을\\s*바꾸기\\s*전에[^\\r\\n]*", "품목마다\\s*자리를[^\\r\\n]*", "여러\\s*툴을\\s*써\\s*온[^\\r\\n]*"],
         "물품마다 자리를 정해, 누구나 쉽게 찾고 유지할 수 있는 구조를 만듭니다", {regex: true}],
        [["다양한 툴의 사용", "구상을 미리 확인", "툴 습득"], "정리", {word: true}],
        // EDUCATION · EXPERIENCE
        [["(젠틀몬스터|JAJU|아더에러)[^\\r\\n]*?지원"], "SKIN1004 커머스 디자이너 인턴 지원", {side: "right", regex: true}],
        [["(?<![\\d.])2026\\.11(?!\\d)"], "2026.12", {regex: true, optional: true}],
        [["실물\\s*모형\\s*제작[^\\r\\n]*"], "실물 모형 제작 → 문화역서울284 《돌봄의 디자인》 전시", {regex: true}],
        [["창고\\s*수납\\s*정리\\s*구축[^\\r\\n]*"], "창고 물품을 용도 · 빈도별로 정리해 찾는 시간 3분 → 1분 이내", {regex: true}],
        // SKILLS 흐름 줄 — Photoshop · Illustrator 를 맨 앞에
        [["Rhino\\s*\\(3D\\)[^\\r\\n]*", "2D\\s*→\\s*3D[^\\r\\n]*", "RETOUCH\\s*·\\s*GRAPHIC[^\\r\\n]*"],
         "Photoshop → Illustrator → InDesign → AI → Rhino(3D) → Enscape(렌더)", {regex: true}]
    ];
    // SKILLS: 툴 이름 → 배지 글자
    var BADGE = {"Photoshop": "Ps", "Illustrator": "Ai", "InDesign": "Id", "Enscape": "En", "Rhino": "Rh", "AI": "AI"};

    function esc(s) { return s.replace(/([\\^$.*+?()\[\]{}|~])/g, "\\$1"); }
    function pattern(src, opt) {
        var p;
        if (opt.regex) p = src;
        else if (opt.spaced) {
            var chars = src.replace(/ /g, "").split(""), parts = [];
            for (var i = 0; i < chars.length; i++) parts.push(esc(chars[i]));
            p = parts.join("\\s*");
        } else p = esc(src).replace(/ +/g, "\\s+");
        if (opt.word) p = "(?<![\\x{AC00}-\\x{D7A3}])" + p + "(?![\\x{AC00}-\\x{D7A3}])";
        return opt.whole ? "^\\s*" + p + "\\s*$" : p;
    }
    function frameOf(t) { try { var f = t.parentTextFrames; return f && f.length ? f[0] : null; } catch (e) { return null; } }
    function side(frame) {
        try {
            var pb = frame.parentPage.bounds, gb = frame.geometricBounds;
            return (gb[1] - pb[1]) < (pb[3] - pb[1]) / 3 - 1 ? "left" : "right";
        } catch (e) { return "right"; }
    }
    // 넘치면 오른쪽으로 넓힘: 사이드바 1/3 선, 페이지 여백, 그리고 같은 높이에 있는 오른쪽 이웃 틀 앞까지만
    function unfit(frame) {
        if (!frame || !frame.overflows) return true;
        var pg = frame.parentPage; if (!pg) return false;
        var pb = pg.bounds, W = pb[3] - pb[1], gb = frame.geometricBounds;
        var limit = side(frame) === "left" ? pb[1] + W / 3 - W * 0.03 : pb[3] - W * 0.03;
        var others = pg.textFrames;
        for (var i = 0; i < others.length; i++) {
            var o = others[i]; if (o === frame) continue;
            var ob = o.geometricBounds;
            if (ob[1] > gb[1] + 1 && ob[0] < gb[2] && ob[2] > gb[0]) limit = Math.min(limit, ob[1] - W * 0.01);
        }
        var step = W / 210;
        while (frame.overflows && gb[3] + step <= limit) { gb = [gb[0], gb[1], gb[2], gb[3] + step]; frame.geometricBounds = gb; }
        return !frame.overflows;
    }
    function grep(p) {
        app.findGrepPreferences = NothingEnum.nothing;
        app.changeGrepPreferences = NothingEnum.nothing;
        app.findChangeGrepOptions.includeMasterPages = false;
        app.findGrepPreferences.findWhat = p;
        return doc.findGrep();
    }
    function one(p) { var f = grep(p); return f.length ? f[0] : null; }
    function center(fr) { var g = fr.geometricBounds; return [(g[0] + g[2]) / 2, (g[1] + g[3]) / 2]; }

    var report = [], warn = [];
    function run() {
        for (var i = 0; i < CHANGES.length; i++) {
            var srcs = CHANGES[i][0], dst = CHANGES[i][1], opt = CHANGES[i][2], n = 0, hit = "";
            for (var s = 0; s < srcs.length && n === 0; s++) {
                var found = grep(pattern(srcs[s], opt));
                for (var k = found.length - 1; k >= 0; k--) {
                    var t = found[k], f = frameOf(t);
                    if (opt.side && f && side(f) !== opt.side) continue;
                    var lead = "", trail = "";
                    if (opt.whole) { var c = t.contents, m1 = c.match(/^\s*/), m2 = c.match(/\s*$/); lead = m1 ? m1[0] : ""; trail = m2 ? m2[0] : ""; }
                    t.contents = lead + dst + trail;
                    n++; hit = srcs[s];
                    if (f && !unfit(f)) warn.push("넘침 — 직접 확인: " + dst);
                }
            }
            if (n || !opt.optional) report.push((n ? "✓ " : "✗ 못 찾음 ") + (opt.regex ? dst : (hit || srcs[0]) + "  →  " + dst) + (n > 1 ? "  (" + n + "곳)" : ""));
        }

        // SKILLS 배지: 툴 이름 틀마다 가장 가까운 배지(두 글자) 틀을 찾아 글자를 맞춤
        var frames = [], items = doc.allPageItems;
        for (var a = 0; a < items.length; a++) if (items[a] instanceof TextFrame) frames.push(items[a]);
        var names = [], badges = [];
        for (var b = 0; b < frames.length; b++) {
            var txt = String(frames[b].contents).replace(/^\s+|\s+$/g, ""), first = txt.split(/[\r\n]/)[0].replace(/\s+$/, "");
            if (BADGE.hasOwnProperty(first)) names.push([frames[b], first]);
            else if (/^[A-Z][a-zA-Z]$/.test(txt)) badges.push(frames[b]);
        }
        var fixed = 0, used = {};
        for (var c2 = 0; c2 < names.length; c2++) {
            var ng = names[c2][0].geometricBounds, best = -1, bd = 1e9;
            for (var d = 0; d < badges.length; d++) {
                if (used[d]) continue;
                var bc = center(badges[d]), dy = Math.abs(bc[0] - (ng[0] + 4)), dx = ng[1] - bc[1];
                if (dx <= 0 || dy > 8 || dx > 20) continue;   // 배지는 이름 틀 왼쪽, 같은 줄 근처
                if (dx + dy < bd) { bd = dx + dy; best = d; }
            }
            if (best < 0) continue;
            used[best] = true;
            var want = BADGE[names[c2][1]], tf = badges[best], cur = String(tf.contents).replace(/^\s+|\s+$/g, "");
            if (cur !== want) { tf.texts[0].contents = String(tf.contents).replace(cur, want); fixed++; }
        }
        report.push(names.length && badges.length ? "✓ SKILLS 배지: " + fixed + "곳 고침 (툴 이름 " + names.length + "개 확인)" : "✗ SKILLS 배지를 찾지 못함 — 직접 바꿔 주세요: Ps · Ai · Id · En · Rh · AI");

        // 같은 급 크기 맞추기
        var k1 = one("(?<![\\x{AC00}-\\x{D7A3}])정보\\s+구조화(?![\\x{AC00}-\\x{D7A3}])"), k2 = one("(?<![\\x{AC00}-\\x{D7A3}])기준\\s+설정(?![\\x{AC00}-\\x{D7A3}])");
        if (k1 && k2 && k1.pointSize !== k2.pointSize) { k1.pointSize = k2.pointSize; report.push("✓ KEYWORDS 01 제목 크기 → " + k2.pointSize + "pt (02 제목과 같게)"); }
        var sk = one("^S\\s*K\\s*I\\s*L\\s*L\\s*S$"), ab = one("^A\\s*B\\s*O\\s*U\\s*T$");
        if (sk && ab && sk.pointSize !== ab.pointSize) { sk.pointSize = ab.pointSize; report.push("✓ SKILLS 제목 크기 → " + ab.pointSize + "pt (ABOUT 제목과 같게)"); }

        // 남은 다른 회사 · 직무 언급
        var left = grep("젠틀몬스터|GENTLE\\s*MONSTER|오브제|S\\s*P\\s*A\\s*C\\s*E\\s+O\\s*B\\s*J\\s*E\\s*C\\s*T|JAJU|자주\\s*라운딩|라운딩|VMD|블루엘리펀트|BLUE\\s*ELEPHANT|아더에러|ADERERROR|PROTEAN|KREAM");
        for (var r = 0; r < left.length; r++) {
            var para = "";
            try { para = left[r].paragraphs[0].contents.replace(/[\r\n]+/g, " "); } catch (e) {}
            warn.push("남은 언급 — SKIN1004 지원서에서 빼 주세요: " + para.substring(0, 60));
        }
        app.findGrepPreferences = NothingEnum.nothing;
        app.changeGrepPreferences = NothingEnum.nothing;
    }
    app.doScript(run, ScriptLanguage.JAVASCRIPT, undefined, UndoModes.ENTIRE_SCRIPT, "SKIN1004 커머스 디자이너 인턴 내용으로 바꾸기");

    var saved = "";
    try {
        if (doc.saved) {
            var base = doc.fullName.fsName.replace(/\.indd$/i, "").replace(/_(GENTLE MONSTER OBJECT|ADERERROR VISUAL|SKIN1004 COMMERCE)$/i, "");
            var p = base + "_SKIN1004 COMMERCE.indd";
            doc.save(new File(p));
            saved = "\n\n저장: " + p;
        } else { saved = "\n\n(저장되지 않은 문서라 따로 저장하지 않았습니다 — 다른 이름으로 저장해 주세요.)"; }
    } catch (e) { saved = "\n\n저장하지 못했습니다: " + e; }
    alert(report.join("\n") + (warn.length ? "\n\n" + warn.join("\n") : "") + saved);
})();
