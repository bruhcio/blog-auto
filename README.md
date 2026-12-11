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
</p>

<p align="center"><b>한국어</b> · <a href="README.en.md">English</a></p>

내가 쓴 블로그 글 몇 편을 주면 Claude가 말투와 글 구조를 배우고, 그 말투로 새 글을 씁니다. 초안에는 사진 들어갈 자리가 표시되고, 내 글과 얼마나 닮았는지 점수가 붙습니다. 네이버 블로그 운영을 돕는 스킬 9개도 같이 들어 있습니다.

## 먼저 알아 둘 것

- 설치하는 프로그램(EXE)은 없습니다. Claude가 읽고 따라 하는 지시문과, 중간에 Claude가 돌리는 작은 파이썬 스크립트가 전부입니다.
- 초안은 Claude가 씁니다. 스마트에디터에 붙여 넣고, 표시된 자리에 사진을 넣고, 발행 버튼은 직접 누릅니다.
- 알려 주지 않은 가격이나 사용 기간은 지어내지 않고 `{{직접 확인: 가격}}`처럼 빈칸으로 남깁니다.

## 3단계로 시작하기

### 1. 설치

Claude Code에서는 터미널에 두 줄을 넣습니다.

```bash
git clone https://github.com/bruhcio/blog-auto.git
cp -r blog-auto/skills/* ~/.claude/skills/
```

Claude 앱(웹, 데스크톱, 모바일)에서는 `skills/blog-auto` 폴더를 zip으로 묶어 **사용자 정의 → 스킬 → 스킬 업로드**로 올립니다. 다른 설치 방법은 [더 자세히](#더-자세히)에 있습니다.

### 2. 내 글 학습 (처음 한 번)

```
/blog-auto 학습
```

평소 쓴 글 3~10편을 붙여 넣습니다. 글에서 전체 선택(Ctrl+A)하고 복사해 붙이면 됩니다. 사진, 인용구, 링크 카드에서 딸려 온 글자는 알아서 지웁니다. 리뷰와 일상처럼 종류가 섞여 있으면 글마다 종류를 알려 주세요.

학습이 끝나면 Claude가 찾은 말투 특징을 보여 주고, 짧은 테스트 글을 써서 내 말투 같은지 묻습니다.

### 3. 쓰기

```
/blog-auto 지난주에 산 만년필 리뷰 써줘
```

Claude가 필요한 정보(가격, 쓴 기간, 좋았던 점, 아쉬운 점)를 한 번에 묻고, 받은 답만으로 씁니다. 받는 것은 네 가지입니다.

1. 에디터에 붙여 넣을 본문 (`[사진: 다이얼 정면, 자연광]` 같은 사진 자리 포함)
2. 찍어야 할 사진 목록
3. 아직 남은 빈칸
4. 말투 점수

## 스킬 10개, 언제 쓰나

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/skillmap-dark.svg">
    <img alt="스킬 지도: 쓰기 전(nb-keyword, nb-plan), 쓰기(blog-auto, nb-review, nb-repurpose), 쓴 뒤(nb-post, nb-human), 운영(nb-audit, nb-profile, nb-neighbor)" src="assets/skillmap-light.svg" width="100%">
  </picture>
</p>

처음엔 `blog-auto` 하나로 충분하고, 나머지는 필요할 때 더하면 됩니다. 스킬 이름을 외울 필요는 없습니다. 아래 예시처럼 평소 말로 부탁하면 Claude가 맞는 스킬을 고릅니다.

| 스킬 | 이럴 때 | 이렇게 말하면 |
| --- | --- | --- |
| **`blog-auto`** | 내 말투로 글을 쓰고 싶을 때 | "블로그 말투 학습해줘" / "이 만년필 리뷰 써줘" |
| `nb-keyword` | 무슨 키워드로 쓸지 고민될 때 | "이 키워드도구 표로 쓸 만한 키워드 골라줘" |
| `nb-plan` | 이번 주에 뭘 올릴지 정할 때 | "이번 주 발행 계획 짜줘" |
| `nb-review` | 체험단이나 협찬 후기를 쓸 때 | "협찬받은 이어폰 후기 써줘" |
| `nb-repurpose` | 영상이나 인스타 글을 블로그로 옮길 때 | "이 유튜브 대본으로 블로그 글 뽑아줘" |
| `nb-post` | 발행 직전에 제목과 본문을 점검할 때 | "제목 후보 채점해줘" / "발행 전 점검해줘" |
| `nb-human` | 글에서 AI 티를 지우고 싶을 때 | "AI 티 안 나게 다듬어줘" |
| `nb-audit` | 지난 글 중 뭐가 잘됐는지 볼 때 | "블로그 통계 보고 잘된 글 알려줘" |
| `nb-profile` | 블로그 이름, 소개글, 카테고리를 손볼 때 | "내 블로그 홈 점검해줘" |
| `nb-neighbor` | 이웃 댓글이나 서로이웃 메시지를 쓸 때 | "이 글에 달 댓글 써줘" |

## 자주 하는 일

### 리뷰 한 편 올리기

1. `/blog-auto 학습` (처음 한 번만)
2. "○○ 리뷰 써줘"
3. 찍은 사진을 올리면 Claude가 사진마다 들어갈 자리를 짝지어 줍니다
4. 에디터에 붙여 넣고 발행

### 키워드부터 정하고 쓰기

1. 키워드도구 표를 주고 쓸 만한 키워드를 골라 달라고 합니다 (`nb-keyword`)
2. 고른 키워드로 "리뷰 써줘"
3. "발행 전 점검해줘" (`nb-post`)

### 블로그 전체 손보기

1. "블로그 홈 점검해줘" (`nb-profile`)
2. 지난 글 통계를 주고 뭐가 잘됐는지 묻습니다 (`nb-audit`)
3. "다음 4주 계획 짜줘" (`nb-plan`)

## 지키는 것

- 내가 준 답과 원래 글에 없는 경험, 숫자, 가격은 쓰지 않습니다.
- 본인 글로만 학습합니다. 다른 사람 블로그를 넣어 그 사람 말투를 흉내 내지 않습니다.
- 협찬 글은 제목이나 첫 부분에 협찬 표시를 넣습니다. 공정거래위원회 「추천·보증 등에 관한 표시·광고 심사지침」이 블로그에 요구하는 방식이고, "소정의 수수료를 받을 수 있음" 같은 조건부 문구는 점검에서 걸러냅니다.
- 점수는 이 저장소의 규칙으로 계산합니다. AI 탐지기 판정도, 네이버 기준도 아니고, 상위 노출을 보장하지 않습니다.
- 스크립트는 파이썬 표준 라이브러리만 쓰고 인터넷에 접속하지 않습니다.

## 더 자세히

<details>
<summary><b>작동 방식</b></summary>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
  <img alt="작동 흐름: 01 학습, 02 쓰기, 03 점검은 Claude가, 04 발행은 사용자가 한다" src="assets/flow-light.svg" width="100%">
</picture>

AI에게 블로그 글을 맡기면 보통 "오늘은 ~에 대해 알아보겠습니다"로 시작하는 글이 나옵니다. blog-auto는 내 글을 먼저 읽고 어미 비율, 이모티콘 빈도, 여러 글에 반복된 문구, 사진 위치를 셉니다. 쓸 때도 점검할 때도 그 숫자를 기준으로 삼습니다.

</details>

<details>
<summary><b>설치 방법 전체</b></summary>

<br>

Claude Code:

```bash
git clone https://github.com/bruhcio/blog-auto.git

cp -r blog-auto/skills/* ~/.claude/skills/                       # 전부
cp -r blog-auto/skills/blog-auto ~/.claude/skills/               # blog-auto만
cp -r blog-auto/skills/nb-keyword blog-auto/skills/nb-post ~/.claude/skills/   # 골라서
```

Windows PowerShell:

```powershell
git clone https://github.com/bruhcio/blog-auto.git
Copy-Item -Recurse blog-auto\skills\* "$HOME\.claude\skills\"          # 전부
Copy-Item -Recurse blog-auto\skills\blog-auto "$HOME\.claude\skills\"   # blog-auto만
```

플러그인으로 한 번에:

```
/plugin marketplace add bruhcio/blog-auto
/plugin install blog-auto
```

Claude 앱(웹, 데스크톱, 모바일): 스킬 폴더 하나를 zip 하나로 묶어 **사용자 정의 → 스킬 → "+" → 스킬 업로드**로 올립니다. zip을 열었을 때 맨 위에 `blog-auto/` 같은 폴더가 있어야 하고, 코드 실행이 켜져 있어야 스크립트가 돕니다. 한 번 올리면 같은 계정의 모바일 앱에서도 쓸 수 있습니다.

```bash
cd blog-auto/skills && for d in *; do zip -r ../../$d.zip $d; done
```

Claude 앱은 대화가 끝나면 파일이 남지 않습니다. 학습을 마치면 `/blog-auto 내보내기`로 내 전용 스킬 파일(`blog-<이름>.skill`)을 받아 따로 올려 두세요. 그 뒤로는 "블로그 글 써줘"만 해도 내 말투로 씁니다.

</details>

<details>
<summary><b>blog-auto 명령</b></summary>

<br>

| 명령 | 하는 일 |
| --- | --- |
| `/blog-auto 학습` | 내 글로 말투와 구조 프로필 만들기 |
| `/blog-auto` + 쓸 글 | 프로필 말투로 새 글 쓰기 |
| `/blog-auto 사진` | 올린 사진을 글의 사진 자리에 번호로 짝짓기 |
| `/blog-auto 점검` | 초안이 내 말투와 얼마나 닮았는지 점수 매기기 |
| `/blog-auto 내보내기` | 학습 결과를 내 전용 스킬 파일로 묶기 (Claude 앱용) |

영어로 `learn`, `photos`, `check`, `export`라고 써도 됩니다.

</details>

<details>
<summary><b>학습 결과 예시</b></summary>

<br>

`examples/`의 가상 글 3편으로 돌린 결과입니다.

```
$ python3 scripts/learn.py 리뷰=review-1.txt 리뷰=review-2.txt 일상=story-1.txt

| 어미 비율 | 평서 반말(~다) 54.8%, 명사 끝(메모체) 22.6%, 명사형(~함/~음/~임) 12.9%, 물음표 끝 9.7% |
| 이모티콘 (1000자당) | ㅋ 4.15, ㅎ 4.15 |
| 물음표 흐리기 | 문장의 6.5% |

여러 글에 반복된 표현 (고정 문구 후보):
- "써보면 확실히 편하다는 느낌?" — 2편
- "디테일 포인트는 클립인데" — 2편
- "우선 이 펜의 핵심은" — 2편
```

Claude는 이 숫자로 `voice.md`(원문 예시를 붙인 말투 규칙)와 종류별 템플릿(사진 자리와 고정 문구 포함)을 만듭니다.

</details>

<details>
<summary><b>말투 점검 예시</b></summary>

<br>

같은 프로필에 초안 두 개를 넣어 본 결과입니다.

```
$ python3 scripts/check.py draft-ai.md --profile report.json --category 리뷰

  어미       습니다체: 원글 0% / 초안 100%  예) 오늘은 파이롯트 카쿠노 만년필에 대해 알아보겠습니다.
  이모티콘   원글엔 ㅋ가 1000자당 2.6번인데 초안엔 없다
  물음표     원글은 문장의 8%에서 '~느낌?'처럼 물음표로 흐리는데 초안엔 없다
  고정 문구  쓴 것 0 / 후보 4
  상투어     원글에 없던 표현: 알아보겠습니다, 도움이 되셨, 활용하, 다양한, 완벽한, 또한, 결론적으로
  사진       사진 자리 1개. 이 종류 원글은 3~4장
  0점  다시 써야 한다

$ python3 scripts/check.py draft-mine.md --profile report.json --category 리뷰

  어미       원글과 차이 6%p
  고정 문구  쓴 것 3 / 후보 4
  빈칸       2개 남음: 기간, 가격
  사진       사진 자리 3개 (원글 평균 3.5장)
  97점  내 말투에 가깝다
```

상투어는 내 원글에 한 번도 없던 표현만 짚습니다. 평소에 "또한"을 자주 쓰는 사람이면 걸리지 않습니다.

</details>

<details>
<summary><b>nb 스킬의 도구</b></summary>

<br>

| 스킬 | 도구 | 하는 일 |
| --- | --- | --- |
| `nb-keyword` | `keyword.py` | 월간 검색수, 모바일 비중, 검색수 ÷ 문서 수(기회 비율) |
| `nb-post` | `titlescore.py` | 제목 후보를 6항목으로 채점해 순위 매기기 |
| `nb-post` | `postlint.py` | 키워드 위치와 반복, 문단 길이, 사진 간격, 협찬 표시, 해시태그 |
| `nb-human` | `humanize.py`, `detect.py` | 줄표와 보이지 않는 문자 정리, 다섯 기준으로 채점 |
| `nb-audit` | `audit.py` | 글마다 조회수를 내 블로그 중앙값과 비교, 일평균 조회수, 체류시간 |
| `nb-profile` | `rubric.json` | 블로그 홈 12항목 100점 점검표 |

```
$ python3 skills/nb-post/titlescore.py titles.txt --keyword "성수 카페"

-> 100.0 좋음  성수 카페 아인슈페너 6,500원, 토요일 웨이팅 40분 후기
    71.5 보통  성수 카페 추천
          가장 약한 항목: 구체성 (0)
    41.2 약함  오늘 다녀온 카페 이야기
          - 키워드 일부만 있다
```

</details>

<details>
<summary><b>스킬끼리 주고받는 파일</b></summary>

<br>

Claude Code에서는 학습 결과와 계획이 폴더 하나에 모이고, 스킬들이 같은 파일을 읽습니다.

| 파일 (`~/.claude/blog-auto/<블로그>/`) | 쓰는 스킬 | 읽는 스킬 |
| --- | --- | --- |
| `voice.md`, `templates/`, `report.json` | blog-auto (학습) | 전부 |
| `keywords.md` | nb-keyword | blog-auto, nb-post, nb-plan |
| `plan.md` | nb-plan | blog-auto, nb-post |
| `log.md` | nb-post, nb-audit | nb-plan |

blog-auto 없이 nb 스킬만 쓸 때는 `templates/voice-manual.md`를 그 폴더에 `voice.md`로 복사해 직접 채우면 됩니다.

</details>

<details>
<summary><b>저장소 구조</b></summary>

<br>

```
skills/
├── blog-auto/          말투 학습 + 쓰기 (메인)
│   ├── SKILL.md
│   ├── scripts/        naverclean.py, learn.py, check.py
│   ├── templates/      학습 전 기본 골격 (review, story, info)
│   └── references/     voice.md 형식, 개인 스킬 내보내기 형식
├── nb-keyword/         keyword.py
├── nb-post/            titlescore.py, postlint.py
├── nb-human/           humanize.py, detect.py, slop.json
├── nb-audit/           audit.py
├── nb-profile/         rubric.json
└── nb-review/ nb-plan/ nb-neighbor/ nb-repurpose/
templates/voice-manual.md   nb 스킬만 쓸 때 채우는 말투 질문지
examples/                   README 예시에 쓴 가상 글
```

</details>

<details>
<summary><b>자주 묻는 것</b></summary>

<br>

**사진도 넣어 주나요?**
사진은 직접 넣습니다. 글에는 `[사진: 다이얼 정면, 자연광] (필수)`처럼 자리와 찍을 것이 표시되고, 촬영 목록도 따로 받습니다. 사진을 먼저 올리면 어느 사진이 어느 자리에 들어갈지 번호로 짝지어 줍니다.

**네이버 말고 다른 블로그도 되나요?**
됩니다. 붙여 넣기 흔적 정리는 네이버 스마트에디터에 맞춰져 있지만, 학습과 점검은 한국어 글이면 어디서 쓴 글이든 됩니다.

**글이 몇 편 있어야 하나요?**
3편부터 쓸 만하고 5편 이상이면 안정적입니다. 한 종류에 2편 이상 있으면 그 종류의 고정 문구까지 잡습니다.

**블로그에 자동으로 올려 주나요?**
아니요. 네이버 블로그는 공식 글쓰기 API가 없고, 자동화 도구로 올린 글은 운영정책상 제한될 수 있습니다. 협찬 표시나 사진 속 개인정보는 사람이 확인하고 올리는 게 맞다고 봤습니다.

</details>

## 출처 표기

MIT 라이선스라 누구나 쓰고, 고치고, 다시 배포할 수 있습니다. 코드나 문서를 복사해 쓸 때는 [LICENSE](LICENSE)의 저작권 표시를 같이 넣어 주세요. 고쳐서 공개하거나 소개할 때 한 줄 남겨 주면 고맙겠습니다.

```
blog-auto by bruhcio — https://github.com/bruhcio/blog-auto
```

```markdown
[![made with blog-auto](https://img.shields.io/badge/made%20with-blog--auto-DB2777?style=flat-square)](https://github.com/bruhcio/blog-auto)
```

저장소 페이지 오른쪽의 "Cite this repository"에서 인용 문구를 바로 복사할 수도 있습니다.

## 만든 계기

[Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)(MIT)의 구성을 따랐습니다. 스킬마다 실제로 돌아가는 스크립트를 두고, 말투 파일 하나를 여러 스킬이 같이 읽는 방식입니다. nb 스킬은 그 인스타 스킬들을 네이버 블로그와 한국어에 맞게 다시 쓴 것이고, 말투 학습(`learn.py`), 말투 점검(`check.py`), 개인 스킬 내보내기는 이 저장소에서 새로 만들었습니다.

## 라이선스

MIT © 2026 Jinho Yoon ([bruhcio](https://github.com/bruhcio))
