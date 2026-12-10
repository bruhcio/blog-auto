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
사진 들어갈 자리까지 표시해 주고, 발행 전에 "이게 내 말투가 맞나"를 숫자로 점검한다.</p>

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
cp -r blog-auto/skills/blog-auto ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/bruhcio/blog-auto.git
Copy-Item -Recurse blog-auto\skills\blog-auto "$HOME\.claude\skills\"
```

**Claude 앱 (웹 · 데스크톱 · 모바일)**

`skills/blog-auto` 폴더를 zip으로 묶어서 사용자 정의 > 스킬 > "+" > 스킬 업로드로 올린다.
zip 안 맨 위에 `blog-auto/` 폴더가 있어야 한다. 코드 실행이 켜져 있어야 스크립트가 돈다.

```bash
cd blog-auto/skills && zip -r ../../blog-auto.zip blog-auto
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
/blog-auto 지난주에 산 만년필 리뷰 써줘
```

템플릿에 필요한 정보(가격, 쓴 기간, 좋았던 점, 단점)를 한 번에 묻고, 받은 것만으로 쓴다.
모르는 값은 지어내지 않고 `{{직접 확인: 가격}}`으로 남긴다.

## 명령

| 명령 | 하는 일 |
| --- | --- |
| `/blog-auto 학습` | 내 글로 말투·구조 프로필 만들기 |
| `/blog-auto` + 쓸 글 | 프로필 말투로 새 글 |
| `/blog-auto 사진` | 올린 사진을 글의 사진 자리에 번호로 짝짓기 |
| `/blog-auto 점검` | 초안이 내 말투와 닮았는지 점수 |
| `/blog-auto 내보내기` | 학습 결과를 내 전용 스킬 파일로 묶기 (Claude 앱용) |

## 학습하면 나오는 것

`examples/`의 가상 글 3편으로 돌린 결과:

```
$ python3 scripts/learn.py 리뷰=review-1.txt 리뷰=review-2.txt 일상=story-1.txt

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
```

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
  97점  내 말투에 가깝다
```

상투어 목록은 **내 원글에 없던 것만** 짚는다. 평소에 "또한"을 쓰는 사람이면 걸리지 않는다.

## 파일 구조

```
skills/blog-auto/
├── SKILL.md                      Claude가 따르는 순서
├── scripts/
│   ├── naverclean.py             네이버 복사본 정리 (사진·인용구·링크 카드 복원)
│   ├── learn.py                  말투·구조 통계 → report.md / report.json
│   └── check.py                  초안 vs 프로필 점수
├── templates/                    학습 전 기본 골격
│   ├── review.md                 물건 리뷰
│   ├── story.md                  경험 후기 (면접, 대외활동, 여행)
│   └── info.md                   정보·방법 글
└── references/
    ├── voice-template.md         voice.md 형식
    └── personal-skill-template.md  내보내기용 개인 스킬 형식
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
- 스크립트는 파이썬 표준 라이브러리만 쓰고 네트워크를 쓰지 않는다

## 같이 쓰면 좋은 것

- [naver-blog-agent-skill](https://github.com/bruhcio/naver-blog-agent-skill) — 키워드 고르기,
  발행 전 점검(postlint), 블로그 홈 점검 같은 네이버 블로그 운영 스킬 9개

## 라이선스

MIT
