#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

발행 전에 네이버 블로그 글을 점검한다.

    python3 postlint.py post.md --keyword "성수 카페"
    python3 postlint.py post.md --keyword "성수 카페" --sponsored

글 형식 (nb-post가 이 형식으로 쓴다):
    # 제목                      첫 줄. 없으면 --title로 준다
    ## 소제목                   소제목
    [사진: 설명]                사진 들어갈 자리
    #태그1 #태그2 ...           마지막 줄 해시태그

검사하는 것: 키워드 위치와 반복, 글 길이, 소제목·사진 간격, 문단 길이,
협찬 표시 위치와 문구, 해시태그 수, 외부 링크, 겹치는 문장. 길이나 사진 수에
네이버가 정한 숫자는 없다. 여기 숫자는 모바일에서 읽기 편한 정도를 기준으로
잡은 경고선이다. 협찬 표시 규칙만 공정거래위원회 지침에 근거한다.
"""
import argparse
import re
import sys
from collections import Counter

PHOTO = re.compile(r"^\s*\[(사진|이미지|영상|동영상|지도|캡처)[^\]]*\]\s*$")
HEADING = re.compile(r"^\s*##+\s+")
TAGLINE = re.compile(r"^\s*(#[^\s#]+\s*){2,}$")
URL = re.compile(r"https?://\S+")
DISCLOSE = re.compile(r"(협찬|광고|원고료|체험단|제공받|지원받|대가를\s*받|수수료를\s*받|파트너스\s*활동|유료\s*광고|#광고|#협찬)")
VAGUE = re.compile(r"(수수료를\s*(제공|지급)?\s*받을\s*수|수수료가\s*(지급|발생)될\s*수|대가를\s*받을\s*수(도)?\s*있)")
AFFILIATE = re.compile(r"(link\.coupang\.com|coupa\.ng|쿠팡\s*파트너스|smartstore\.naver\.com/.+\?.*(nt_|n_ad)|ali\.ski|s\.click\.aliexpress)")
SENT_SPLIT = re.compile(r"(?<=[.?!])\s+")

HASHTAG_MAX = 30  # 스마트에디터에서 알려진 한도. 에디터가 바뀌면 고친다.


def nospace(s):
    return len(re.sub(r"\s", "", s))


def parse(text, title=None):
    lines = text.splitlines()
    if not title and lines and lines[0].lstrip().startswith("# "):
        title = lines[0].lstrip()[2:].strip()
        lines = lines[1:]
    tags = []
    while lines and (not lines[-1].strip() or TAGLINE.match(lines[-1])):
        if lines[-1].strip():
            tags = re.findall(r"#([^\s#]+)", lines[-1]) + tags
        lines.pop()
    return title or "", lines, tags


def lint(text, keyword, title=None, sponsored=False, extra_tags=None):
    title, lines, tags = parse(text, title)
    if extra_tags:
        tags += extra_tags
    body_lines = [l for l in lines if not PHOTO.match(l)]
    body = "\n".join(l for l in body_lines if not HEADING.match(l))
    plain = re.sub(r"\s+", " ", body).strip()
    out = []  # (level, message) level: FAIL/WARN/OK/INFO

    def add(level, msg):
        out.append((level, msg))

    kw = keyword.strip()
    chars = nospace(body)
    add("INFO", "본문 %d자(공백 제외), 소제목 %d개, 사진 자리 %d개, 해시태그 %d개" % (
        chars,
        sum(1 for l in lines if HEADING.match(l)),
        sum(1 for l in lines if PHOTO.match(l)),
        len(tags),
    ))

    # 제목
    if not title:
        add("WARN", "제목이 없다. 첫 줄을 '# 제목'으로 쓰거나 --title로 준다")
    elif kw and kw not in title:
        add("FAIL" if not any(t in title for t in kw.split()) else "WARN", "제목에 키워드 '%s'가 그대로 들어 있지 않다" % kw)
    else:
        add("OK", "제목에 키워드가 있다")

    # 도입부 키워드
    sents = [s for s in SENT_SPLIT.split(plain) if s.strip()]
    intro = " ".join(sents[:3])
    if kw and kw not in intro and not all(t in intro for t in kw.split()):
        add("WARN", "처음 세 문장 안에 키워드가 없다. 검색해서 들어온 사람이 맞게 왔는지 바로 알 수 있게 한다")
    elif kw:
        add("OK", "도입부에 키워드가 있다")

    # 키워드 반복
    if kw:
        n = plain.count(kw)
        per1k = n * 1000.0 / max(1, chars)
        if n >= 4 and (n > 15 or per1k > 8):
            add("WARN", "키워드가 %d번(1,000자당 %.1f번) 나온다. 같은 말을 억지로 반복한 글처럼 읽힐 수 있다" % (n, per1k))
        elif n == 0:
            add("WARN", "본문에 키워드가 한 번도 없다")
        else:
            add("OK", "본문 키워드 %d번(1,000자당 %.1f번)" % (n, per1k))

    # 길이
    if chars < 600:
        add("WARN", "본문이 %d자로 짧다. 검색한 사람이 궁금한 걸 다 답했는지 본다(정해진 최소 글자 수는 없다)" % chars)

    # 소제목·사진 간격 (모바일에서 화면 몇 장 넘게 글만 이어지는지)
    run, worst = 0, 0
    for l in lines:
        if PHOTO.match(l) or HEADING.match(l):
            run = 0
        else:
            run += nospace(l)
            worst = max(worst, run)
    if worst > 700:
        add("WARN", "사진이나 소제목 없이 글만 %d자 이어지는 구간이 있다. 모바일에서 화면 여러 장이 글만 이어진다" % worst)
    if chars > 1500 and not any(HEADING.match(l) for l in lines):
        add("WARN", "1,500자가 넘는데 소제목이 없다")
    if not any(PHOTO.match(l) for l in lines):
        add("WARN", "사진 자리가 하나도 없다. 직접 찍은 사진이 들어갈 곳을 [사진: ...]으로 표시한다")

    # 문단 길이
    paras = [p for p in re.split(r"\n\s*\n", "\n".join(body_lines)) if p.strip() and not HEADING.match(p)]
    long_p = [p for p in paras if nospace(p) > 280]
    if long_p:
        add("WARN", "280자 넘는 문단이 %d개. 모바일에서 한 덩어리가 너무 길다. 첫 부분: '%s…'" % (len(long_p), long_p[0].strip()[:25]))

    # 협찬 표시
    head = (title + " " + plain[:200])
    affiliate = bool(AFFILIATE.search(text))
    if VAGUE.search(text):
        add("FAIL", "'소정의 수수료를 받을 수 있음' 같은 조건부 표현이 있다. 공정위 지침상 명확한 표시로 보지 않는다. '제휴 링크로 구매 시 수수료를 받습니다'처럼 단정해서 쓴다")
    if sponsored or affiliate:
        why = "협찬 글" if sponsored else "제휴(파트너스) 링크가 있는 글"
        if DISCLOSE.search(head):
            add("OK", "%s: 제목 또는 첫 부분에 경제적 이해관계 표시가 있다" % why)
        else:
            add("FAIL", "%s인데 제목이나 본문 첫 부분(앞 200자)에 표시가 없다. 공정위 추천·보증 심사지침은 블로그 글의 제목 또는 첫 부분에 표시하도록 한다" % why)
    elif DISCLOSE.search(plain[200:]):
        add("INFO", "본문 뒤쪽에 협찬/제공 관련 말이 있다. 협찬 글이면 --sponsored로 다시 돌리고 표시를 앞으로 옮긴다")

    # 해시태그
    if len(tags) > HASHTAG_MAX:
        add("FAIL", "해시태그 %d개. 에디터 한도(%d개)를 넘는다" % (len(tags), HASHTAG_MAX))
    dup = [t for t, c in Counter(tags).items() if c > 1]
    if dup:
        add("WARN", "겹친 해시태그: %s" % ", ".join(dup))
    if not tags:
        add("INFO", "해시태그가 없다. 마지막 줄에 #태그 형식으로 붙인다")

    # 링크
    links = URL.findall(text)
    if len(links) > 5:
        add("WARN", "외부 링크가 %d개. 꼭 필요한 것만 남긴다" % len(links))

    # 겹치는 문장
    norm = [re.sub(r"\s+", "", s) for s in sents if nospace(s) >= 15]
    reps = [s for s, c in Counter(norm).items() if c > 1]
    if reps:
        add("WARN", "같은 문장이 반복된다: '%s…'" % reps[0][:20])

    return title, out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="글 파일 ('-'이면 표준입력)")
    ap.add_argument("--keyword", "-k", default="", help="노릴 검색 키워드")
    ap.add_argument("--title", help="제목 (파일 첫 줄에 # 제목이 없을 때)")
    ap.add_argument("--sponsored", action="store_true", help="협찬/광고/원고료/체험단 글이면 켠다")
    ap.add_argument("--tags", help="해시태그를 따로 줄 때 (공백 구분)")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    extra = [t.lstrip("#") for t in a.tags.split()] if a.tags else None
    title, out = lint(text, a.keyword, a.title, a.sponsored, extra)

    print("발행 전 점검  ·  %s" % (title or "(제목 없음)"))
    print("=" * 72)
    order = {"FAIL": 0, "WARN": 1, "OK": 2, "INFO": 3}
    for level, msg in sorted(out, key=lambda x: order[x[0]]):
        print("  %-4s %s" % (level, msg))
    fails = sum(1 for l, _ in out if l == "FAIL")
    warns = sum(1 for l, _ in out if l == "WARN")
    print("-" * 72)
    verdict = "발행 보류" if fails else ("고칠 것 확인" if warns else "발행 가능")
    print("  %s  (FAIL %d, WARN %d)" % (verdict, fails, warns))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
