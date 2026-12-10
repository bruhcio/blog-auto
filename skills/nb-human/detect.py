#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

한국어 블로그 글을 다섯 가지 기준으로 채점한다. 높을수록 사람이 쓴 글에 가깝다.

    python3 detect.py draft.txt                # 한 편 채점
    python3 detect.py before.txt after.txt     # 고치기 전후 비교

이 점수는 이 폴더 안의 간단한 규칙으로 계산한 것이다. 외부 AI 탐지기를 부르지
않고, 그 결과를 보장하지도 않는다. 아무것도 업로드하지 않는다.
"""
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

SENT_SPLIT = re.compile(r"(?<=[.?!])\s+|\n+")
UNIT = re.compile(
    r"\d[\d,.]*\s*(원|만원|천원|분|초|시간|일|주|개월|년|km|m|cm|mm|kg|g|ml|l|L|%|개|번|회|명|층|인분|잔|장|위|등|평|박|살|호선|번출구)"
)
NUM = re.compile(r"\d+")
LATIN = re.compile(r"[A-Za-z][A-Za-z0-9\-]{1,}")
QUOTED = re.compile(r"[\"'「『][^\"'」』]{1,30}[\"'」』]")
EXPERIENCE = re.compile(
    r"(저는|제가|저도|나는|내가|우리 집|직접|써\s?보니|써\s?봤|먹어\s?보니|먹어\s?봤|가\s?보니|가\s?봤|해\s?보니|해\s?봤|입어\s?보니|"
    r"했는데|였는데|더라고요|더라구요|더군요|었어요|았어요|였어요|솔직히|개인적으로|제 기준|저한테는)"
)
FINGER = ["​", "‌", "‍", "⁠", "­", "﻿", "—", "―", "“", "”", "‘", "’", "…", "ㅤ"]


def sentences(text):
    out = []
    for s in SENT_SPLIT.split(text):
        s = s.strip()
        if not s or s.startswith("#") or re.fullmatch(r"\[[^\]]*\]", s):
            continue
        out.append(s)
    return out


def eojeol(text):
    return len(text.split())


def clamp(x):
    return max(0, min(100, round(x)))


def ending(s):
    s = re.sub(r"[.?!~^\s]+$", "", s)
    for e in ("습니다", "니다", "어요", "아요", "에요", "예요", "해요", "죠", "네요", "군요", "다", "요"):
        if s.endswith(e):
            return e
    return "기타"


def load_flags():
    with open(os.path.join(HERE, "slop.json"), encoding="utf-8") as f:
        lex = json.load(f)
    return [w for w, _ in lex["flag"]]


def score(text):
    sents = sentences(text)
    words = max(1, eojeol(text))
    per100 = 100.0 / words

    # 1. 문장 길이 변화
    lens = [len(s) for s in sents]
    if len(lens) >= 3:
        cv = statistics.pstdev(lens) / max(1, statistics.mean(lens))
        burst = clamp((cv - 0.15) / (0.55 - 0.15) * 100)
    else:
        burst = 50

    # 2. 구체성: 단위가 붙은 숫자, 숫자, 영문 고유명사, 따옴표 안의 이름
    hits = len(UNIT.findall(text)) * 2 + len(NUM.findall(text)) + len(LATIN.findall(text)) + len(QUOTED.findall(text))
    spec = clamp(hits * per100 / 8 * 100)

    # 3. 상투어 밀도
    flags = load_flags()
    slop_hits = sum(text.count(w) for w in flags)
    slop = clamp(100 - slop_hits * per100 * 30)

    # 4. 기계 흔적
    fp = sum(text.count(c) for c in FINGER) + len(re.findall(r"[가-힣]+·[가-힣]+·", text))
    per1k = fp * 1000.0 / max(1, len(text))
    finger = clamp(100 - per1k * 40)

    # 5. 경험과 말투: 경험 표현 + 어미가 한 가지로 굳지 않았는지
    exp = len(EXPERIENCE.findall(text)) * per100
    exp_score = min(100, exp / 3 * 100)
    ends = [ending(s) for s in sents]
    if ends:
        top = max(ends.count(e) for e in set(ends)) / len(ends)
        mono = clamp((1 - top) / 0.5 * 100)
    else:
        mono = 50
    voice = clamp(exp_score * 0.6 + mono * 0.4)

    checks = {
        "문장 길이 변화": burst,
        "구체성": spec,
        "상투어": slop,
        "기계 흔적": finger,
        "경험·말투": voice,
    }
    mean = statistics.mean(checks.values())
    low = min(checks.values())
    overall = round(mean * 0.6 + low * 0.4, 1)
    if overall >= 70 and low >= 55:
        verdict = "PASS"
    elif overall >= 50:
        verdict = "REVIEW"
    else:
        verdict = "FAIL"
    detail = {
        "문장 수": len(sents),
        "어절 수": words,
        "상투어": slop_hits,
        "기계 흔적": fp,
        "경험 표현": len(EXPERIENCE.findall(text)),
    }
    return checks, overall, verdict, detail


WHY = {
    "문장 길이 변화": "문장 길이가 다 비슷하다. 짧은 문장 하나, 긴 문장 하나를 섞는다.",
    "구체성": "숫자, 가격, 시간, 장소, 제품명이 부족하다. 직접 확인한 값을 넣는다.",
    "상투어": "상투어가 많다. humanize.py --report가 짚은 줄부터 고친다.",
    "기계 흔적": "긴 줄표, 둥근 따옴표, 보이지 않는 문자가 남아 있다. humanize.py로 지운다.",
    "경험·말투": "직접 해 본 이야기가 없거나 어미가 한 가지로 굳어 있다.",
}


def report(name, text):
    checks, overall, verdict, detail = score(text)
    print("%s  %.1f  %s" % (name, overall, verdict))
    print("-" * 60)
    for k, v in checks.items():
        bar = "#" * (v // 5)
        print("  %-12s %3d  %s" % (k, v, bar))
    print("  " + "  ".join("%s %s" % (k, v) for k, v in detail.items()))
    weakest = min(checks, key=checks.get)
    if checks[weakest] < 70:
        print("  가장 약한 항목: %s. %s" % (weakest, WHY[weakest]))
    else:
        print("  70점 아래인 항목이 없습니다.")
    return overall


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    scores = []
    for path in argv[:2]:
        text = open(path, encoding="utf-8").read()
        scores.append(report(os.path.basename(path), text))
        print()
    if len(scores) == 2:
        d = scores[1] - scores[0]
        print("변화: %+.1f" % d)
    print("참고: 이 폴더 안의 규칙으로 낸 점수입니다. 외부 AI 탐지기의 판정을 보장하지 않습니다.")


if __name__ == "__main__":
    main()
