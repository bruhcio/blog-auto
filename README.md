<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="blog-auto: 내 말투를 학습한 블로그 글 작성 스킬" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-18181B?style=flat-square"></a>
  <img alt="Claude Skill" src="https://img.shields.io/badge/Claude-Skill-DB2777?style=flat-square">
  <img alt="Python standard library only" src="https://img.shields.io/badge/python-stdlib%20only-3F3F46?style=flat-square">
</p>

<p align="center"><b>한국어</b> · <a href="README.en.md">English</a></p>

평소 쓴 블로그 글 몇 편만 넘겨주면 Claude가 말투와 글 구조를 익혀 같은 어투로 새 초안을 써 줍니다. 초안마다 사진이 들어갈 자리가 표시되고, 내 글과 얼마나 닮았는지 점수도 함께 나옵니다. 네이버 블로그 운영을 돕는 보조 스킬 9개도 묶여 있습니다.

## 먼저 알아 둘 점

- 별도 설치 프로그램(EXE) 없음. Claude가 따르는 지시문과 중간에 실행하는 가벼운 파이썬 스크립트 구성
- 초안 작성은 Claude 담당. 스마트에디터 붙여 넣기, 사진 배치, 최종 발행은 사용자가 직접 함
- 알려 주지 않은 가격이나 사용 기간은 임의로 지어내지 않고 `{{직접 확인: 가격}}` 형태의 빈칸으로 유지

## 3단계로 시작하기

### 1. 설치

Claude Code에서는 터미널에 아래 두 줄을 입력합니다.

```bash
git clone https://github.com/bruhcio/blog-auto.git
cp -r blog-auto/skills/* ~/.claude/skills/
```

Claude 앱(웹, 데스크톱, 모바일)에서는 `skills/blog-auto` 폴더를 zip으로 압축해 **사용자 정의 → 스킬 → 스킬 업로드**에 올리면 됩니다. 다른 설치 방법은 [더 자세히](#더-자세히) 참고.

### 2. 내 글 학습 (처음 한 번)

```
/blog-auto 학습
```

평소 써 둔 글 3~10편을 붙여 넣습니다. 블로그 본문을 전체 선택(Ctrl+A)해 복사하고 붙여 넣기만 하면 됩니다. 사진 설명, 인용구, 링크 카드에서 따라온 불필요한 텍스트는 자동으로 걸러냅니다. 리뷰와 일상처럼 글 성격이 섞여 있다면 글마다 종류만 함께 적어 주세요.

학습이 끝나면 Claude가 분석한 말투 특징을 정리해 보여 주고, 짧은 테스트 글을 써서 내 말투와 비슷한지 확인을 요청합니다.

### 3. 글쓰기

```
/blog-auto 지난주에 산 만년필 리뷰 써줘
```

Claude가 글에 필요한 정보(가격, 사용 기간, 좋았던 점, 아쉬운 점)를 한 번에 묻고, 받은 답변만으로 초안을 작성합니다. 출력 구성은 다음 네 가지입니다.

1. 에디터에 바로 붙여 넣을 본문 (`[사진: 다이얼 정면, 자연광]` 같은 사진 자리 포함)
2. 촬영할 사진 목록
3. 아직 채워지지 않은 빈칸 정리
4. 말투 유사도 점수

## 스킬 10개 한눈에 보기

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/skillmap-dark.svg">
    <img alt="스킬 지도: 쓰기 전(nb-keyword, nb-plan), 쓰기(blog-auto, nb-review, nb-repurpose), 쓴 뒤(nb-post, nb-human), 운영(nb-audit, nb-profile, nb-neighbor)" src="assets/skillmap-light.svg" width="100%">
  </picture>
</p>

처음엔 `blog-auto` 하나만 써도 충분하고, 나머지는 필요할 때 덧붙이면 됩니다. 스킬 이름을 일일이 외울 필요 없이 아래처럼 평소 말로 부탁하면 Claude가 상황에 맞는 스킬을 알아서 고릅니다.

| 스킬 | 쓰는 상황 | 요청 예시 |
| --- | --- | --- |
| **`blog-auto`** | 내 말투로 새 글을 쓰고 싶을 때 | "블로그 말투 학습해줘" / "이 만년필 리뷰 써줘" |
| `nb-keyword` | 어떤 키워드로 쓸지 고민될 때 | "이 키워드도구 표에서 쓸 만한 키워드 골라줘" |
| `nb-plan` | 이번 주 발행 일정을 잡을 때 | "이번 주 발행 계획 짜줘" |
| `nb-review` | 체험단이나 협찬 후기를 쓸 때 | "협찬받은 이어폰 후기 써줘" |
| `nb-repurpose` | 영상 대본이나 인스타 글을 블로그로 옮길 때 | "이 유튜브 대본으로 블로그 글 뽑아줘" |
| `nb-post` | 발행 직전 제목과 본문을 점검할 때 | "제목 후보 채점해줘" / "발행 전 점검해줘" |
| `nb-human` | 글에서 AI 티를 덜어내고 싶을 때 | "AI 티 안 나게 다듬어줘" |
| `nb-audit` | 지난 글 중 반응이 좋았던 글을 찾을 때 | "블로그 통계 보고 잘된 글 알려줘" |
| `nb-profile` | 블로그 이름, 소개글, 카테고리를 정비할 때 | "내 블로그 홈 점검해줘" |
| `nb-neighbor` | 이웃 댓글이나 서로이웃 메시지를 쓸 때 | "이 글에 달 댓글 써줘" |

## 자주 쓰는 흐름

### 리뷰 한 편 올리기

1. `/blog-auto 학습` (최초 1회)
2. "○○ 리뷰 써줘" 요청
3. 찍은 사진을 올리면 Claude가 들어갈 자리를 번호로 매칭
4. 에디터 붙여 넣기 후 발행

### 키워드 선정부터 발행까지

1. 키워드도구 표를 넘기고 쓸 만한 키워드 선별 (`nb-keyword`)
2. 고른 키워드로 "리뷰 써줘" 요청
3. "발행 전 점검해줘"로 최종 검수 (`nb-post`)

### 블로그 전반 점검

1. "블로그 홈 점검해줘"로 프로필과 카테고리 진단 (`nb-profile`)
2. 지난 글 통계 기반 성과 분석 (`nb-audit`)
3. "다음 4주 계획 짜줘"로 발행 일정 수립 (`nb-plan`)

## 지키는 원칙

- 사용자가 알려 준 내용과 기존 글에 없는 경험, 숫자, 가격은 작성 금지
- 본인 글로만 학습. 타인 블로그를 넣어 말투를 모방하는 용도 배제
- 협찬 글은 공정거래위원회 「추천·보증 등에 관한 표시·광고 심사지침」 기준에 맞춰 제목이나 도입부에 협찬 사실 명시. "소정의 수수료를 받을 수 있음" 같은 조건부 문구는 점검 단계에서 걸러냄
- 말투 점수는 이 저장소 내부 규칙 기준. AI 탐지기 판정이나 네이버 공식 기준이 아니며 상위 노출 보장 없음
- 모든 스크립트는 파이썬 표준 라이브러리만 사용, 외부 인터넷 통신 없음

## 더 자세히

<details>
<summary><b>작동 방식</b></summary>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
  <img alt="작동 흐름: 01 학습, 02 쓰기, 03 점검은 Claude가, 04 발행은 사용자가 한다" src="assets/flow-light.svg" width="100%">
</picture>

AI에게 블로그 글을 맡기면 대개 "오늘은 ~에 대해 알아보겠습니다"로 시작하는 천편일률적인 글이 나옵니다. blog-auto는 먼저 내 글을 분석해 어미 비율, 이모티콘 빈도, 여러 글에 반복되는 표현, 사진 배치를 수치로 뽑습니다. 초안을 쓸 때도, 점수를 매길 때도 이 수치를 기준으로 삼습니다.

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

플러그인으로 한 번에 설치:

```
/plugin marketplace add bruhcio/blog-auto
/plugin install blog-auto
```

Claude 앱(웹, 데스크톱, 모바일): 스킬 폴더 하나를 zip 파일 하나로 묶어 **사용자 정의 → 스킬 → "+" → 스킬 업로드**에 올립니다. 압축을 풀었을 때 최상위에 `blog-auto/` 같은 폴더가 있어야 하며, 코드 실행 기능이 켜져 있어야 스크립트가 동작합니다. 한 번 올려 두면 같은 계정의 모바일 앱에서도 바로 쓸 수 있습니다.

```bash
cd blog-auto/skills && for d in *; do zip -r ../../$d.zip $d; done
```

Claude 앱은 대화가 끝나면 작업 파일이 남지 않습니다. 학습을 마친 뒤 `/blog-auto 내보내기`로 전용 스킬 파일(`blog-<이름>.skill`)을 내려받아 따로 올려 두세요. 그다음부터는 "블로그 글 써줘"라고만 해도 내 말투로 초안을 씁니다.

</details>

<details>
<summary><b>blog-auto 명령어</b></summary>

<br>

| 명령 | 기능 |
| --- | --- |
| `/blog-auto 학습` | 내 글 기반 말투와 구조 프로필 생성 |
| `/blog-auto` + 쓸 글 | 학습된 말투로 새 초안 작성 |
| `/blog-auto 사진` | 올린 사진과 본문 사진 자리 번호 매칭 |
| `/blog-auto 점검` | 초안의 말투 유사도 채점 |
| `/blog-auto 내보내기` | 학습 결과를 전용 스킬 파일로 패키징 (Claude 앱용) |

영문 명령어(`learn`, `photos`, `check`, `export`)도 똑같이 지원합니다.

</details>

<details>
<summary><b>학습 결과 예시</b></summary>

<br>

`examples/`에 들어 있는 가상 글 3편으로 실행한 결과입니다.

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

Claude는 이 통계를 바탕으로 `voice.md`(원문 예시 포함 말투 규칙)와 카테고리별 템플릿(사진 자리와 고정 문구 포함)을 생성합니다.

</details>

<details>
<summary><b>말투 점검 예시</b></summary>

<br>

같은 프로필에 초안 두 편을 넣어 비교한 결과입니다.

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

상투어 점검은 내 원글에 한 번도 나오지 않은 표현만 잡아냅니다. 평소 "또한"을 자주 쓰는 스타일이라면 걸리지 않습니다.

</details>

<details>
<summary><b>nb 스킬 도구 목록</b></summary>

<br>

| 스킬 | 도구 | 역할 |
| --- | --- | --- |
| `nb-keyword` | `keyword.py` | 월간 검색수, 모바일 비중, 검색수 ÷ 문서 수(기회 비율) 계산 |
| `nb-post` | `titlescore.py` | 제목 후보 6항목 채점 및 순위 |
| `nb-post` | `postlint.py` | 키워드 위치와 반복, 문단 길이, 사진 간격, 협찬 표시, 해시태그 점검 |
| `nb-human` | `humanize.py`, `detect.py` | 줄표와 보이지 않는 문자 정리, 5개 기준 채점 |
| `nb-audit` | `audit.py` | 글별 조회수 대 블로그 중앙값 비교, 일평균 조회수, 체류시간 분석 |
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
<summary><b>스킬 간 공유 파일</b></summary>

<br>

Claude Code에서는 학습 결과와 발행 계획이 한 폴더에 저장되며, 각 스킬이 같은 파일을 읽고 씁니다.

| 파일 (`~/.claude/blog-auto/<블로그>/`) | 작성 스킬 | 참조 스킬 |
| --- | --- | --- |
| `voice.md`, `templates/`, `report.json` | blog-auto (학습) | 전체 |
| `keywords.md` | nb-keyword | blog-auto, nb-post, nb-plan |
| `plan.md` | nb-plan | blog-auto, nb-post |
| `log.md` | nb-post, nb-audit | nb-plan |

blog-auto 없이 nb 스킬만 단독으로 쓸 때는 `templates/voice-manual.md`를 그 폴더에 `voice.md`로 복사해 직접 채우면 됩니다.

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
<summary><b>자주 묻는 질문</b></summary>

<br>

**사진도 알아서 넣어 주나요?**
사진 배치는 직접 합니다. 본문에 `[사진: 다이얼 정면, 자연광] (필수)`처럼 위치와 촬영 가이드가 표시되고, 촬영 목록도 따로 정리해 줍니다. 사진을 먼저 올리면 어느 자리에 어떤 사진이 들어갈지 번호로 짝지어 줍니다.

**네이버 말고 다른 블로그에서도 쓸 수 있나요?**
가능합니다. 붙여 넣기 흔적 정리는 네이버 스마트에디터 기준이지만, 말투 학습과 점검 기능은 한국어 글이라면 플랫폼과 무관하게 동작합니다.

**글이 몇 편 정도 있어야 하나요?**
3편부터 쓸 만하고, 5편 이상이면 결과가 안정적입니다. 같은 카테고리에 2편 이상 있으면 해당 종류의 고정 문구까지 잡아냅니다.

**블로그에 자동으로 발행해 주나요?**
지원하지 않습니다. 네이버 블로그는 공식 글쓰기 API가 없고, 자동화 도구로 올린 글은 운영정책상 제한될 수 있습니다. 협찬 표시나 사진 속 개인정보 역시 사람이 직접 확인하고 올리는 편이 안전합니다.

</details>

## 출처 표기

MIT 라이선스로 누구나 자유롭게 쓰고, 고치고, 다시 배포할 수 있습니다. 코드나 문서를 가져다 쓸 때는 [LICENSE](LICENSE)의 저작권 표시를 함께 남겨 주세요. 수정본을 공개하거나 소개할 때 아래 한 줄을 덧붙여 주시면 감사하겠습니다.

```
blog-auto by bruhcio — https://github.com/bruhcio/blog-auto
```

```markdown
[![made with blog-auto](https://img.shields.io/badge/made%20with-blog--auto-DB2777?style=flat-square)](https://github.com/bruhcio/blog-auto)
```

저장소 우측의 "Cite this repository" 메뉴에서 인용 문구를 바로 복사할 수도 있습니다.

## 만든 계기

[Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)(MIT)의 구조를 참고해 만들었습니다. 스킬마다 실행 스크립트를 두고 말투 파일 하나를 여러 스킬이 공유하는 방식입니다. nb 스킬은 해당 인스타그램 스킬들을 네이버 블로그와 한국어 환경에 맞게 새로 구성했고, 말투 학습(`learn.py`), 말투 점검(`check.py`), 전용 스킬 내보내기 기능은 이 저장소에서 직접 개발했습니다.

## 라이선스

MIT © 2026 Jinho Yoon ([bruhcio](https://github.com/bruhcio))
