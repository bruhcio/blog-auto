#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

지난 블로그 글을 내 블로그 평균과 비교해서 순위를 매긴다.

    python3 audit.py posts.csv
    python3 audit.py posts.csv --since 2026-06-01 --top 15

posts.csv 머리글에서 다음 열을 찾아 읽는다 (이름이 조금 달라도 된다):
    제목(필수), 조회수(필수), 작성일/날짜, 공감, 댓글, 평균 사용시간/체류시간, 유입 키워드

각 글의 조회수를 전체 중앙값으로 나눈 값(배수)으로 줄 세운다. 작성일이 있으면
하루 평균 조회수도 같이 계산해서, 오래돼서 많이 본 글과 짧은 기간에 많이 본 글을
구분한다. 블로그 통계 화면에서 옮겨 적거나 내보낸 표를 그대로 쓰면 된다.
"""
import argparse
import csv
import io
import re
import statistics
import sys
from datetime import date, datetime


def num(v):
    s = re.sub(r"[^\d.]", "", str(v or ""))
    try:
        return float(s) if s else None
    except ValueError:
        return None


def seconds(v):
    s = str(v or "").strip()
    if not s:
        return None
    m = re.match(r"^(\d+):(\d{1,2})(?::(\d{1,2}))?$", s)
    if m:
        a, b, c = m.groups()
        return int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
    mins = re.search(r"(\d+)\s*분", s)
    secs = re.search(r"(\d+)\s*초", s)
    if mins or secs:
        return (int(mins.group(1)) * 60 if mins else 0) + (int(secs.group(1)) if secs else 0)
    return num(s)


def parse_date(v):
    s = str(v or "").strip()
    for fmt in ("%Y-%m-%d", "%Y.%m.%d", "%Y.%m.%d.", "%Y/%m/%d", "%y.%m.%d", "%Y-%m-%d %H:%M", "%Y.%m.%d. %H:%M"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def read(path):
    raw = sys.stdin.buffer.read() if path == "-" else open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    delim = "\t" if text.count("\t") > text.count(",") else ","
    return list(csv.reader(io.StringIO(text), delimiter=delim))


def find(header, *names):
    for i, h in enumerate(header):
        h2 = re.sub(r"\s", "", h)
        if any(n in h2 for n in names):
            return i
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--since", help="이 날짜(YYYY-MM-DD) 이후 글만")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--today", help="기준일 (기본: 오늘)")
    a = ap.parse_args(argv)

    rows = [r for r in read(a.file) if any(c.strip() for c in r)]
    header = rows[0]
    it = find(header, "제목")
    iv = find(header, "조회")
    if it is None or iv is None:
        sys.exit("'제목'과 '조회수' 열이 필요합니다. 첫 행: %s" % header)
    idt = find(header, "작성일", "날짜", "발행일", "등록일")
    ilk = find(header, "공감", "좋아요")
    icm = find(header, "댓글")
    itm = find(header, "사용시간", "체류", "읽은시간")
    ikw = find(header, "유입", "키워드")
    today = parse_date(a.today) if a.today else date.today()
    since = parse_date(a.since) if a.since else None

    posts = []
    for r in rows[1:]:
        g = lambda i: r[i] if i is not None and i < len(r) else ""
        views = num(g(iv))
        if views is None:
            continue
        d = parse_date(g(idt))
        if since and d and d < since:
            continue
        age = max(1, (today - d).days) if d else None
        posts.append({
            "title": g(it).strip(), "views": views, "date": d, "age": age,
            "perday": views / age if age else None,
            "likes": num(g(ilk)), "comments": num(g(icm)), "time": seconds(g(itm)),
            "kw": g(ikw).strip(),
        })
    if len(posts) < 3:
        sys.exit("비교하려면 글이 3개 이상 필요합니다.")

    med = statistics.median(p["views"] for p in posts) or 1
    for p in posts:
        p["x"] = p["views"] / med
    times = [p["time"] for p in posts if p["time"]]
    med_t = statistics.median(times) if times else None
    posts.sort(key=lambda p: -p["x"])

    print("글 순위  ·  %d편  ·  조회수 중앙값 %d" % (len(posts), med))
    print("=" * 86)
    print("  %6s %7s %7s %6s  %s" % ("배수", "조회", "일평균", "체류", "제목"))

    def line(p):
        t = "-" if not p["time"] else "%d:%02d" % (p["time"] // 60, p["time"] % 60)
        pd = "-" if p["perday"] is None else "%.1f" % p["perday"]
        extra = ("  [유입: %s]" % p["kw"][:20]) if p["kw"] else ""
        print("  %5.1fx %7d %7s %6s  %s%s" % (p["x"], p["views"], pd, t, p["title"][:40], extra))

    for p in posts[: a.top]:
        line(p)
    rest = posts[a.top:]
    if rest:
        print("  ... 하위 %d편" % min(5, len(rest)))
        for p in rest[-5:]:
            line(p)
    print("-" * 86)
    hits = [p for p in posts if p["x"] >= 3]
    print("  중앙값의 3배 이상: %d편" % len(hits))
    if med_t:
        long_read = [p for p in posts if p["time"] and p["time"] >= med_t * 1.5]
        print("  체류시간 중앙값 %d:%02d, 그 1.5배 이상 읽힌 글: %d편" % (med_t // 60, med_t % 60, len(long_read)))
    fresh = [p for p in posts if p["age"] and p["age"] <= 30 and p["x"] >= 2]
    if fresh:
        print("  최근 30일 안에 쓴 글 중 2배 이상: %s" % ", ".join(p["title"][:20] for p in fresh[:5]))
    print("  배수는 내 블로그 중앙값 대비입니다. 다른 블로그와 비교한 값이 아닙니다.")


if __name__ == "__main__":
    main()
