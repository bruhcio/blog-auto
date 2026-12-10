#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

내가 쓴 블로그 글들을 읽고 말투와 글 구조를 숫자로 정리한다.

    python3 learn.py 시계=post1.txt 시계=post2.txt 향수=post3.txt 일상=post4.txt
    python3 learn.py posts/*.txt --out profile/          # 종류 없이
    python3 learn.py 시계=post1.txt --out profile/ --name "내 블로그"

- 파일 하나에 글 하나. 네이버 글을 통째로 복사해 붙여 넣은 그대로 두면 된다
  (사진·인용구·링크 카드 흔적을 알아서 정리한다).
- '종류=경로'로 주면 종류별로 글 구조(소제목 순서, 사진 수, 반복 문구)를 따로 뽑는다.
- 결과: report.md (사람이 읽는 요약), report.json (check.py가 읽는 값),
  cleaned/ (정리된 글 사본)

이 스크립트는 숫자와 반복 패턴만 찾는다. 말투를 문장으로 정리하는 일(voice.md)과
템플릿 만들기는 이 결과를 보고 Claude가 한다. 표준 라이브러리만 쓴다.
"""
import argparse
import json
import os
import re
import statistics
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from naverclean import body_lines, clean, is_marker  # noqa: E402

SENT_SPLIT = re.compile(r"(?<=[.?!])\s+")
EMOTICON = {
    "ㅋ": re.compile(r"ㅋ{2,}"),
    "ㅎ": re.compile(r"ㅎ+"),
    "ㅠ/ㅜ": re.compile(r"[ㅠㅜ]{2,}"),
    "ㄷㄷ": re.compile(r"ㄷ{2,}"),
    ";;": re.compile(r";{2,}"),
    "이모지": re.compile("[\U0001F300-\U0001FAFF☀-➿]"),
}
ENDING_RULES = [
    ("습니다체", re.compile(r"(습니다|습니까|ㅂ니다|입니다|니다|세요|십시오)$")),
    ("해요체", re.compile(r"(요|죠|에요|예요|어요|아요|해요|네요|군요|래요|대요)$")),
    ("명사형(~함/~음/~임)", re.compile(r"([함음임됨짐줌봄옴감옴씀]|했음|였음|었음|았음|없음|있음|같음|좋음|싫음)$")),
    ("평서 반말(~다)", re.compile(r"(다|이다|였다|했다|한다|된다|있다|없다|같다|싶다)$")),
    ("구어 반말(~어/~지/~네)", re.compile(r"(어|아|지|네|냐|야|게|걸|래|듯|듯함|듯하다)$")),
    ("이어지는 줄(는데/고/서로 끊김)", re.compile(r"(는데|은데|인데|던데|고|며|면|서|니까|라서|해서|지만|는|은|을|의|에|랑|하고|이랑)$")),
]
SPEC_LINE = re.compile(r"^[^:：]{2,30}\s*[:：]\s*\S")
STARTERS_SKIP = {"[", "#"}
# AI가 쓴 한국어 글에 자주 나오는 표현. 학습한 글에 없던 것만 check.py가 짚는다.
CLICHES = [
    "알아보겠습니다", "알아볼게요", "알아보았습니다", "도움이 되셨", "궁금한 점은 댓글", "이상으로",
    "활용하", "활용해", "진행하", "진행해", "제공하", "제공해", "기여하", "역할을 하",
    "다양한", "혁신적", "획기적", "효과적", "완벽한", "총정리", "주목받고 있", "각광받",
    "라고 할 수 있", "인 셈이", "또한", "나아가", "이와 더불어", "결론적으로", "요약하자면",
    "뿐만 아니라", "에 있어서", "을 통해", "를 통해", "하는 것이 중요", "놓치지 마세요",
    "그렇다면", "과연", "—",
]


def is_label(line):
    """스펙 줄, 별점 줄, 짧은 라벨 줄은 말투 통계에서 뺀다 (구조 통계에서 따로 센다)"""
    t = line.strip()
    if "⭐" in t:
        return True
    m = re.match(r"^[^:：]{2,30}\s*[:：]\s*(.+)$", t)
    if m and len(m.group(1)) <= 35:
        return True
    if len(t.split()) <= 3 and not re.search(r"[ㅋㅎㅠㅜ?!.~]", t) and ending_of(t) in ("명사 끝(메모체)", "숫자·영문 끝(스펙/메모)"):
        return True
    return False


def sentences_of(lines):
    out = []
    for l in lines:
        if is_label(l):
            continue
        for s in SENT_SPLIT.split(l.strip()):
            s = s.strip()
            if s:
                out.append(s)
    return out


def strip_tail(s):
    s = re.sub(r"[\s.!?~^;,)\]…]+$", "", s)
    s = re.sub(r"\s*(ㅋ+|ㅎ+|[ㅠㅜ]+|ㄷ+|;+)+$", "", s)
    s = re.sub(r"[\s.!?~^;,)\]…]+$", "", s)
    return s


def ending_of(s):
    s2 = strip_tail(s)
    if not s2:
        return "기타"
    if s.rstrip(" .~").endswith("?"):
        return "물음표 끝(질문·흐리기)"
    if re.search(r"[A-Za-z0-9]$", s2):
        return "숫자·영문 끝(스펙/메모)"
    for name, rx in ENDING_RULES:
        if rx.search(s2):
            return name
    return "명사 끝(메모체)"


def mid_question(s):
    """문장 끝이 아닌 자리의 물음표, 또는 '~느낌?' 같은 흐리기"""
    body = s.rstrip(" .!~")
    inner = body[:-1] if body.endswith("?") else body
    return "?" in inner or bool(re.search(r"(느낌|정도|랄까|같은데|인가|일까|건가)\?+$", body))


def ngrams(words, n):
    return [" ".join(words[i:i + n]) for i in range(len(words) - n + 1)]


def analyze(posts):
    """posts: [(category, name, cleaned_lines)]"""
    allsents, per_post_sents = [], []
    text_all = ""
    for cat, name, lines in posts:
        bl = body_lines(lines)
        ss = sentences_of(bl)
        per_post_sents.append(ss)
        allsents += ss
        text_all += "\n".join(bl) + "\n"
    nchar = max(1, len(re.sub(r"\s", "", text_all)))

    endings = Counter(ending_of(s) for s in allsents)
    total = max(1, sum(endings.values()))
    ending_share = {k: round(v / total * 100, 1) for k, v in endings.most_common()}

    emo = {k: round(len(rx.findall(text_all)) * 1000 / nchar, 2) for k, rx in EMOTICON.items()}
    longest_k = max((len(m) for m in re.findall(r"ㅋ+", text_all)), default=0)

    lens = [len(s) for s in allsents]
    sent_len = {
        "평균": round(statistics.mean(lens), 1) if lens else 0,
        "중앙값": statistics.median(lens) if lens else 0,
        "변동계수": round(statistics.pstdev(lens) / statistics.mean(lens), 2) if len(lens) > 1 else 0,
    }
    mq = sum(1 for s in allsents if mid_question(s))
    excl = sum(1 for s in allsents if "!" in s)

    starters = Counter()
    for s in allsents:
        w = s.split()
        if w and w[0][0] not in STARTERS_SKIP:
            starters[re.sub(r"[,.]$", "", w[0])] += 1

    # 여러 글에 반복해서 나온 2~5어절 표현
    seen = defaultdict(set)
    for idx, ss in enumerate(per_post_sents):
        for s in ss:
            w = re.sub(r"[^\w가-힣?~ ]", " ", s).split()
            for n in (5, 4, 3, 2):
                for g in ngrams(w, n):
                    seen[g].add(idx)
    multi = [(g, len(ix)) for g, ix in seen.items() if len(ix) >= 2 and len(g) >= 5]
    multi.sort(key=lambda x: (-x[1], -len(x[0])))
    phrases = []
    for g, c in multi:
        if any(g in p for p, _ in phrases):
            continue
        phrases.append((g, c))
        if len(phrases) >= 25:
            break

    cl = {c: text_all.count(c) for c in CLICHES}
    return {
        "상투어 사용 횟수": cl,
        "문장 수": len(allsents),
        "글자 수(공백 제외)": nchar,
        "어미 비율(%)": ending_share,
        "이모티콘(1000자당)": emo,
        "가장 긴 ㅋ": longest_k,
        "문장 길이": sent_len,
        "물음표 흐리기 비율(%)": round(mq / max(1, len(allsents)) * 100, 1),
        "느낌표 문장 비율(%)": round(excl / max(1, len(allsents)) * 100, 1),
        "문장 첫마디 상위": starters.most_common(15),
        "반복 표현(글 2편 이상)": phrases,
    }


def structure(posts):
    """종류별 구조: 반복 소제목/라벨 줄, 순서, 사진 수, 별점, 스펙 항목"""
    lines_in = defaultdict(set)
    order = defaultdict(list)
    photos, videos, links, words = [], [], [], []
    stars = 0
    spec_keys = Counter()
    tags = 0
    for idx, (_, _, lines) in enumerate(posts):
        p = sum(1 for l in lines if l.strip().startswith("[사진"))
        v = sum(1 for l in lines if l.strip().startswith("[동영상"))
        lk = sum(1 for l in lines if l.strip().startswith("[링크 카드"))
        photos.append(p)
        videos.append(v)
        links.append(lk)
        words.append(len(re.sub(r"\s", "", "\n".join(body_lines(lines)))))
        for l in lines:
            s = l.strip()
            if not s or is_marker(s):
                continue
            key = re.sub(r"\s+", " ", s.lstrip("# ").strip())
            if len(key) <= 20:
                lines_in[key].add(idx)
            if "⭐" in s:
                stars += 1
            m = re.match(r"^([^:：]{2,30})\s*[:：]\s*\S", s)
            if m and len(s) < 80:
                spec_keys[m.group(1).strip()] += 1
            tags += len(re.findall(r"(?<!\S)#[^\s#]+", s))
        for l in lines:
            s = l.strip()
            if s.startswith("## "):
                order[idx].append(s[3:])
    n = len(posts)
    recurring = sorted(
        [(k, len(v)) for k, v in lines_in.items() if len(v) >= max(2, (n + 1) // 2)],
        key=lambda x: -x[1],
    )
    # 반복 라벨이 글 안에서 대체로 나오는 순서
    pos = defaultdict(list)
    for idx, (_, _, lines) in enumerate(posts):
        flat = [re.sub(r"\s+", " ", l.strip().lstrip("# ").strip()) for l in lines]
        for k, _ in recurring:
            if k in flat:
                pos[k].append(flat.index(k) / max(1, len(flat)))
    skeleton = sorted(pos, key=lambda k: statistics.mean(pos[k]))
    return {
        "글 수": n,
        "평균 글자 수": round(statistics.mean(words)) if words else 0,
        "사진 수(평균/최소/최대)": [round(statistics.mean(photos), 1), min(photos), max(photos)] if photos else [0, 0, 0],
        "동영상 수(평균)": round(statistics.mean(videos), 1) if videos else 0,
        "링크 카드 수(평균)": round(statistics.mean(links), 1) if links else 0,
        "인용구 소제목(글별)": [order[i] for i in range(n)],
        "반복 라벨 줄(순서대로)": [(k, len(pos[k])) for k in skeleton],
        "별점 줄 수": stars,
        "'항목 : 값' 줄 상위": spec_keys.most_common(20),
        "해시태그 수": tags,
    }


def fmt_md(name, overall, by_cat, files):
    L = ["# 말투 학습 결과 — %s" % name, ""]
    L.append("글 %d편: %s" % (len(files), ", ".join("%s(%s)" % (os.path.basename(f), c) for c, f in files)))
    L.append("")
    L.append("## 전체 말투")
    L.append("")
    L.append("| 항목 | 값 |")
    L.append("| --- | --- |")
    L.append("| 문장 수 / 글자 수 | %d / %d |" % (overall["문장 수"], overall["글자 수(공백 제외)"]))
    L.append("| 어미 비율 | %s |" % ", ".join("%s %s%%" % (k, v) for k, v in overall["어미 비율(%)"].items()))
    L.append("| 이모티콘 (1000자당) | %s |" % ", ".join("%s %s" % (k, v) for k, v in overall["이모티콘(1000자당)"].items() if v))
    L.append("| 가장 길게 쓴 ㅋ | %d자 |" % overall["가장 긴 ㅋ"])
    sl = overall["문장 길이"]
    L.append("| 문장 길이 | 평균 %s자, 중앙값 %s자, 변동계수 %s |" % (sl["평균"], sl["중앙값"], sl["변동계수"]))
    L.append("| 물음표 흐리기 | 문장의 %s%% |" % overall["물음표 흐리기 비율(%)"])
    L.append("| 느낌표 | 문장의 %s%% |" % overall["느낌표 문장 비율(%)"])
    L.append("")
    L.append("문장 첫마디 상위: " + ", ".join("%s(%d)" % x for x in overall["문장 첫마디 상위"]))
    L.append("")
    L.append("여러 글에 반복된 표현 (고정 문구 후보):")
    for g, c in overall["반복 표현(글 2편 이상)"]:
        L.append("- \"%s\" — %d편" % (g, c))
    for cat, d in by_cat.items():
        st, ov = d["structure"], d["voice"]
        L.append("")
        L.append("## 종류: %s (%d편)" % (cat, st["글 수"]))
        L.append("")
        L.append("- 평균 %d자, 사진 평균 %s장 (최소 %s, 최대 %s), 동영상 %s, 링크 카드 %s" % (
            st["평균 글자 수"], *st["사진 수(평균/최소/최대)"], st["동영상 수(평균)"], st["링크 카드 수(평균)"]))
        L.append("- 어미: " + ", ".join("%s %s%%" % (k, v) for k, v in list(ov["어미 비율(%)"].items())[:4]))
        L.append("- 이모티콘(1000자당): " + ", ".join("%s %s" % (k, v) for k, v in ov["이모티콘(1000자당)"].items() if v))
        L.append("- 별점 줄 %d개, 해시태그 %d개" % (st["별점 줄 수"], st["해시태그 수"]))
        if st["반복 라벨 줄(순서대로)"]:
            L.append("- 반복되는 라벨 줄(글 속 순서): " + " → ".join("%s(%d편)" % x for x in st["반복 라벨 줄(순서대로)"]))
        if st["'항목 : 값' 줄 상위"]:
            L.append("- '항목 : 값' 줄: " + ", ".join("%s(%d)" % x for x in st["'항목 : 값' 줄 상위"][:15]))
        for i, o in enumerate(st["인용구 소제목(글별)"]):
            if o:
                L.append("- 글 %d 인용구 소제목: %s" % (i + 1, " / ".join(o)))
        L.append("- 이 종류의 반복 표현: " + ", ".join("\"%s\"" % g for g, _ in ov["반복 표현(글 2편 이상)"][:10]))
    L.append("")
    L.append("> 숫자는 이 글들 안에서만 센 값이다. 글이 적을수록 우연이 섞인다. 3편 이상이면 쓸 만하고 5편 이상이면 안정적이다.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("posts", nargs="+", help="[종류=]파일경로")
    ap.add_argument("--out", default="profile", help="결과 폴더 (기본: profile)")
    ap.add_argument("--name", default="내 블로그")
    a = ap.parse_args(argv)

    files = []
    for p in a.posts:
        if "=" in p and not os.path.exists(p):
            cat, path = p.split("=", 1)
        else:
            cat, path = "전체", p
        files.append((cat.strip() or "전체", path))

    posts = []
    os.makedirs(os.path.join(a.out, "cleaned"), exist_ok=True)
    for cat, path in files:
        raw = open(path, encoding="utf-8", errors="replace").read()
        lines = clean(raw)
        posts.append((cat, os.path.basename(path), lines))
        with open(os.path.join(a.out, "cleaned", "%s_%s" % (cat, os.path.basename(path))), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    overall = analyze(posts)
    by_cat = {}
    for cat in dict.fromkeys(c for c, _ in files):
        sub = [p for p in posts if p[0] == cat]
        by_cat[cat] = {"voice": analyze(sub), "structure": structure(sub)}

    report = {"name": a.name, "overall": overall, "categories": by_cat,
              "files": [{"category": c, "file": os.path.basename(f)} for c, f in files]}
    with open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    md = fmt_md(a.name, overall, by_cat, files)
    with open(os.path.join(a.out, "report.md"), "w", encoding="utf-8") as f:
        f.write(md + "\n")
    print(md)
    print("\n저장: %s/report.md, report.json, cleaned/" % a.out)


if __name__ == "__main__":
    main()
