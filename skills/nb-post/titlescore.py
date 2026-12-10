#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

네이버 블로그 제목 후보를 채점하고 순위를 매긴다.

    python3 titlescore.py titles.txt --keyword "성수 카페"
    python3 titlescore.py titles.txt --keyword "성수 카페" --sponsored

titles.txt에는 한 줄에 제목 하나. 여섯 가지 항목을 0~100으로 매기고 가중
평균을 낸다. 네이버가 공개한 공식 기준이 아니라, 검색 결과 화면에서 사람이
제목을 고르는 방식을 흉내 낸 규칙이다. 표준 라이브러리만 쓴다.
"""
import argparse
import re
import sys

INTENT = [
    "후기", "리뷰", "사용기", "추천", "비교", "차이", "가격", "비용", "방법", "하는 법", "위치", "주차",
    "메뉴", "웨이팅", "예약", "장단점", "단점", "정리", "이유", "코스", "준비물", "순서", "꿀팁", "팁",
    "영업시간", "실패", "구매", "고르는", "vs", "VS",
]
BAIT = ["충격", "역대급", "무조건", "미쳤", "대박", "레전드", "실화", "필독", "100%", "절대", "완벽", "끝판왕", "인생"]
NOISE = re.compile(r"[★☆♥♡♬♪✔✨🔥❤️💯]|!{2,}|\?{2,}|ㅋㅋ|ㅎㅎ|~{2,}")
DISCLOSE = re.compile(r"(협찬|광고|제공|원고료|체험단|유료\s*광고|#광고|#협찬|파트너스)")
NUMERIC = re.compile(r"\d")
LATIN = re.compile(r"[A-Za-z]{2,}")

WEIGHTS = {"키워드": 0.30, "앞자리": 0.15, "길이": 0.15, "구체성": 0.15, "검색 의도": 0.10, "깔끔함": 0.15}


def nospace_len(s):
    return len(re.sub(r"\s", "", s))


def score_title(title, keyword, sponsored=False):
    t = title.strip()
    kw = keyword.strip()
    toks = [x for x in kw.split() if x]
    notes, deal = [], []

    # 키워드
    if kw and kw in t:
        k = 100
    elif toks and all(x in t for x in toks):
        k = 70
        notes.append("키워드가 떨어져 있다. '%s'를 붙여 쓰는 편이 검색어와 그대로 맞는다" % kw)
    elif toks and any(x in t for x in toks):
        k = 30
        notes.append("키워드 일부만 있다")
    else:
        k = 0
        deal.append("제목에 키워드 '%s'가 없다" % kw)

    # 앞자리
    pos = t.find(kw) if kw in t else (t.find(toks[0]) if toks and toks[0] in t else -1)
    if pos < 0:
        front = 0
    elif pos == 0:
        front = 100
    else:
        front = max(20, 100 - nospace_len(t[:pos]) * 6)

    # 길이 (공백 제외)
    n = nospace_len(t)
    if 15 <= n <= 32:
        length = 100
    elif n < 15:
        length = max(0, 100 - (15 - n) * 10)
        notes.append("짧다(%d자). 무엇을 알려 주는 글인지 한 덩어리 더 붙일 수 있다" % n)
    else:
        length = max(0, 100 - (n - 32) * 6)
        notes.append("길다(%d자). 모바일 검색 결과에서 뒤가 잘릴 수 있다" % n)

    # 구체성: 숫자, 영문 제품명, 키워드 말고 다른 고유한 낱말
    spec_pts = 0
    if NUMERIC.search(t):
        spec_pts += 50
    if LATIN.search(t):
        spec_pts += 25
    rest = t
    for x in toks:
        rest = rest.replace(x, "")
    extra = [w for w in re.findall(r"[가-힣A-Za-z0-9]{2,}", rest) if w not in INTENT]
    spec_pts += min(50, len(extra) * 15)
    spec = min(100, spec_pts)
    if spec < 50:
        notes.append("구체적인 값이 없다. 가격, 기간, 횟수, 지점명 같은 걸 넣을 수 있는지 본다")

    # 검색 의도
    hit = [w for w in INTENT if w in t]
    intent = 100 if hit else 30
    if not hit:
        notes.append("후기/비교/가격/방법처럼 무엇을 얻는 글인지 드러나는 말이 없다")

    # 깔끔함
    clean = 100
    if kw and t.count(kw) >= 2:
        clean -= 40
        deal.append("키워드를 제목에 두 번 넣었다(반복)")
    if NOISE.search(t):
        clean -= 25
        notes.append("특수문자/겹친 부호가 있다")
    bait = [w for w in BAIT if w in t]
    if bait:
        clean -= 20 * len(bait)
        notes.append("과장 표현: %s. 근거로 바꾸거나 뺀다" % ", ".join(bait))
    if t.count("[") + t.count("(") > 2:
        clean -= 15
        notes.append("괄호가 많다")
    clean = max(0, clean)

    if sponsored and not DISCLOSE.search(t):
        notes.append("협찬 글인데 제목에 표시가 없다. 그렇다면 본문 첫 부분에 반드시 표시해야 한다")

    checks = {"키워드": k, "앞자리": front, "길이": length, "구체성": spec, "검색 의도": intent, "깔끔함": clean}
    total = sum(checks[x] * w for x, w in WEIGHTS.items())
    if deal:
        total = min(total, 40)
    if clean < 60:
        total = min(total, 65)
    return round(total, 1), checks, notes, deal


def label(s):
    return "좋음" if s >= 80 else ("보통" if s >= 60 else "약함")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="제목 후보 파일 (한 줄에 하나, '-'이면 표준입력)")
    ap.add_argument("--keyword", "-k", required=True, help="노릴 검색 키워드")
    ap.add_argument("--sponsored", action="store_true", help="협찬/광고/제휴 글이면 켠다")
    a = ap.parse_args(argv)
    src = sys.stdin if a.file == "-" else open(a.file, encoding="utf-8")
    titles = [l.strip() for l in src if l.strip() and not l.startswith("#")]
    rows = [(score_title(t, a.keyword, a.sponsored), t) for t in titles]
    rows.sort(key=lambda r: -r[0][0])

    print("제목 순위  ·  키워드 '%s'" % a.keyword)
    print("=" * 72)
    for i, ((total, checks, notes, deal), t) in enumerate(rows):
        mark = "->" if i == 0 else "  "
        print("%s %5.1f %-3s %s" % (mark, total, label(total), t))
        weakest = min(checks, key=checks.get)
        detail = " ".join("%s %d" % (k, v) for k, v in checks.items())
        if checks[weakest] < 80:
            print("          가장 약한 항목: %s (%d)  [%s]" % (weakest, checks[weakest], detail))
        else:
            print("          [%s]" % detail)
        for d in deal:
            print("          치명적: %s" % d)
        for n in notes:
            print("          - %s" % n)
    print()
    print("참고: 네이버 공식 기준이 아니라 규칙 기반 점수다. 최종 선택은 실제 검색 결과 화면과 비교해서 한다.")


if __name__ == "__main__":
    main()
