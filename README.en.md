<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.svg">
    <img alt="blog-auto: learns from your posts, writes in your voice" src="assets/banner-en-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-18181B?style=flat-square"></a>
  <img alt="Claude Skill" src="https://img.shields.io/badge/Claude-Skill-DB2777?style=flat-square">
  <img alt="Python standard library only" src="https://img.shields.io/badge/python-stdlib%20only-3F3F46?style=flat-square">
</p>

<p align="center"><a href="README.md">한국어</a> · <b>English</b></p>

Give Claude a few of your own blog posts. It learns your voice and how you lay out a post, then writes new posts in that voice. Drafts come with marked photo slots and a score that tells you how close the draft is to your writing. Nine more skills for running a Naver blog come with it.

It is built for Korean. The scripts count Korean sentence endings and clean up text copied from Naver's SmartEditor, so English posts will not give useful numbers.

## Before you start

- blog-auto is a set of instructions that Claude follows, plus a few small Python scripts that Claude runs along the way. There is no program (.exe) to install.
- Claude writes the draft. You paste it into the editor, drop photos into the marked slots, and press publish yourself.
- Anything you did not tell it, such as a price or how long you used something, stays as a blank like `{{직접 확인: 가격}}` instead of being made up.

## Get started in three steps

### 1. Install

Claude Code:

```bash
git clone https://github.com/bruhcio/blog-auto.git
cp -r blog-auto/skills/* ~/.claude/skills/
```

Claude app (web, desktop, mobile): zip the `skills/blog-auto` folder and upload it under **Customize → Skills → Upload skill**. Other options are under [More detail](#more-detail).

### 2. Learn your voice (once)

```
/blog-auto learn
```

Paste 3 to 10 of your posts: select all (Ctrl+A) in the post, copy, paste. Leftovers from photos, quotes and link cards are cleaned up for you. If your posts are of different kinds, such as reviews and daily notes, say which is which.

Claude then shows what it found and writes a short test paragraph so you can tell it whether that sounds like you.

### 3. Write

```
/blog-auto write a review of the fountain pen I bought last week
```

Claude asks for what it needs in one go (price, how long you used it, what you liked, what you didn't) and writes only from your answers. You get:

1. The post, ready to paste, with photo slots such as `[사진: 다이얼 정면, 자연광]`
2. A list of photos to take
3. The blanks still left
4. A voice score

## Ten skills and when to use them

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/skillmap-en-dark.svg">
    <img alt="Skill map. Before: nb-keyword, nb-plan. Write: blog-auto, nb-review, nb-repurpose. After: nb-post, nb-human. Grow: nb-audit, nb-profile, nb-neighbor" src="assets/skillmap-en-light.svg" width="100%">
  </picture>
</p>

`blog-auto` alone is enough to start. Add the others when you need them. You don't have to remember skill names: ask in plain words, as in the examples below, and Claude picks the skill.

| Skill | Use it when | Ask something like |
| --- | --- | --- |
| **`blog-auto`** | You want posts in your own voice | "Learn my blog voice" / "Write a review of this pen" |
| `nb-keyword` | You can't decide which keyword to target | "Pick keywords worth writing about from this keyword-tool export" |
| `nb-plan` | You're deciding what to post this week | "Plan this week's posts" |
| `nb-review` | You're writing a sponsored or free-sample review | "Write a review of the earbuds I got sponsored" |
| `nb-repurpose` | You want to turn a video or Instagram post into blog posts | "Turn this YouTube script into blog posts" |
| `nb-post` | You want a last check on the title and body before publishing | "Score these title options" / "Check this before I publish" |
| `nb-human` | A draft reads like AI wrote it | "Make this sound less like AI" |
| `nb-audit` | You want to know which past posts did well | "Look at my blog stats and tell me what worked" |
| `nb-profile` | You're reworking the blog name, intro or categories | "Audit my blog home" |
| `nb-neighbor` | You're writing comments or neighbor requests | "Write a comment for this post" |

## Common jobs

### Post a review

1. `/blog-auto learn` (first time only)
2. "Write a review of ○○"
3. Upload the photos you took; Claude matches each one to a photo slot
4. Paste into the editor and publish

### Start from a keyword

1. Give it a keyword-tool export and ask for keywords worth writing about (`nb-keyword`)
2. "Write a review" using the chosen keyword
3. "Check this before I publish" (`nb-post`)

### Tune up the whole blog

1. "Audit my blog home" (`nb-profile`)
2. Share past post stats and ask what worked (`nb-audit`)
3. "Plan the next four weeks" (`nb-plan`)

## What it sticks to

- It writes no experience, number or price that isn't in your answers or your original posts.
- It learns only from your own posts, never from someone else's blog to copy their voice.
- Sponsored posts get the disclosure in the title or the opening, as the Korea Fair Trade Commission's endorsement guidelines require for blogs. Conditional wording like "I may receive a small commission" is flagged.
- Scores come from the rules in this repo. They are not an AI-detector verdict or a Naver standard, and they don't guarantee search ranking.
- The scripts use only the Python standard library and never go online.

## More detail

<details>
<summary><b>How it works</b></summary>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-en-dark.svg">
  <img alt="How it works: Claude does 01 Learn, 02 Write, 03 Check; you do 04 Publish" src="assets/flow-en-light.svg" width="100%">
</picture>

Ask an AI for a blog post and you usually get something that opens with "Today, let's take a look at…". blog-auto reads your posts first. It counts your sentence endings, emoticons, lines you repeat across posts and where your photos sit, and uses those numbers to write and to check.

</details>

<details>
<summary><b>Full install options</b></summary>

<br>

Claude Code:

```bash
git clone https://github.com/bruhcio/blog-auto.git

cp -r blog-auto/skills/* ~/.claude/skills/                       # everything
cp -r blog-auto/skills/blog-auto ~/.claude/skills/               # blog-auto only
cp -r blog-auto/skills/nb-keyword blog-auto/skills/nb-post ~/.claude/skills/   # pick some
```

Windows PowerShell:

```powershell
git clone https://github.com/bruhcio/blog-auto.git
Copy-Item -Recurse blog-auto\skills\* "$HOME\.claude\skills\"          # everything
Copy-Item -Recurse blog-auto\skills\blog-auto "$HOME\.claude\skills\"   # blog-auto only
```

As a plugin:

```
/plugin marketplace add bruhcio/blog-auto
/plugin install blog-auto
```

Claude app (web, desktop, mobile): zip one skill folder per file and upload it under **Customize → Skills → "+" → Upload skill**. The zip must have the folder (for example `blog-auto/`) at its top level, and code execution must be on for the scripts to run. Once uploaded, the skill also works in the mobile app on the same account.

```bash
cd blog-auto/skills && for d in *; do zip -r ../../$d.zip $d; done
```

The Claude app keeps no files after a chat ends. After learning, run `/blog-auto export` to get your own skill file (`blog-<name>.skill`) and upload it. From then on, "write a blog post" is enough to get your voice.

</details>

<details>
<summary><b>blog-auto commands</b></summary>

<br>

| Command | What it does |
| --- | --- |
| `/blog-auto learn` | Build a voice and structure profile from your posts |
| `/blog-auto` + what to write | Write a new post in that voice |
| `/blog-auto photos` | Match uploaded photos to the post's photo slots by number |
| `/blog-auto check` | Score how close a draft is to your voice |
| `/blog-auto export` | Package the profile as your own skill file (for the Claude app) |

The Korean words `학습`, `사진`, `점검`, `내보내기` work too.

</details>

<details>
<summary><b>Learning example</b></summary>

<br>

Run on three made-up posts in `examples/`. The tools print Korean.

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

From these numbers Claude writes `voice.md` (voice rules with quotes from your posts) and a template per post type (photo slots and fixed phrases included).

</details>

<details>
<summary><b>Voice check example</b></summary>

<br>

Two drafts checked against the same profile:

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

The AI-phrase list only flags phrases that never appear in your own posts. If you often write "또한", it won't be flagged.

</details>

<details>
<summary><b>Tools inside the nb skills</b></summary>

<br>

| Skill | Tool | What it does |
| --- | --- | --- |
| `nb-keyword` | `keyword.py` | Monthly searches, mobile share, searches ÷ post count (opportunity ratio) |
| `nb-post` | `titlescore.py` | Scores title options on six checks and ranks them |
| `nb-post` | `postlint.py` | Keyword placement and repetition, paragraph length, photo spacing, ad disclosure, hashtags |
| `nb-human` | `humanize.py`, `detect.py` | Removes dashes and invisible characters, scores the text on five checks |
| `nb-audit` | `audit.py` | Compares each post's views with your blog's median, views per day, time on page |
| `nb-profile` | `rubric.json` | A 12-item, 100-point checklist for the blog home |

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
<summary><b>Files the skills share</b></summary>

<br>

In Claude Code, the profile and plans live in one folder that every skill reads.

| File (`~/.claude/blog-auto/<blog>/`) | Written by | Read by |
| --- | --- | --- |
| `voice.md`, `templates/`, `report.json` | blog-auto (learn) | all |
| `keywords.md` | nb-keyword | blog-auto, nb-post, nb-plan |
| `plan.md` | nb-plan | blog-auto, nb-post |
| `log.md` | nb-post, nb-audit | nb-plan |

To use the nb skills without blog-auto, copy `templates/voice-manual.md` to `voice.md` in that folder and fill it in.

</details>

<details>
<summary><b>Repository layout</b></summary>

<br>

```
skills/
├── blog-auto/          voice learning + writing (main)
│   ├── SKILL.md
│   ├── scripts/        naverclean.py, learn.py, check.py
│   ├── templates/      starting templates (review, story, info)
│   └── references/     voice.md format, personal-skill export format
├── nb-keyword/         keyword.py
├── nb-post/            titlescore.py, postlint.py
├── nb-human/           humanize.py, detect.py, slop.json
├── nb-audit/           audit.py
├── nb-profile/         rubric.json
└── nb-review/ nb-plan/ nb-neighbor/ nb-repurpose/
templates/voice-manual.md   voice questionnaire for using nb skills alone
examples/                   made-up posts used in this README
```

</details>

<details>
<summary><b>FAQ</b></summary>

<br>

**Does it add the photos?**
You add them. The draft marks each slot with what to shoot, such as `[사진: 다이얼 정면, 자연광] (필수)`, and you get a shot list. If you upload your photos first, Claude tells you which one goes in which slot.

**Does it work for blogs other than Naver?**
Yes. The paste cleanup is built around Naver's SmartEditor, but learning and checking work on any Korean text.

**How many posts does it need?**
Three is usable and five or more is stable. With two or more posts of one kind, it picks up the fixed phrases for that kind.

**Will it publish for me?**
No. Naver Blog has no official posting API, and posts made with automation tools can be restricted under Naver's operating policy. Ad disclosure and personal details in photos are things a person should check before posting.

</details>

## Credit

MIT licensed: anyone can use, modify and redistribute it. If you copy the code or docs, keep the copyright notice from [LICENSE](LICENSE). If you publish changes or write about it, a one-line credit is appreciated:

```
blog-auto by bruhcio — https://github.com/bruhcio/blog-auto
```

```markdown
[![made with blog-auto](https://img.shields.io/badge/made%20with-blog--auto-DB2777?style=flat-square)](https://github.com/bruhcio/blog-auto)
```

"Cite this repository" on the right side of the repo page gives you citation text to copy.

## Background

The structure follows [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT): each skill ships scripts that actually run, and several skills read one shared voice file. The nb skills rework those Instagram skills for Naver blogs and Korean. Voice learning (`learn.py`), the voice check (`check.py`) and personal-skill export are new in this repo.

## License

MIT © 2026 Jinho Yoon ([bruhcio](https://github.com/bruhcio))
