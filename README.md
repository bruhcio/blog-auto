<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="blog-auto: 내 글로 배우고, 내 말투로 쓴다" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-18181B?style=flat-square"></a>
  <img alt="Claude Skill" src="https://img.shields.io/badge/Claude-Skill-DB2777?style=flat-square">
  <img alt="Python standard library only" src="https://img.shields.io/badge/python-stdlib%20only-3F3F46?style=flat-square">
  <img alt="Korean" src="https://img.shields.io/badge/lang-한국어-3F3F46?style=flat-square">
</p>

<p align="center"><b>내가 쓴 블로그 글 몇 편을 주면 말투와 글 구조를 배우고, 그 말투로 새 글을 쓰는 Claude 스킬.</b><br>
사진 들어갈 자리까지 표시해 주고, 발행 전에 "이게 내 말투가 맞나"를 숫자로 점검한다.<br>
키워드 고르기, 주간 계획, 이웃 댓글, 블로그 홈 점검 같은 네이버 블로그 운영 스킬 9개도 같이 들어 있다.</p>

---

## 무엇을 하나

블로그를 오래 쓴 사람은 자기만의 틀이 있다. 리뷰를 여는 첫 문장, 단점을 꺼내는 말버릇,
별점 항목, 사진을 넣는 순서. AI에게 글을 맡기면 이게 다 사라지고 "오늘은 ~에 대해
알아보겠습니다"가 남는다.

`blog-auto`는 반대로 간다. 내 글을 먼저 읽고, 어미 비율과 이모티콘 빈도와 반복 문구와
사진 위치를 센 다음, 그 숫자를 기준으로 쓰고 기준으로 점검한다.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
    <img alt="작동 흐름: 01 학습, 02 쓰기, 03 점검은 Claude가, 04 발행은 사용자가 한다" src="assets/flow-light.svg" width="100%">
  </picture>
</p>

**설치 프로그램(EXE)이 아니다.** Claude가 읽고 따라 하는 지시문과 템플릿, 그리고 Claude가
중간에 실행하는 작은 파이썬 스크립트 묶음이다. 글은 Claude가 쓰고, 사진을 넣고 발행하는 건
사용자가 한다.

## 빠른 시작

### 1. 설치

**Claude Code**

```bash
git clone https://github.com/bruhcio/blog-auto.git

# 전부 (blog-auto + nb 스킬 9개)
cp -r blog-auto/skills/* ~/.claude/skills/

# blog-auto만
cp -r blog-auto/skills/blog-auto ~/.claude/skills/

# 골라서 (예: 키워드와 발행 전 점검만 추가)
cp -r blog-auto/skills/nb-keyword blog-auto/skills/nb-post ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/bruhcio/blog-auto.git
Copy-Item -Recurse blog-auto\skills\* "$HOME\.claude\skills\"          # 전부
Copy-Item -Recurse blog-auto\skills\blog-auto "$HOME\.claude\skills\"   # blog-auto만
```

Claude Code 플러그인으로 한 번에 넣을 수도 있다:

```
/plugin marketplace add bruhcio/blog-auto
/plugin install blog-auto
```

**Claude 앱 (웹 · 데스크톱 · 모바일)**

스킬 폴더 하나를 zip 하나로 묶어서 사용자 정의 > 스킬 > "+" > 스킬 업로드로 올린다.
zip 안 맨 위에 `blog-auto/`(또는 `nb-post/` 등) 폴더가 있어야 한다. 코드 실행이 켜져 있어야
스크립트가 돈다. 올린 스킬은 같은 계정의 모바일 앱에서도 쓸 수 있다.

```bash
cd blog-auto/skills && for d in *; do zip -r ../../$d.zip $d; done
```

### 2. 학습 (처음 한 번)

```
/blog-auto 학습
```

평소 쓴 글 3~10편을 붙여 넣는다. 네이버 블로그 글을 전체 선택(Ctrl+A)해서 복사한 그대로
주면 된다. 사진·인용구·링크 카드 흔적은 스크립트가 알아서 정리한다. 리뷰와 일상처럼
종류가 여럿이면 섞어서 주고 어떤 종류인지 알려 준다.

Claude가 학습 결과를 보여 주고, 테스트 단락을 하나 써서 "이게 내 말투 같은지" 묻는다.

### 3. 쓰기

```
/blog-auto 리뷰 지난주에 산 만년필
/blog-auto 일상 토요일 성수 산책
/blog-auto 후기 문구 박람회 다녀온 것
```

리뷰, 일상, 후기 세 버전으로 나뉜다. 버전을 안 적으면 글 내용으로 고르고, 애매하면 한 번 묻는다.

| 버전 | 다루는 것 | 기본 템플릿 |
| --- | --- | --- |
| 리뷰 | 산 물건, 받은 물건 | `templates/review.md` |
| 일상 | 평가보다 기록이 목적인 하루 | `templates/daily.md` |
| 후기 | 면접, 대외활동, 행사, 클래스, 평가가 목적인 방문 | `templates/experience.md` |

템플릿에 필요한 정보(가격, 쓴 기간, 좋았던 점, 단점)를 한 번에 묻고, 받은 것만으로 쓴다.
모르는 값은 지어내지 않고 `{{직접 확인: 가격}}`으로 남긴다.

### 테스트에서 나온 규칙

실제 글로 돌려 보면서 생긴 문제를 규칙으로 넣었다. 세 버전 모두 따른다.

1. **글 여는 방식은 고른다.** 학습할 때 첫 문단을 여는 방식(대상 소개, 소개 생략, 이전 글
   언급, 첫인상 등)을 버전별로 저장한다. 쓸 때는 학습한 한 편의 흐름을 따르지 않고 주제에
   맞게 고르거나 묻는다
2. **직접 경험 칸.** 사용, 착용, 시식, 참여, 방문, 대화처럼 직접 해 본 사람만 아는 감상은
   사용자가 준 내용으로만 쓰고, 없으면 `{{직접 확인}}` 칸으로 남긴다
3. **추측 표시.** 사진이나 자료만 보고 짐작한 해석은 사실처럼 쓰지 않고, 추측으로 드러내거나
   `{{추측 확인}}` 칸으로 돌린다
4. **대상 확정.** 글이 다루는 대상(제품, 장소, 행사, 사람)이 둘 이상으로 읽히면 쓰기 전에
   묻고, 못 물으면 가정을 글 밖에 적는다
5. **학습 범위 알리기.** 학습 글이 일부만 들어왔으면 어느 부분을 못 배웠는지 알리고, 그 부분
   템플릿은 만들지 않는다
6. **어미 경고.** 점검에서 어미 비율이 원글과 15%p 이상 다르면 점수가 높아도 경고한다

## 명령

| 명령 | 하는 일 |
| --- | --- |
| `/blog-auto 학습` | 내 글로 말투·구조 프로필 만들기 |
| `/blog-auto 리뷰` / `일상` / `후기` + 쓸 글 | 그 버전 템플릿과 프로필 말투로 새 글 |
| `/blog-auto` + 쓸 글 | 버전을 글 내용으로 골라서 새 글 |
| `/blog-auto 사진` | 올린 사진을 글의 사진 자리에 번호로 짝짓기 |
| `/blog-auto 점검` | 초안이 내 말투와 닮았는지 점수 |
| `/blog-auto 내보내기` | 학습 결과를 내 전용 스킬 파일로 묶기 (Claude 앱용) |

nb 스킬은 `/nb-post`, `/nb-keyword`처럼 이름으로 부르거나, "키워드 뭐 쓰지", "블로그 점검해줘"처럼 말하면 된다.

## 학습하면 나오는 것

`examples/`의 가상 글 3편으로 돌린 결과:

```
$ python3 scripts/learn.py 리뷰=review-1.txt 리뷰=review-2.txt 후기=story-1.txt

| 어미 비율 | 평서 반말(~다) 54.8%, 명사 끝(메모체) 22.6%, 명사형(~함/~음/~임) 12.9%, 물음표 끝 9.7% |
| 이모티콘 (1000자당) | ㅋ 4.15, ㅎ 4.15 |
| 물음표 흐리기 | 문장의 6.5% |

여러 글에 반복된 표현 (고정 문구 후보):
- "써보면 확실히 편하다는 느낌?" — 2편
- "디테일 포인트는 클립인데" — 2편
- "우선 이 펜의 핵심은" — 2편
- "이 정도면 만족" — 2편

## 종류: 리뷰 (2편)
- 사진 평균 3.5장 (최소 3, 최대 4)
- 별점 줄 4개, 해시태그 0개
- 글 여는 방식:
  - 대상 소개 — review-1.txt: "무지는 일본 생활용품 브랜드이다."
  - 대상 소개 — review-2.txt: "라미는 독일 필기구 브랜드이다."

## 종류: 후기 (1편)
- 글 여는 방식:
  - 결론부터 — story-1.txt: "결론부터 말하면 생각보다 재밌었음 ㅋㅋㅋ"
```

글이 일부만 들어온 것 같으면(끝이 문장 중간에서 끊김, 같은 버전 다른 글에 다 있는 소제목이
없음, 다른 글의 절반도 안 되는 길이) `## 학습 범위`에 적는다. 사용자가 알려 주면
`--partial 글.txt:끝`처럼 직접 표시한다. 같은 버전의 다른 글로도 채워지지 않는 부분은
"학습 안 된 부분"으로 따로 나오고, 그 부분 템플릿은 만들지 않는다.

이 숫자를 바탕으로 Claude가 `voice.md`(말투 규칙, 원문 예시 포함)와 종류별 템플릿
(`[사진: ...]` 자리, ▶ 고정 문구 포함)을 만든다.

## 점검

같은 프로필에 두 초안을 넣어 본 결과:

```
$ python3 scripts/check.py draft-ai.md --profile report.json --category 리뷰

  어미       습니다체: 원글 0% / 초안 100%  예) 오늘은 파이롯트 카쿠노 만년필에 대해 알아보겠습니다.
  이모티콘     원글엔 ㅋ가 1000자당 2.6번인데 초안엔 없다
  물음표      원글은 문장의 8%에서 '~느낌?'처럼 물음표로 흐리는데 초안엔 없다
  고정 문구    쓴 것 0 / 후보 4
  상투어      원글에 없던 표현: 알아보겠습니다, 도움이 되셨, 활용하, 다양한, 완벽한, 또한, 결론적으로
  사진       사진 자리 1개. 이 종류 원글은 3~4장
  0점  다시 써야 한다

$ python3 scripts/check.py draft-mine.md --profile report.json --category 리뷰

  어미       원글과 차이 6%p
  고정 문구    쓴 것 3 / 후보 4
  빈칸       2개 남음: 기간, 가격
  사진       사진 자리 3개 (원글 평균 3.5장)
  여는 방식    대상 소개 (학습한 방식: 대상 소개)
  직접 경험    경험 문장 1개. 사용자가 준 내용인지 확인 (--notes로 메모를 주면 대조)  예) 써보면 확실히 편하다는 느낌?
  97점  내 말투에 가깝다
```

점수가 80점을 넘어도 어미 비율 차이가 15%p 이상이면 경고가 붙는다. 같은 초안에서 '~다'
두 문장을 '~임'으로 바꾸면:

```
  87점  점수는 넘었지만 어미를 고쳐야 한다
  경고  어미 비율이 원글과 21%p 다르다 (기준 15%p). 점수와 상관없이 어미를 다시 맞춘다
  경고  평서 반말(~다): 원글 67% / 초안 46%
```

사용자가 준 경험 메모를 `--notes notes.txt`로 넘기면, 메모에 근거가 없는 경험 문장(써 보니,
먹어 보니, 가 보니 …)을 짚고 `{{직접 확인}}`으로 바꾸라고 한다.

상투어 목록은 **내 원글에 없던 것만** 짚는다. 평소에 "또한"을 쓰는 사람이면 걸리지 않는다.

## 네이버 블로그 운영 스킬 (nb-*)

blog-auto가 **내 말투로 쓰는 일**을 맡는다면, nb 스킬들은 **블로그를 굴리는 일**을 맡는다.
따로 써도 되고, blog-auto로 학습한 프로필이 있으면 그 말투와 템플릿을 그대로 따라 쓴다.

| 스킬 | 하는 일 | 실제로 돌아가는 도구 |
| --- | --- | --- |
| `nb-keyword` | 검색광고 키워드도구 표로 키워드 후보 순위. 검색 의도와 글 각도 정리 | `keyword.py` — 월간 검색수, 모바일 비중, 검색수 ÷ 문서 수(기회 비율) |
| `nb-post` | 키워드 하나로 글 한 편. 제목 후보 채점, 발행 전 점검 | `titlescore.py` — 제목 6항목 채점 / `postlint.py` — 키워드 위치·반복, 문단 길이, 사진 간격, 협찬 표시, 해시태그 |
| `nb-review` | 맛집·제품·숙소·체험단 후기. 협찬 표시 규칙 | (nb-post의 `postlint.py --sponsored`) |
| `nb-human` | 한국어 AI 문체 정리. 번역투·상투어 표시, 줄표·보이지 않는 문자 제거 | `humanize.py` / `detect.py` — 다섯 기준 채점 |
| `nb-plan` | 한 주 발행 계획과 소통할 이웃 | |
| `nb-neighbor` | 남의 글 댓글, 내 글 답글, 서로이웃 신청 메시지 | |
| `nb-profile` | 블로그 홈 12개 항목 100점 점검, 깎인 곳부터 고친 안 | `rubric.json` |
| `nb-repurpose` | 영상·인스타·노트 → 블로그 글 여러 편, 블로그 → 인스타 | |
| `nb-audit` | 지난 글 조회수·체류시간 분석, 다음 4주에 쓸 것 | `audit.py` — 내 블로그 중앙값 대비 배수, 일평균, 체류시간 |

### 이렇게 이어진다

```
nb-keyword ─┐                        ┌─ nb-post (제목 채점, 발행 전 점검)
nb-plan ────┼─→ /blog-auto 쓰기 ─→ check.py ─┤
            │   (내 말투 + 내 템플릿)         └─ nb-review (협찬 표시)
            │
nb-audit ←──┴── 발행 후 지난 글 분석 → 다음 계획·다음 학습에 반영
```

스킬끼리 주고받는 파일은 Claude Code에서 프로필 폴더 하나에 모인다:

| 파일 (`~/.claude/blog-auto/<블로그>/`) | 쓰는 스킬 | 읽는 스킬 |
| --- | --- | --- |
| `voice.md`, `templates/`, `report.json` | blog-auto (학습) | blog-auto, nb 스킬 전부 |
| `keywords.md` | nb-keyword | blog-auto, nb-post, nb-plan |
| `plan.md` | nb-plan | blog-auto, nb-post |
| `log.md` | nb-post, nb-audit | nb-plan |

blog-auto 없이 nb 스킬만 쓸 때는 `templates/voice-manual.md`를 프로필 폴더에 `voice.md`로 복사해
직접 채우면 된다.

### 도구 예시

```
$ python3 skills/nb-post/titlescore.py titles.txt --keyword "성수 카페"

-> 100.0 좋음  성수 카페 아인슈페너 6,500원, 토요일 웨이팅 40분 후기
    71.5 보통  성수 카페 추천
          가장 약한 항목: 구체성 (0)
          - 짧다(6자). 무엇을 알려 주는 글인지 한 덩어리 더 붙일 수 있다
    41.2 약함  오늘 다녀온 카페 이야기
          - 키워드 일부만 있다

$ python3 skills/nb-post/postlint.py post.md --keyword "성수 카페"

  FAIL '소정의 수수료를 받을 수 있음' 같은 조건부 표현이 있다. 공정위 지침상 명확한 표시로 보지 않는다
  WARN 사진 자리가 하나도 없다
  OK   제목에 키워드가 있다
```

## 파일 구조

```
skills/
├── blog-auto/                    말투 학습 + 쓰기 (메인)
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── naverclean.py         네이버 복사본 정리 (사진·인용구·링크 카드 복원)
│   │   ├── learn.py              말투·구조 통계 → report.md / report.json
│   │   └── check.py              초안 vs 프로필 점수
│   ├── templates/                학습 전 기본 골격 (review 리뷰, daily 일상, experience 후기, info 정보)
│   └── references/               voice.md 형식, 개인 스킬 내보내기 형식
├── nb-keyword/   keyword.py
├── nb-post/      titlescore.py, postlint.py
├── nb-human/     humanize.py, detect.py, slop.json
├── nb-audit/     audit.py
├── nb-profile/   rubric.json
└── nb-review/ nb-plan/ nb-neighbor/ nb-repurpose/   (지시문만)
templates/voice-manual.md         nb 스킬만 쓸 때 직접 채우는 말투 질문지
examples/                         README 예시에 쓴 가상 글
```

학습한 프로필은 Claude Code에서 `~/.claude/blog-auto/<블로그 이름>/`에 저장된다.
Claude 앱은 대화가 끝나면 파일이 남지 않으니 `/blog-auto 내보내기`로 `blog-<이름>.skill`을
받아 스킬로 추가하면 된다. 그러면 모바일에서도 "블로그 글 써줘"만 하면 내 말투로 쓴다.

## 자주 묻는 것

**사진도 넣어 주나?**
사진은 직접 넣는다. 대신 글에 `[사진: 다이얼 정면, 자연광] (필수)`처럼 자리와 찍을 것을
표시하고, 촬영 체크리스트를 준다. 사진을 먼저 올리면 어느 사진이 어느 자리에 들어갈지
번호로 짝지어 준다.

**네이버 말고 다른 블로그도 되나?**
된다. 붙여 넣기 흔적 정리는 네이버 스마트에디터 기준이지만, 학습과 점검은 텍스트면 다 된다.

**글이 몇 편 있어야 하나?**
3편부터 쓸 만하고 5편 이상이면 안정적이다. 종류별로 2편 이상이면 그 종류의 고정 문구를 잡는다.

**블로그에 자동으로 올려 주나?**
아니다. 붙여 넣고 사진 넣고 발행하는 건 사람이 한다. 협찬 표시나 개인정보가 들어간 사진은
사람이 확인하고 올리는 게 맞다고 봤다.

## 지키는 것

- **지어내지 않는다.** 원문과 사용자가 준 정보에 없는 경험·숫자·가격은 쓰지 않는다
- **본인 글로만 학습한다.** 다른 사람 블로그로 그 사람 말투를 흉내 내지 않는다
- **협찬 표시.** 공정거래위원회 「추천·보증 등에 관한 표시·광고 심사지침」에 따라 블로그 협찬
  글은 제목 또는 첫 부분에 표시하도록 하고, "소정의 수수료를 받을 수 있음" 같은 조건부
  문구는 점검에서 걸러낸다
- **점수는 규칙 점수다.** 외부 AI 탐지기 결과가 아니고, 사람이 읽어 보는 걸 대신하지 않는다
- **네이버 공식 기준이 아닌 것은 아니라고 말한다.** 제목 점수, 글 길이·사진 간격 경고, 블로그 홈
  점검표는 모바일 독자를 기준으로 잡은 경험칙이다. 상위 노출을 보장하지 않는다
- 스크립트는 파이썬 표준 라이브러리만 쓰고 네트워크를 쓰지 않는다 (`keyword.py`의 xlsx 읽기만
  openpyxl이 있을 때 쓴다)

## 만든 계기

[Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)(MIT)의
구성을 참고했다. 스킬마다 실제로 돌아가는 스크립트를 두고, 말투 파일을 여러 스킬이 같이 읽는
방식이다. nb 스킬들은 그 인스타 스킬들을 네이버 블로그와 한국어에 맞게 새로 쓴 것이고,
blog-auto의 말투 학습(`learn.py`), 말투 점검(`check.py`), 개인 스킬 내보내기는 이 저장소에서
새로 만들었다. 코드와 지시문은 모두 새로 작성했다.


## 출처 표기

MIT 라이선스라서 누구나 쓰고, 고치고, 다시 배포할 수 있다. 대신 이 저장소의 코드나 문서를
복사해서 쓸 때는 [LICENSE](LICENSE)의 저작권 표시(`Copyright (c) 2026 Jinho Yoon (bruhcio)`)를
같이 넣어야 한다.

고쳐서 공개하거나 글·영상에서 소개할 때는 한 줄 남겨 주면 고맙겠다:

```
blog-auto by bruhcio — https://github.com/bruhcio/blog-auto
```

README에 배지로 달고 싶으면:

```markdown
[![made with blog-auto](https://img.shields.io/badge/made%20with-blog--auto-DB2777?style=flat-square)](https://github.com/bruhcio/blog-auto)
```

저장소 오른쪽의 "Cite this repository"에서 인용 정보를 바로 복사할 수도 있다 ([CITATION.cff](CITATION.cff)).

## 라이선스

MIT © 2026 Jinho Yoon ([bruhcio](https://github.com/bruhcio))
