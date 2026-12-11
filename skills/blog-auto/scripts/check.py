#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

새로 쓴 초안이 내 말투와 얼마나 닮았는지 학습 결과(report.json)와 비교한다.

    python3 check.py draft.md --profile profile/report.json
    python3 check.py draft.md --profile profile/report.json --category 시계
    python3 check.py draft.md --profile profile/report.json --sponsored
    python3 check.py draft.md --profile profile/report.json --notes notes.txt

보는 것
- 어미 비율 (예: 원글은 '~다' 50%, '~습니다' 0%인데 초안에 '~습니다'가 있으면 표시)
- ㅋ·ㅎ·ㅠ 같은 이모티콘 빈도, 물음표 흐리기, 문장 길이
- 내 글에서 반복되던 고정 문구를 썼는지
- 내 글에 없던 AI 상투어 (활용하다, 또한, 알아보겠습니다 …)
- 남은 {{빈칸}}, 사진 자리 수
- 협찬 표시 (블로그 글은 제목 또는 첫 부분에. '소정의 수수료를 받을 수 있음' 같은 조건부 표현은 FAIL)
- 글 여는 방식이 학습한 방식 중 하나인지
- 직접 경험 문장(써 보니, 먹어 보니, 가 보니 …). --notes로 사용자가 준 메모를 넘기면
  메모에 근거가 없는 경험 문장을 짚는다
- 어미 비율 차이가 --ending-warn(기본 15%p) 이상이면 점수가 80점을 넘어도 경고한다

점수는 이 규칙으로만 계산한다. 사람이 읽어 보는 걸 대신하지 않는다.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learn import CLICHES, analyze, ending_of, is_label, opening_of, sentences_of  # noqa: E402
from naverclean import body_lines, clean  # noqa: E402

DISCLOSE = re.compile(r"(협찬|광고|원고료|체험단|제공받|지원받|대가를\s*받|수수료를\s*받|파트너스|#광고|#협찬)")
# 직접 해 본 사람만 쓸 수 있는 감상 (사용, 착용, 시식, 참여, 방문, 대화)
EXPERIENCE = re.compile(
    r"(써\s*보|써봤|써보니|사용해\s*보|사용해보|쓰다\s*보니|쓰면서|차\s*보|차봤|착용|입어\s*보|입어봤|신어\s*보|발라\s*보|뿌려\s*보|뿌려봤|"
    r"먹어\s*보|먹어봤|먹어보니|마셔\s*보|마셔봤|맛이|맛은|식감|향이|향은|잔향|발향|착용감|그립감|손맛|"
    r"가\s*보니|가봤|가보니|들어가\s*보니|방문해\s*보|직접\s*가|다녀와\s*보니|"
    r"참여해\s*보|참여해보|참여하면서|해\s*보니|해보니|들어\s*보니|들어보니|"
    r"이야기해\s*보|얘기해\s*보|물어\s*보니|물어보니|대화해\s*보|말해\s*보니|만나\s*보니|"
    r"느껴졌|느낌이|손에\s*쥐|들어\s*보면|체감)"
)
STOP = set("그리고 그래서 근데 진짜 정말 너무 조금 약간 생각보다 확실히 이거 이건 그냥 나는 내가 제가 이번 오늘".split())
VAGUE = re.compile(r"(수수료를\s*(제공|지급)?\s*받을\s*수|수수료가\s*(지급|발생)될\s*수|대가를\s*받을\s*수(도)?\s*있)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--profile", required=True, help="learn.py가 만든 report.json")
    ap.add_argument("--category", help="비교할 종류 (learn.py에서 준 이름)")
    ap.add_argument("--sponsored", action="store_true", help="협찬·광고·제휴 글이면 켠다")
    ap.add_argument("--notes", help="사용자가 준 경험 메모 파일. 경험 문장이 여기에 근거가 있는지 본다")
    ap.add_argument("--ending-warn", type=float, default=15.0,
                    help="어미 비율 차이(%%p)가 이 값 이상이면 점수와 상관없이 경고 (기본 15)")
    a = ap.parse_args(argv)

    prof = json.load(open(a.profile, encoding="utf-8"))
    cat = a.category if a.category in prof["categories"] else None
    ref = prof["categories"][cat]["voice"] if cat else prof["overall"]
    struct = prof["categories"][cat]["structure"] if cat else None
    used_cliche = prof["overall"].get("상투어 사용 횟수", {})

    raw = open(a.draft, encoding="utf-8").read()
    lines = clean(raw)
    # 말투 통계에서는 채울 칸만 있는 줄과 마크다운 소제목(###)을 뺀다
    vlines = [l for l in lines if not re.match(r"^\s*(\{\{.*\}\}\s*$|#{1,6}\s|제목\s*:)", l)]
    vlines = [re.sub(r"\{\{[^}]*\}\}", "값", l) for l in vlines]
    d = analyze([("draft", "draft", vlines)])
    sents = sentences_of(body_lines(vlines))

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

    # 6. 글 여는 방식
    kinds = []
    if struct and struct.get("여는 방식(글별)"):
        kinds = [k for k, _, _ in struct["여는 방식(글별)"]]
    elif not cat:
        for c in prof["categories"].values():
            kinds += [k for k, _, _ in c["structure"].get("여는 방식(글별)", [])]
    mine, ex = opening_of(lines)
    if kinds:
        known = ", ".join(sorted(set(kinds)))
        if mine in kinds:
            out.append(("여는 방식", "%s (학습한 방식: %s)" % (mine, known)))
        else:
            out.append(("여는 방식", "%s — 학습한 글에 없던 방식. 학습한 방식: %s  첫 문장) %s" % (mine, known, ex[:30])))

    # 7. 직접 경험 문장
    exp = [x for x in sents if EXPERIENCE.search(x) and "{{" not in x]
    if exp:
        if a.notes:
            memo = re.sub(r"\s+", " ", open(a.notes, encoding="utf-8").read())
            def grounded(x):
                words = [re.sub(r"(은|는|이|가|을|를|도|에|에서|으로|로|랑|과|와|만|까지|보다|이라|라)$", "", w)
                         for w in re.findall(r"[가-힣A-Za-z0-9]{2,}", x)]
                words = [w for w in words if len(w) >= 2 and w not in STOP and not EXPERIENCE.search(w)]
                return any(w in memo for w in words)
            loose = [x for x in exp if not grounded(x)]
            if loose:
                score -= min(15, 5 * len(loose))
                out.append(("직접 경험", "메모에 근거가 없는 경험 문장 %d개. {{직접 확인}}으로 바꾼다  예) %s" % (
                    len(loose), " | ".join(x[:30] for x in loose[:3]))))
            else:
                out.append(("직접 경험", "경험 문장 %d개, 모두 메모에 근거 있음" % len(exp)))
        else:
            out.append(("직접 경험", "경험 문장 %d개. 사용자가 준 내용인지 확인 (--notes로 메모를 주면 대조)  예) %s" % (
                len(exp), " | ".join(x[:30] for x in exp[:3]))))
    nconfirm = len(re.findall(r"\{\{\s*(직접 확인|추측 확인)", raw))
    if nconfirm:
        out.append(("확인 칸", "직접 확인·추측 확인 칸 %d개" % nconfirm))

    # 8. 협찬 표시
    head = raw.strip()[:250]
    if VAGUE.search(raw):
        score -= 20
        out.append(("협찬 FAIL", "'수수료를 받을 수 있음' 같은 조건부 표현. 받는다고 단정해서 쓴다"))
    if a.sponsored and not DISCLOSE.search(head):
        score -= 20
        out.append(("협찬 FAIL", "협찬 글인데 제목이나 첫 부분에 표시가 없다 (공정위 추천·보증 심사지침)"))

    score = max(0, round(score))
    verdict = "내 말투에 가깝다" if score >= 80 else ("고칠 곳이 있다" if score >= 60 else "다시 써야 한다")
    warn = []
    if tv >= a.ending_warn:
        warn.append("어미 비율이 원글과 %.0f%%p 다르다 (기준 %.0f%%p). 점수와 상관없이 어미를 다시 맞춘다" % (tv, a.ending_warn))
    for k in keys:
        r, dd = re_.get(k, 0), de_.get(k, 0)
        if abs(r - dd) >= max(20, a.ending_warn + 5):
            warn.append("%s: 원글 %.0f%% / 초안 %.0f%%" % (k, r, dd))
    if warn and score >= 80:
        verdict = "점수는 넘었지만 어미를 고쳐야 한다"
    print("말투 점검  ·  %s%s" % (prof.get("name", ""), (" · " + cat) if cat else ""))
    print("=" * 72)
    for k, v in out:
        print("  %-8s %s" % (k, v))
    print("-" * 72)
    print("  %d점  %s" % (score, verdict))
    for w in warn:
        print("  경고  " + w)
    print("  참고: 학습한 글 안에서 센 값과 비교한 규칙 점수다.")


if __name__ == "__main__":
    main()
