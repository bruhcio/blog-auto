#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

한국어 블로그 초안에서 기계적으로 고칠 수 있는 것만 고치고, 나머지는 표시한다.

    python3 humanize.py draft.txt                 # 고친 글을 화면에 출력
    python3 humanize.py draft.txt -o clean.txt    # 파일로 저장
    python3 humanize.py draft.txt --report        # 무엇을 바꿨고 무엇을 표시했는지

자동으로 고치는 것: 보이지 않는 문자, 긴 줄표·둥근 따옴표 같은 문장부호,
'되어진다' 같은 이중 피동. 어미 활용이 걸린 단어(활용하다, 진행하다 등)는
잘못 바꾸면 문장이 깨지기 때문에 표시만 한다. 표준 라이브러리만 쓴다.
"""
import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
URL = re.compile(r"https?://\S+")


def load_lexicon(path=None):
    with open(path or os.path.join(HERE, "slop.json"), encoding="utf-8") as f:
        return json.load(f)


def _protect_urls(text):
    urls = []

    def keep(m):
        urls.append(m.group(0))
        return "\x00%d\x00" % (len(urls) - 1)

    return URL.sub(keep, text), urls


def _restore_urls(text, urls):
    return re.sub(r"\x00(\d+)\x00", lambda m: urls[int(m.group(1))], text)


def clean(text, lex):
    changes = []
    text, urls = _protect_urls(text)

    # 1. 보이지 않는 문자. 공백 계열은 일반 공백으로, 나머지는 삭제.
    spacelike = {" ", " ", " ", " "}
    for ch, name in lex["invisible"]:
        n = text.count(ch)
        if n:
            text = text.replace(ch, " " if ch in spacelike else "")
            changes.append(("보이지 않는 문자", name, n))
    # 이름 없는 형식 문자(Cf)도 지운다. 줄바꿈·탭은 건드리지 않는다.
    leftover = [c for c in text if unicodedata.category(c) == "Cf" and c != "\x00"]
    if leftover:
        text = "".join(c for c in text if not (unicodedata.category(c) == "Cf" and c != "\x00"))
        changes.append(("보이지 않는 문자", "기타 형식 문자", len(leftover)))

    # 2. 문장부호. 문장이 끝난 뒤의 줄표는 마침표로, 문장 중간이면 쉼표로.
    for dash in ("\u2014", "\u2015"):
        text = re.sub(r"(다|요|죠|네|까)\s*" + dash + r"\s*", r"\1. ", text)
    for src, dst, name in lex["typography"]:
        n = text.count(src)
        if n:
            text = text.replace(src, dst)
            changes.append(("문장부호", name, n))
    # 줄표를 쉼표로 바꾸며 생긴 겹친 부호 정리
    text = re.sub(r"\s+,", ",", text)
    text = re.sub(r",\s*,", ",", text)
    text = re.sub(r",\s*([.?!])", r"\1", text)
    text = re.sub(r"^\s*,\s*", "", text, flags=re.M)
    text = re.sub(r"[ \t]{2,}", " ", text)

    # 3. 이중 피동 등 안전한 치환
    for src, dst in lex["fix"]:
        n = text.count(src)
        if n:
            text = text.replace(src, dst)
            changes.append(("표현", "%s → %s" % (src, dst), n))

    return _restore_urls(text, urls), changes


def flags(text, lex):
    """사람이 고쳐야 하는 줄을 찾는다. (줄 번호, 걸린 표현, 고치는 법)"""
    out = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        for word, how in lex["flag"]:
            if word in line:
                out.append((i, word, how))
        for pat, how in lex["structure"]:
            if re.search(pat, line, flags=re.M):
                out.append((i, "구조", how))
    # 여러 줄에 걸친 패턴(첫째·둘째·셋째)
    for pat, how in lex["structure"]:
        if "\\n" in pat and re.search(pat, text):
            out.append((0, "구조", how))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="초안 텍스트 파일 ('-'이면 표준입력)")
    ap.add_argument("-o", "--out", help="고친 글을 저장할 파일")
    ap.add_argument("--report", action="store_true", help="바꾼 것과 표시한 것을 보여준다")
    ap.add_argument("--lexicon", help="다른 slop.json 경로")
    a = ap.parse_args(argv)

    raw = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    lex = load_lexicon(a.lexicon)
    text, changes = clean(raw, lex)

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    elif not a.report:
        sys.stdout.write(text)

    if a.report:
        print("자동으로 고친 것")
        print("=" * 60)
        if not changes:
            print("  없음")
        for kind, what, n in changes:
            print("  %-10s %s  x%d" % (kind, what, n))
        fl = flags(text, lex)
        print()
        print("직접 고칠 것 (%d)" % len(fl))
        print("=" * 60)
        if not fl:
            print("  없음")
        for ln, word, how in fl:
            where = "전체" if ln == 0 else "%d행" % ln
            print("  %-5s [%s] %s" % (where, word, how))
        if a.out:
            print()
            print("저장: %s" % a.out)


if __name__ == "__main__":
    main()
