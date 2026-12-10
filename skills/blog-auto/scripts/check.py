#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

새로 쓴 초안이 내 말투와 얼마나 닮았는지 학습 결과(report.json)와 비교한다.

    python3 check.py draft.md --profile profile/report.json
    python3 check.py draft.md --profile profile/report.json --category 시계
    python3 check.py draft.md --profile profile/report.json --sponsored

보는 것
- 어미 비율 (예: 원글은 '~다' 50%, '~습니다' 0%인데 초안에 '~습니다'가 있으면 표시)
- ㅋ·ㅎ·ㅠ 같은 이모티콘 빈도, 물음표 흐리기, 문장 길이
- 내 글에서 반복되던 고정 문구를 썼는지
- 내 글에 없던 AI 상투어 (활용하다, 또한, 알아보겠습니다 …)
- 남은 {{빈칸}}, 사진 자리 수
- 협찬 표시 (블로그 글은 제목 또는 첫 부분에. '소정의 수수료를 받을 수 있음' 같은 조건부 표현은 FAIL)

점수는 이 규칙으로만 계산한다. 사람이 읽어 보는 걸 대신하지 않는다.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learn import CLICHES, analyze, ending_of, is_label, sentences_of  # noqa: E402
from naverclean import body_lines, clean  # noqa: E402

DISCLOSE = re.compile(r"(협찬|광고|원고료|체험단|제공받|지원받|대가를\s*받|수수료를\s*받|파트너스|#광고|#협찬)")
VAGUE = re.compile(r"(수수료를\s*(제공|지급)?\s*받을\s*수|수수료가\s*(지급|발생)될\s*수|대가를\s*받을\s*수(도)?\s*있)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--profile", required=True, help="learn.py가 만든 report.json")
    ap.add_argument("--category", help="비교할 종류 (learn.py에서 준 이름)")
    ap.add_argument("--sponsored", action="store_true", help="협찬·광고·제휴 글이면 켠다")
    a = ap.parse_args(argv)

    prof = json.load(open(a.profile, encoding="utf-8"))
    cat = a.category if a.category in prof["categories"] else None
    ref = prof["categories"][cat]["voice"] if cat else prof["overall"]
    struct = prof["categories"][cat]["structure"] if cat else None
    used_cliche = prof["overall"].get("상투어 사용 횟수", {})

    raw = open(a.draft, encoding="utf-8").read()
    lines = clean(raw)
    d = analyze([("draft", "draft", lines)])
    sents = sentences_of(body_lines(lines))

    out = []
    score = 100.0

    # 1. 어미
    re_, de_ = ref["어미 비율(%)"], d["어미 비율(%)"]
    keys = set(re_) | set(de_)
    tv = sum(abs(re_.get(k, 0) - de_.get(k, 0)) for k in keys) / 2
    score -= tv * 0.6
    out.append(("어미", "원글과 차이 %.0f%%p" % tv))
    for k in sorted(keys, key=lambda k: -abs(re_.get(k, 0) - de_.get(k, 0)))[:3]:
        r, dd = re_.get(k, 0), de_.get(k, 0)
        if abs(r - dd) >= 10 or (r < 2 and dd >= 5):
            ex = [s for s in sents if ending_of(s) == k][:2]
            out.append(("어미", "%s: 원글 %.0f%% / 초안 %.0f%%%s" % (
                k, r, dd, ("  예) " + " | ".join(e[:30] for e in ex)) if ex and dd > r else "")))

    # 2. 이모티콘, 물음표, 문장 길이
    for k, rv in ref["이모티콘(1000자당)"].items():
        dv = d["이모티콘(1000자당)"].get(k, 0)
        if rv >= 0.8 and dv == 0:
            score -= 5
            out.append(("이모티콘", "원글엔 %s가 1000자당 %.1f번인데 초안엔 없다" % (k, rv)))
        elif rv < 0.3 and dv >= 1.5:
            score -= 5
            out.append(("이모티콘", "원글엔 거의 없는 %s가 초안엔 1000자당 %.1f번" % (k, dv)))
        elif rv > 0 and dv > rv * 3 and dv > 2:
            score -= 3
            out.append(("이모티콘", "%s가 원글보다 많다 (%.1f vs %.1f)" % (k, dv, rv)))
    rq, dq = ref["물음표 흐리기 비율(%)"], d["물음표 흐리기 비율(%)"]
    if rq >= 3 and dq == 0:
        score -= 4
        out.append(("물음표", "원글은 문장의 %.0f%%에서 '~느낌?'처럼 물음표로 흐리는데 초안엔 없다" % rq))
    rl, dl = ref["문장 길이"]["평균"], d["문장 길이"]["평균"]
    if rl and abs(dl - rl) / rl > 0.35:
        score -= 5
        out.append(("문장 길이", "평균 %d자 (원글 %d자). %s" % (dl, rl, "길게 늘어졌다" if dl > rl else "너무 짧게 끊었다")))

    # 3. 고정 문구
    sig = [g for g, c in ref["반복 표현(글 2편 이상)"] if c >= 2 and len(g) >= 8][:8]
    plain = re.sub(r"[^\w가-힣?~ ]", " ", "\n".join(body_lines(lines)))
    plain = re.sub(r"\s+", " ", plain)
    hit = [g for g in sig if g in plain]
    miss = [g for g in sig if g not in plain]
    out.append(("고정 문구", "쓴 것 %d / 후보 %d%s" % (len(hit), len(sig), ("  안 쓴 것: " + ", ".join(miss[:4])) if miss else "")))

    # 4. AI 상투어 (원글에 없던 것만)
    bad = []
    for c in CLICHES:
        n = raw.count(c)
        if n and used_cliche.get(c, 0) == 0:
            bad.append("%s(%d)" % (c, n))
    if bad:
        score -= min(25, 4 * len(bad))
        out.append(("상투어", "원글에 없던 표현: " + ", ".join(bad)))

    # 5. 빈칸, 사진
    holes = re.findall(r"\{\{[^}]*\}\}", raw)
    if holes:
        out.append(("빈칸", "%d개 남음: %s" % (len(holes), ", ".join(h[2:-2][:20] for h in holes[:6]))))
    nphoto = sum(1 for l in lines if l.strip().startswith("[사진"))
    if struct:
        avg, lo, hi = struct["사진 수(평균/최소/최대)"]
        if nphoto < lo:
            out.append(("사진", "사진 자리 %d개. 이 종류 원글은 %s~%s장(평균 %s)" % (nphoto, lo, hi, avg)))
        else:
            out.append(("사진", "사진 자리 %d개 (원글 평균 %s장)" % (nphoto, avg)))

    # 6. 협찬 표시
    head = raw.strip()[:250]
    if VAGUE.search(raw):
        score -= 20
        out.append(("협찬 FAIL", "'수수료를 받을 수 있음' 같은 조건부 표현. 받는다고 단정해서 쓴다"))
    if a.sponsored and not DISCLOSE.search(head):
        score -= 20
        out.append(("협찬 FAIL", "협찬 글인데 제목이나 첫 부분에 표시가 없다 (공정위 추천·보증 심사지침)"))

    score = max(0, round(score))
    verdict = "내 말투에 가깝다" if score >= 80 else ("고칠 곳이 있다" if score >= 60 else "다시 써야 한다")
    print("말투 점검  ·  %s%s" % (prof.get("name", ""), (" · " + cat) if cat else ""))
    print("=" * 72)
    for k, v in out:
        print("  %-8s %s" % (k, v))
    print("-" * 72)
    print("  %d점  %s" % (score, verdict))
    print("  참고: 학습한 글 안에서 센 값과 비교한 규칙 점수다.")


if __name__ == "__main__":
    main()
