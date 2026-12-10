"""blog-auto (https://github.com/bruhcio/blog-auto) · MIT © 2026 Jinho Yoon (bruhcio)

네이버 블로그 글을 복사해 붙여 넣었을 때 남는 에디터 흔적을 정리한다.

스마트에디터 글을 통째로 복사하면 사진, 인용구, 링크 카드 자리에 이런 줄이 남는다.
    사진 설명을 입력하세요.        → 사진이 있던 자리
    동영상 설명을 입력하세요.      → 동영상이 있던 자리
    AI 활용 설정 / 사진 삭제 / 대표사진 삭제 / 이미지 썸네일 삭제   → 에디터 버튼 글자
    (제목 줄) + 출처 입력           → 인용구 블록 (보통 소제목으로 씀)
    (제목) + (설명) + blog.naver.com 같은 도메인 한 줄 → 링크 카드

clean()은 이 흔적을 [사진], [동영상], ## 소제목, [링크 카드: 제목] 표시로 바꾼다.
learn.py와 check.py가 같이 쓴다. 표준 라이브러리만 쓴다.
"""
import re

PHOTO = re.compile(r"^\s*사진 설명을 입력하세요\.?\s*$")
VIDEO = re.compile(r"^\s*동영상 설명을 입력하세요\.?\s*$")
QUOTE_SOURCE = re.compile(r"^\s*출처 입력\s*$")
NOISE = re.compile(
    r"^\s*(AI 활용 설정|사진 삭제|대표사진 삭제|이미지 썸네일 삭제|동영상 삭제|본문|삭제|"
    r"인용구 \d.*|본문으로 문단 서식 변경|\*|﻿)\s*$"
)
DOMAIN = re.compile(r"^\s*\[?((www\.)?[a-z0-9\-]+(\.[a-z0-9\-]+)+)\]?(\(https?://[^)]*\))?\s*$", re.I)
BULLET_JUNK = re.compile(r"^\s*\*\s*(인용구|본문|삭제).*$")


def clean(text):
    """붙여 넣은 글 한 편을 정리해서 (정리된 줄 목록) 을 돌려준다."""
    raw = [l.replace("﻿", "").rstrip() for l in text.splitlines()]
    out = []
    i = 0
    while i < len(raw):
        line = raw[i]
        s = line.strip()
        if s == "AI 활용 설정":
            # 다음 내용 줄이 '사진/동영상 설명을 입력하세요'가 아니면 그 줄은 사진 캡션이다
            k = i + 1
            while k < len(raw) and not raw[k].strip():
                k += 1
            if k < len(raw) and not (PHOTO.match(raw[k]) or VIDEO.match(raw[k]) or NOISE.match(raw[k])
                                     or QUOTE_SOURCE.match(raw[k])):
                out.append("[사진: 캡션 \"%s\"]" % raw[k].strip()[:60])
                i = k + 1
                continue
            i += 1
            continue
        if BULLET_JUNK.match(line) or NOISE.match(line):
            i += 1
            continue
        if PHOTO.match(line):
            out.append("[사진]")
            i += 1
            continue
        if VIDEO.match(line):
            out.append("[동영상]")
            i += 1
            continue
        if QUOTE_SOURCE.match(line):
            # 바로 앞 내용 줄이 인용구(소제목)였다
            for j in range(len(out) - 1, -1, -1):
                if out[j].strip() and not out[j].startswith("["):
                    if not out[j].startswith("## "):
                        out[j] = "## " + out[j].strip()
                    break
            i += 1
            continue
        m = DOMAIN.match(line)
        if m and out:
            # 링크 카드: 앞의 1~2줄(제목, 설명)을 하나로 접는다
            title = None
            k = len(out) - 1
            taken = 0
            while k >= 0 and taken < 2 and out[k].strip() and not out[k].startswith(("[", "## ")):
                title = out[k].strip()
                k -= 1
                taken += 1
            if title is not None:
                del out[k + 1:]
                out.append("[링크 카드: %s]" % title[:60])
            else:
                out.append("[링크 카드: %s]" % m.group(1))
            i += 1
            continue
        if re.match(r"^\s*https?://\S+\s*$", line):
            out.append("[링크 카드: %s]" % s)
            i += 1
            continue
        out.append(line)
        i += 1
    # 연속 빈 줄 정리
    tidy = []
    for l in out:
        if not l.strip() and tidy and not tidy[-1].strip():
            continue
        tidy.append(l)
    while tidy and not tidy[0].strip():
        tidy.pop(0)
    while tidy and not tidy[-1].strip():
        tidy.pop()
    return tidy


def is_marker(line):
    s = line.strip()
    return s.startswith("[사진") or s.startswith("[동영상") or s.startswith("[링크 카드") or s.startswith("[이미지")


def body_lines(lines):
    """사진/링크 표시와 소제목을 뺀 본문 줄."""
    return [l for l in lines if l.strip() and not is_marker(l) and not l.lstrip().startswith("## ")]
