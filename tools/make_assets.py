"""README 그림을 만든다: 배너, 작동 흐름, 스킬 지도. 한국어/영어 x 라이트/다크.

    python3 tools/make_assets.py assets

디자인: Swiss Modernism 2.0. 에디토리얼 블랙 + 핑크 포인트 하나, 그림자·그라데이션 없음.
GitHub README는 SVG를 이미지로 띄워서 웹폰트를 못 불러오므로 시스템 글꼴 목록만 쓴다.
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "light": dict(bg="#FAFAFA", ink="#18181B", sub="#3F3F46", muted="#71717A", line="#E4E4E7", card="#FFFFFF", accent="#DB2777", tint="#FCE7F3"),
    "dark": dict(bg="#09090B", ink="#FAFAFA", sub="#D4D4D8", muted="#A1A1AA", line="#27272A", card="#18181B", accent="#F472B6", tint="#3B0A24"),
}
SERIF = "'Libre Bodoni','Bodoni 72',Didot,'Noto Serif KR','Nanum Myeongjo',Georgia,serif"
SANS = "'Public Sans',-apple-system,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

TEXT = {
    "ko": {
        "tagline": "내 말투를 학습한 블로그 글 작성 스킬",
        "slot": "[사진]",
        "steps": ["LEARN 학습", "WRITE 쓰기", "CHECK 점검"],
        "banner_desc": "내 글로 말투를 배우고, 내 말투로 블로그 글을 쓰는 Claude 스킬",
        "flow_title": "blog-auto 작동 흐름",
        "flow_who": "Claude 01–03 · 사용자 04",
        "flow": [
            ("01", "학습", ["내 글 3~10편 붙여넣기", "learn.py가 어미·이모티콘,", "반복 문구·사진 위치를 셈", "→ voice.md + 종류별 템플릿"]),
            ("02", "쓰기", ["/blog-auto + 쓸 글", "템플릿 순서 + 고정 문구", "모르는 값은 {{빈칸}}", "→ 초안 + [사진] 자리"]),
            ("03", "점검", ["check.py: 말투 점수", "AI 상투어·협찬 표시·빈칸", "80점 미만이면 고쳐서 다시", "→ 사진 체크리스트"]),
            ("04", "발행", ["에디터에 붙여넣기", "[사진] 자리에 사진 넣기", "소제목 서식 정리", "→ 직접 발행"]),
        ],
        "map_title": "스킬 지도",
        "map_note": "★ 표시가 메인. 나머지는 필요한 것만 골라 쓴다",
        "map": [
            ("01", "쓰기 전", [("nb-keyword", "키워드 고르기", False), ("nb-plan", "한 주 발행 계획", False)]),
            ("02", "쓰기", [("blog-auto ★", "내 말투 학습·글쓰기", True), ("nb-review", "후기·협찬 표시", False), ("nb-repurpose", "영상·인스타 → 글", False)]),
            ("03", "쓴 뒤", [("nb-post", "제목·발행 전 점검", False), ("nb-human", "AI 문체 정리", False)]),
            ("04", "운영", [("nb-audit", "지난 글 분석", False), ("nb-profile", "블로그 홈 점검", False), ("nb-neighbor", "댓글·이웃 소통", False)]),
        ],
    },
    "en": {
        "tagline": "Learns from your posts. Writes in your voice.",
        "slot": "[photo]",
        "steps": ["LEARN", "WRITE", "CHECK"],
        "banner_desc": "A Claude skill that learns your writing voice from your own blog posts and writes new ones in it",
        "flow_title": "How blog-auto works",
        "flow_who": "Claude 01–03 · You 04",
        "flow": [
            ("01", "Learn", ["Paste 3–10 posts", "learn.py counts endings", "emoticons, repeats", "→ voice.md + templates"]),
            ("02", "Write", ["/blog-auto + your topic", "Your template + phrases", "Unknowns stay {{blank}}", "→ draft + [photo] slots"]),
            ("03", "Check", ["check.py: voice score", "AI phrases, ad labels", "Under 80 → rewrite", "→ photo checklist"]),
            ("04", "Publish", ["Paste into the editor", "Drop photos in slots", "Fix heading styles", "→ you hit publish"]),
        ],
        "map_title": "Skill map",
        "map_note": "★ is the main skill. Pick the others as you need them",
        "map": [
            ("01", "Before", [("nb-keyword", "Pick keywords", False), ("nb-plan", "Plan the week", False)]),
            ("02", "Write", [("blog-auto ★", "Learn voice, write", True), ("nb-review", "Reviews, ad labels", False), ("nb-repurpose", "Video/IG → post", False)]),
            ("03", "After", [("nb-post", "Title + pre-publish", False), ("nb-human", "Strip AI tells", False)]),
            ("04", "Grow", [("nb-audit", "Review past posts", False), ("nb-profile", "Audit blog home", False), ("nb-neighbor", "Comments, neighbors", False)]),
        ],
    },
}


def worst_width(s, size):
    """글꼴이 바뀌어도 넘치지 않게, 가장 넓은 경우(고정폭 0.62em, 한글 1em)로 폭을 어림한다."""
    return sum(size * (1.0 if ord(c) >= 0x1100 and not 0x2000 <= ord(c) <= 0x2BFF else 0.62) for c in s)


def fits(s, size, room, where):
    w = worst_width(s, size)
    if w > room:
        raise SystemExit(f"글자가 넘칠 수 있음 ({where}): {s!r} 약 {w:.0f} > {room}")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner(t, L):
    W, H = 1280, 420
    grid = "".join('<line x1="%d" y1="0" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (x, x, H, t["line"]) for x in range(80, W, 160))
    s = L["steps"]
    fits("blog-auto", 96, 960 - 116 - 24, "배너 제목")
    fits(L["tagline"], 28, 960 - 120 - 24, "배너 부제")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">blog-auto</title>
<desc id="d">{esc(L["banner_desc"])}</desc>
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
{grid}
<line x1="0" y1="64" x2="{W}" y2="64" stroke="{t['line']}"/>
<line x1="0" y1="{H-64}" x2="{W}" y2="{H-64}" stroke="{t['line']}"/>
<text x="80" y="44" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t['muted']}">CLAUDE SKILL — KOREAN BLOG WRITER</text>
<text x="{W-80}" y="44" text-anchor="end" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t['muted']}">MIT</text>
<rect x="80" y="104" width="12" height="196" fill="{t['accent']}"/>
<text x="116" y="196" font-family="{SERIF}" font-size="96" font-weight="700" fill="{t['ink']}" letter-spacing="-2">blog-auto</text>
<text x="120" y="290" font-family="{SANS}" font-size="28" font-weight="500" fill="{t['sub']}">{esc(L["tagline"])}</text>
<g font-family="{MONO}" font-size="16" letter-spacing="1.5">
  <text x="80" y="{H-28}" fill="{t['accent']}">01</text><text x="112" y="{H-28}" fill="{t['ink']}">{esc(s[0])}</text>
  <text x="400" y="{H-28}" fill="{t['accent']}">02</text><text x="432" y="{H-28}" fill="{t['ink']}">{esc(s[1])}</text>
  <text x="720" y="{H-28}" fill="{t['accent']}">03</text><text x="752" y="{H-28}" fill="{t['ink']}">{esc(s[2])}</text>
  <text x="{W-80}" y="{H-28}" text-anchor="end" fill="{t['muted']}">/blog-auto</text>
</g>
<g transform="translate(960,112)">
  <rect width="240" height="180" fill="{t['card']}" stroke="{t['line']}"/>
  <rect x="20" y="22" width="120" height="10" fill="{t['ink']}"/>
  <rect x="20" y="46" width="200" height="6" fill="{t['line']}"/>
  <rect x="20" y="60" width="176" height="6" fill="{t['line']}"/>
  <rect x="20" y="80" width="200" height="56" fill="none" stroke="{t['accent']}" stroke-dasharray="5 4"/>
  <text x="120" y="113" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t['accent']}">{esc(L["slot"])}</text>
  <rect x="20" y="150" width="160" height="6" fill="{t['line']}"/>
</g>
</svg>
'''


def flow(t, L):
    W, H = 1280, 360
    x0, gap, y0, pad = 80, 24, 72, 20
    cw = (W - 2 * x0 - 3 * gap) // 4
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ft">',
         f'<title id="ft">{esc(L["flow_title"])}</title>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{x0}" y="44" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t["muted"]}">HOW IT WORKS</text>',
         f'<text x="{W-80}" y="44" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t["muted"]}">{esc(L["flow_who"])}</text>']
    for i, (n, title, rows) in enumerate(L["flow"]):
        x = x0 + i * (cw + gap)
        user = i == 3
        dash = ' stroke-dasharray="6 4"' if user else ""
        p.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="240" fill="{t["card"]}" stroke="{t["accent"] if user else t["line"]}"{dash}/>')
        p.append(f'<text x="{x+pad}" y="{y0+44}" font-family="{MONO}" font-size="16" fill="{t["accent"]}">{n}</text>')
        p.append(f'<text x="{x+pad}" y="{y0+90}" font-family="{SERIF}" font-size="36" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>')
        p.append(f'<line x1="{x+pad}" y1="{y0+108}" x2="{x+cw-pad}" y2="{y0+106}" stroke="{t["line"]}"/>')
        fits(title, 36, cw - 2 * pad, "흐름 제목")
        for j, r in enumerate(rows):
            fits(r, 15, cw - 2 * pad, "흐름 설명")
            col = t["ink"] if r.startswith("→") else t["sub"]
            p.append(f'<text x="{x+pad}" y="{y0+140+j*26}" font-family="{SANS}" font-size="15" fill="{col}">{esc(r)}</text>')
        if i < 3:
            ax = x + cw + 4
            p.append(f'<path d="M{ax} {y0+120} l{gap-8} 0 m-7 -6 l7 6 l-7 6" fill="none" stroke="{t["muted"]}" stroke-width="2"/>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def skillmap(t, L):
    W = 1280
    cols = L["map"]
    x0, gap, y0 = 80, 24, 120
    cw = (W - 2 * x0 - 3 * gap) // 4
    ch, rgap = 104, 16
    H = y0 + 3 * (ch + rgap) + 40
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="mt">',
         f'<title id="mt">{esc(L["map_title"])}</title>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{x0}" y="44" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t["muted"]}">SKILL MAP</text>',
         f'<text x="{W-x0}" y="44" text-anchor="end" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{esc(L["map_note"])}</text>',
         f'<line x1="{x0}" y1="62" x2="{W-x0}" y2="62" stroke="{t["line"]}"/>']
    for i, (n, head, items) in enumerate(cols):
        x = x0 + i * (cw + gap)
        p.append(f'<text x="{x}" y="96" font-family="{MONO}" font-size="16" fill="{t["accent"]}">{n}</text>')
        p.append(f'<text x="{x+36}" y="97" font-family="{SANS}" font-size="22" font-weight="700" fill="{t["ink"]}">{esc(head)}</text>')
        for j, (name, desc, main) in enumerate(items):
            y = y0 + j * (ch + rgap)
            fill = t["tint"] if main else t["card"]
            stroke = t["accent"] if main else t["line"]
            sw = 2 if main else 1
            fits(name, 20, cw - 40, "스킬 이름")
            fits(desc, 18, cw - 40, "스킬 설명")
            p.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            p.append(f'<text x="{x+20}" y="{y+42}" font-family="{MONO}" font-size="20" font-weight="700" fill="{t["ink"]}">{esc(name)}</text>')
            p.append(f'<text x="{x+20}" y="{y+76}" font-family="{SANS}" font-size="18" fill="{t["sub"]}">{esc(desc)}</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


for lang, L in TEXT.items():
    suffix = "" if lang == "ko" else "-en"
    for name, t in THEMES.items():
        open(os.path.join(OUT, f"banner{suffix}-{name}.svg"), "w", encoding="utf-8").write(banner(t, L))
        open(os.path.join(OUT, f"flow{suffix}-{name}.svg"), "w", encoding="utf-8").write(flow(t, L))
        open(os.path.join(OUT, f"skillmap{suffix}-{name}.svg"), "w", encoding="utf-8").write(skillmap(t, L))
print("ok")
