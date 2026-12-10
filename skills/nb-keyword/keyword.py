#!/usr/bin/env python3
"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

네이버 검색광고 키워드도구에서 받은 표로 블로그 키워드 후보를 정리한다.

    python3 keyword.py keywords.csv
    python3 keyword.py keywords.csv --seed 성수 --max 20000
    python3 keyword.py keywords.xlsx --top 30          # openpyxl이 있으면 xlsx도 읽는다

키워드도구 표의 '연관키워드', '월간검색수(PC)', '월간검색수(모바일)',
'경쟁정도' 열을 찾아 읽는다. 블로그 문서 수를 직접 조사해 '문서수' 열을
붙여 두면 검색수 대비 문서 수(기회 비율)도 계산한다. '< 10'은 5로 본다.

'경쟁정도'는 광고 입찰 경쟁이다. 블로그 상위 노출 경쟁과 같은 값이 아니다.
여기서는 상업성이 높은 키워드인지 보는 참고값으로만 쓴다.
"""
import argparse
import csv
import io
import math
import os
import re
import sys


def num(v):
    s = str(v or "").strip().replace(",", "")
    if not s:
        return None
    if s.startswith("<"):
        return 5.0
    try:
        return float(s)
    except ValueError:
        return None


def read_rows(path):
    if path.lower().endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl  # noqa
        except ImportError:
            sys.exit("xlsx를 읽으려면 openpyxl이 필요합니다. 엑셀에서 CSV로 저장해서 다시 주세요.")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb.active
        return [["" if c is None else str(c) for c in r] for r in ws.iter_rows(values_only=True)]
    raw = sys.stdin.buffer.read() if path == "-" else open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949", "euc-kr"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    delim = "\t" if text.count("\t") > text.count(",") else ","
    return list(csv.reader(io.StringIO(text), delimiter=delim))


def find_header(rows):
    for i, r in enumerate(rows[:10]):
        joined = " ".join(r)
        if "키워드" in joined and "검색" in joined:
            return i
    sys.exit("표에서 '키워드'와 '검색수' 열을 찾지 못했습니다. 키워드도구에서 받은 파일인지 확인해 주세요.")


def col(header, *must, exclude=()):
    for i, h in enumerate(header):
        h2 = re.sub(r"\s", "", h)
        if all(m in h2 for m in must) and not any(x in h2 for x in exclude):
            return i
    return None


def tier(total):
    if total >= 100000:
        return "대형"
    if total >= 10000:
        return "중형"
    if total >= 1000:
        return "소형"
    return "롱테일"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--seed", help="이 낱말이 들어간 키워드만 (공백으로 여러 개)")
    ap.add_argument("--min", type=float, default=0, help="월간 총검색수 하한")
    ap.add_argument("--max", type=float, default=float("inf"), help="월간 총검색수 상한")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--csv", help="결과를 CSV로 저장")
    a = ap.parse_args(argv)

    rows = read_rows(a.file)
    h = find_header(rows)
    header = rows[h]
    ik = col(header, "키워드")
    ipc = col(header, "검색수", "PC")
    imo = col(header, "검색수", "모바일")
    icomp = col(header, "경쟁")
    idocs = col(header, "문서") if col(header, "문서") is not None else col(header, "발행")
    if ik is None or (ipc is None and imo is None):
        sys.exit("키워드/검색수 열을 찾지 못했습니다. 첫 행 머리글: %s" % header)

    seeds = a.seed.split() if a.seed else []
    items = []
    for r in rows[h + 1:]:
        if len(r) <= ik or not r[ik].strip():
            continue
        kw = r[ik].strip()
        if seeds and not all(s in kw.replace(" ", "") for s in seeds):
            continue
        pc = num(r[ipc]) if ipc is not None and ipc < len(r) else 0
        mo = num(r[imo]) if imo is not None and imo < len(r) else 0
        pc, mo = pc or 0, mo or 0
        total = pc + mo
        if not (a.min <= total <= a.max):
            continue
        docs = num(r[idocs]) if idocs is not None and idocs < len(r) else None
        comp = r[icomp].strip() if icomp is not None and icomp < len(r) else ""
        ratio = (total / docs) if docs else None
        items.append({
            "키워드": kw, "PC": pc, "모바일": mo, "합계": total,
            "모바일비중": (mo / total * 100) if total else 0,
            "광고경쟁": comp, "문서수": docs, "기회비율": ratio, "규모": tier(total),
        })

    if not items:
        sys.exit("조건에 맞는 키워드가 없습니다.")

    has_docs = any(i["문서수"] for i in items)
    if has_docs:
        items.sort(key=lambda i: -(i["기회비율"] or 0))
        order = "기회 비율(검색수 ÷ 문서 수) 높은 순"
    else:
        # 문서 수가 없으면 검색 수요를 로그 스케일로 보고, 광고 경쟁 '높음'은 상업 키워드로 표시만 한다
        items.sort(key=lambda i: -math.log10(i["합계"] + 1))
        order = "월간 총검색수 높은 순 (문서수 열이 없어 기회 비율은 계산하지 않음)"

    print("키워드 후보  ·  %s" % order)
    print("=" * 86)
    print("  %-24s %8s %7s %6s %6s %10s %7s" % ("키워드", "총검색", "모바일%", "규모", "광고", "문서수", "기회"))
    for i in items[: a.top]:
        print("  %-24s %8d %6.0f%% %6s %6s %10s %7s" % (
            i["키워드"][:24], i["합계"], i["모바일비중"], i["규모"], i["광고경쟁"] or "-",
            "-" if i["문서수"] is None else "%d" % i["문서수"],
            "-" if i["기회비율"] is None else "%.2f" % i["기회비율"]))
    print("-" * 86)
    counts = {}
    for i in items:
        counts[i["규모"]] = counts.get(i["규모"], 0) + 1
    print("  규모별: " + ", ".join("%s %d개" % (k, v) for k, v in counts.items()))
    if not has_docs:
        print("  문서 수를 붙이면 순위가 더 쓸모 있어집니다: 상위 후보를 네이버 블로그 탭에서 검색해 결과 수를 '문서수' 열에 적어 다시 돌리세요.")
    print("  '광고' 열은 검색광고 입찰 경쟁입니다. 블로그 노출 경쟁과 같은 값이 아닙니다.")

    if a.csv:
        with open(a.csv, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(items[0].keys()))
            w.writeheader()
            w.writerows(items)
        print("  저장: %s" % a.csv)


if __name__ == "__main__":
    main()
