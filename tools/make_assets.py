"""README 배너와 흐름 그림을 라이트/다크 두 벌로 만든다. (Swiss Modernism 2.0, 에디토리얼 블랙 + 핑크 포인트)"""
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "light": dict(bg="#FAFAFA", ink="#18181B", sub="#3F3F46", muted="#71717A", line="#E4E4E7", card="#FFFFFF", accent="#DB2777"),
    "dark": dict(bg="#09090B", ink="#FAFAFA", sub="#D4D4D8", muted="#A1A1AA", line="#27272A", card="#18181B", accent="#F472B6"),
}
SERIF = "'Libre Bodoni','Bodoni 72',Didot,'Noto Serif KR','Nanum Myeongjo',Georgia,serif"
SANS = "'Public Sans',-apple-system,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def banner(t):
    W, H = 1280, 420
    grid = "".join(
        '<line x1="%d" y1="0" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (x, x, H, t["line"])
        for x in range(80, W, 160)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">blog-auto</title>
<desc id="d">내 글로 말투를 배우고, 내 말투로 블로그 글을 쓰는 Claude 스킬</desc>
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
{grid}
<line x1="0" y1="64" x2="{W}" y2="64" stroke="{t['line']}"/>
<line x1="0" y1="{H-64}" x2="{W}" y2="{H-64}" stroke="{t['line']}"/>
<text x="80" y="44" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t['muted']}">CLAUDE SKILL — KOREAN BLOG WRITER</text>
<text x="{W-80}" y="44" text-anchor="end" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t['muted']}">MIT</text>
<rect x="80" y="112" width="12" height="148" fill="{t['accent']}"/>
<text x="116" y="214" font-family="{SERIF}" font-size="112" font-weight="700" fill="{t['ink']}" letter-spacing="-2">blog-auto</text>
<text x="120" y="262" font-family="{SANS}" font-size="30" font-weight="500" fill="{t['sub']}">내 글로 배우고, 내 말투로 쓴다</text>
<g font-family="{MONO}" font-size="16" letter-spacing="1.5">
  <text x="80" y="{H-28}" fill="{t['accent']}">01</text><text x="112" y="{H-28}" fill="{t['ink']}">LEARN 학습</text>
  <text x="400" y="{H-28}" fill="{t['accent']}">02</text><text x="432" y="{H-28}" fill="{t['ink']}">WRITE 쓰기</text>
  <text x="720" y="{H-28}" fill="{t['accent']}">03</text><text x="752" y="{H-28}" fill="{t['ink']}">CHECK 점검</text>
  <text x="{W-80}" y="{H-28}" text-anchor="end" fill="{t['muted']}">/blog-auto</text>
</g>
<g transform="translate(960,112)">
  <rect width="240" height="180" fill="{t['card']}" stroke="{t['line']}"/>
  <rect x="20" y="22" width="120" height="10" fill="{t['ink']}"/>
  <rect x="20" y="46" width="200" height="6" fill="{t['line']}"/>
  <rect x="20" y="60" width="176" height="6" fill="{t['line']}"/>
  <rect x="20" y="80" width="200" height="56" fill="none" stroke="{t['accent']}" stroke-dasharray="5 4"/>
  <text x="120" y="113" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t['accent']}">[사진]</text>
  <rect x="20" y="150" width="160" height="6" fill="{t['line']}"/>
</g>
</svg>
'''


def flow(t):
    W, H = 1280, 360
    cols = [
        ("01", "학습", ["내 글 3~10편 붙여넣기", "learn.py: 어미·이모티콘·", "반복 문구·사진 위치", "→ voice.md + 종류별 템플릿"]),
        ("02", "쓰기", ["/blog-auto + 쓸 글", "템플릿 순서 + 고정 문구", "모르는 값은 {{빈칸}}", "→ 초안 + [사진] 자리"]),
        ("03", "점검", ["check.py: 말투 점수", "AI 상투어·협찬 표시·빈칸", "80점 미만이면 고쳐서 다시", "→ 사진 체크리스트"]),
        ("04", "발행", ["에디터에 붙여넣기", "[사진] 자리에 사진 넣기", "소제목 서식 정리", "→ 직접 발행"]),
    ]
    cw, gap, x0, y0 = 256, 32, 80, 72
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ft fd">',
             '<title id="ft">blog-auto 작동 흐름</title>',
             '<desc id="fd">학습, 쓰기, 점검은 Claude가 하고 발행은 사용자가 한다</desc>',
             f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
             f'<text x="{x0}" y="44" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t["muted"]}">HOW IT WORKS</text>',
             f'<text x="{W-80}" y="44" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t["muted"]}">Claude 01–03 · 사용자 04</text>']
    for i, (n, title, rows) in enumerate(cols):
        x = x0 + i * (cw + gap)
        user = i == 3
        parts.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="240" fill="{t["card"]}" stroke="{t["accent"] if user else t["line"]}" {"stroke-dasharray=\"6 4\"" if user else ""}/>')
        parts.append(f'<text x="{x+24}" y="{y0+44}" font-family="{MONO}" font-size="16" fill="{t["accent"]}">{n}</text>')
        parts.append(f'<text x="{x+24}" y="{y0+88}" font-family="{SERIF}" font-size="38" font-weight="700" fill="{t["ink"]}">{title}</text>')
        parts.append(f'<line x1="{x+24}" y1="{y0+106}" x2="{x+cw-24}" y2="{y0+106}" stroke="{t["line"]}"/>')
        for j, r in enumerate(rows):
            col = t["ink"] if r.startswith("→") else t["sub"]
            r = r.replace("{{", "{{").replace("<", "&lt;")
            parts.append(f'<text x="{x+24}" y="{y0+138+j*26}" font-family="{SANS}" font-size="16" fill="{col}">{r}</text>')
        if i < 3:
            ax = x + cw + 6
            parts.append(f'<path d="M{ax} {y0+120} l{gap-12} 0 m-7 -6 l7 6 l-7 6" fill="none" stroke="{t["muted"]}" stroke-width="2"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


for name, t in THEMES.items():
    open(os.path.join(OUT, f"banner-{name}.svg"), "w").write(banner(t))
    open(os.path.join(OUT, f"flow-{name}.svg"), "w").write(flow(t))
print("ok")
