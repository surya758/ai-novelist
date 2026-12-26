<h1 align="center">ai-novelist</h1>

<p align="center">
  <b>A skill for writing long novels with an AI model. It asks before it writes, remembers what you decided, and checks every chapter.</b>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a>
  &nbsp;·&nbsp;
  <a href="#your-first-request"><b>First request</b></a>
  &nbsp;·&nbsp;
  <a href="#what-it-looks-like"><b>What it looks like</b></a>
  &nbsp;·&nbsp;
  <a href="examples/fair-copy/"><b>Example novel</b></a>
  &nbsp;·&nbsp;
  <a href="#questions"><b>Questions</b></a>
</p>

<p align="center">
  <a href="https://github.com/surya758/ai-novelist/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/surya758/ai-novelist?style=flat-square&logo=github&label=Stars"></a>
  <a href="./LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-1F6FEB?style=flat-square"></a>
  <img alt="Languages: English, Chinese" src="https://img.shields.io/badge/Languages-English%20%C2%B7%20Chinese-081431?style=flat-square">
</p>

## What this is

Writing a novel with an AI model goes wrong in the same few ways. It assumes things you never said. It forgets a rule you gave forty chapters ago. It moves a scar from the left hand to the right. And it writes in phrases every reader now recognises as machine-made.

ai-novelist is a set of rules, checklists and one script that your coding agent follows while it writes with you. It came out of many full-length novels and the corrections that had to be given again and again.

- **It asks before it writes.** A short interview settles the protagonist, the kind of story, the point of view, the tone and the ending. Nothing is assumed from the genre.
- **It keeps one settings file per novel.** A rule you give in chapter 3 is written down, so a session at chapter 300 can still follow it.
- **It uses files as memory.** A calendar, the state of the story after each chapter, and notes for the main characters and places. A new session reads them and carries on.
- **It checks every chapter.** First the facts: dates, ages, who knows what, where an object was left. Then the prose habits: chopped sentences, "not X, but Y", stock gestures, running gags, morals at the end of a scene.
- **It knows each language goes wrong differently.** The structure rules are shared. The prose mistakes are listed per language: English and Chinese so far.

It holds no story, character or plot of its own, and no guidance for explicit content.

## Install

```bash
npx skills add surya758/ai-novelist -g
```

This works for Claude Code, Codex, Cursor, Gemini CLI and the other agents the [Skills CLI](https://github.com/vercel-labs/skills) supports. `-g` installs it for every project; leave it off to install into the current folder only. **To update, run the same command again.**

If your agent can install a skill from a GitHub link, you can also just tell it:

```
Install this skill: https://github.com/surya758/ai-novelist
```

<details>
<summary>Other ways to install</summary>

**Claude Code plugin**

```text
/plugin install ai-novelist --marketplace surya758/ai-novelist
```

On older versions of Claude Code, use two steps:

```text
/plugin marketplace add surya758/ai-novelist
/plugin install ai-novelist@ai-novelist
```

**Claude.ai and Claude Desktop.** [Download the ZIP](https://github.com/surya758/ai-novelist/archive/refs/heads/main.zip) and unzip it. Make a new ZIP of the `skills/ai-novelist` folder, so that `SKILL.md` is at its top, and upload that as a skill in Settings.

**By hand.** Copy `skills/ai-novelist` into your agent's skills folder (`~/.claude/skills/` for Claude Code). For an agent that reads `AGENTS.md`, copy `AGENTS.md` and the `skills/` folder to the top of the folder where you keep your novels.

**A chat model with no file access.** Paste `skills/ai-novelist/SKILL.md` and the files it points to into the conversation. The model then gives you each chapter and the settings text in the chat, and you save them yourself.

</details>

## Your first request

Copy one of these and change the parts in brackets.

1. **Start a new novel**
   > I want to start a new novel: [one or two sentences about the idea]. Interview me first and don't write anything until I've confirmed the brief.
2. **Carry on a novel you have already started**
   > This folder has [N] chapters of my novel in `chapters/`. Read them, fill in a `_SETTINGS.md` from what the text shows, list what you couldn't tell, and wait for me to confirm before writing chapter [N+1].
3. **Fix a chapter that sounds like AI**
   > Check chapter [N] against the prose rules and the fact list. Don't change events or what anyone knows. Show me each changed line, old and new.

## What it looks like

Everything below is from [examples/fair-copy](examples/fair-copy/), a real run of the skill on a short author brief. The skill's output was not edited by hand; the excerpts here are trimmed for length.

**The settings file** records what was chosen, and marks what the model decided by itself so that you can overrule it:

```markdown
| Morals | grey; helps a stranger if it costs little |
| M1 System or game panel | ON | `[Label: value]`, one per line. Only the holder sees it. Levels, no meters |

## Never in this book
No character ever winks.
- wink

## Choices made by the AI (the user may overrule)
The author has seen none of these.
- Title, all names, the town, the season, British spelling and double quotation marks.
- Drewitt is Copper and is skimming from the harbourmaster.
```

**The state after each chapter** is what the next session reads instead of guessing:

```markdown
## State after chapter 1
- Benno: on the mud under Long Quay, one boot, shirt collar torn off. Knows the
  harbourmaster has not been told about the four shillings.
- Drewitt: in the shed. Believes Benno stole the book. Has one of Benno's boots.
- Numbers: level 1, class Clerk. Had 1s 4d, left on the desk. Contract: 4s owing,
  8s if unpaid by next Friday (day 8).
- Injuries: left ear struck; two knuckles of the right hand hurt.
```

**The script** counts the habits it can count, and reminds you to read for the rest:

```text
=== 001  001 A Signed Receipt.md
  words: 1470 | paragraphs: 57 | narration paragraphs: 25
  one-sentence narration paragraphs: 12% (mark: 40%)
  sentences of 1-3 words: 5% (mark: 8%)
  'not X, but Y' shapes: 0 (mark: 2)
  stock phrases: 0
  from _SETTINGS.md: 1 listed words or phrases searched
  nothing over the marks (countable habits only; read for the rest)
```

## How it works

```mermaid
flowchart LR
    A[Interview] --> B[Brief you confirm]
    B --> C[_SETTINGS.md]
    C --> D[Read settings, state, last chapter, notes]
    D --> E[Decide the chapter]
    E --> F[Write]
    F --> G[Language pass and script]
    G --> H[Fact check and reader check]
    H --> I[Update calendar, state, notes]
    I --> D
    J[Your correction] --> C
```

Each novel lives in its own folder:

```
<Novel title>/
  _SETTINGS.md     what is chosen and switched on for this book; your corrections
  brief.md         the brief from the start of the book
  progress.md      plan, calendar, and the state of the story after each chapter
  chapters/        001 Title.md, 002 Title.md ...
  notes/           characters, places, the story's rules, research
```

## What is in the skill

| File | What it is |
|---|---|
| `SKILL.md` | The entry point: which job, what to read, the steps for a chapter |
| `references/interview.md` | The new-novel interview and the brief |
| `references/settings-template.md` | The per-novel settings file |
| `references/prose-rules.md` | The habits to avoid, in any language |
| `references/chapter-check.md` | Fact check, style check, reader check |
| `references/working-rules.md` | Files, edits, plans, corrections, agents |
| `references/story-options.md` | Menus for protagonist, tone, romance and ending |
| `references/modules.md` | System panels, fights, power levels, rankings, fanfiction |
| `references/languages/en.md` | English: tells, stock phrases, overused names |
| `references/languages/zh.md` | Chinese: the same for web-novel prose |
| `scripts/check.py` | Counts the habits in a chapter and finds phrases repeated across chapters |

To run the script yourself:

```bash
python3 skills/ai-novelist/scripts/check.py "My Novel" 1 10
```

It needs Python 3 and nothing else, and it changes no files. It is built for English; add `--lang other` for another language to get sizes and, in languages that put spaces between words, repeated phrases. For Chinese it gives sizes only.

## Languages

| Language | Status |
|---|---|
| Chinese | Rules collected from many full-length novels |
| English | Same rule categories, applied to the tells English readers report. Less tested |
| Others | The shared rules apply. The skill collects the phrases you point at into the novel's settings |

**Adding a language.** Copy `references/languages/en.md`, keep its headings, and replace the examples with the mistakes a model makes in your language. Include only what you have seen in real chapters. A short list of real faults is worth more than a long list of guesses. Pull requests are welcome.

A dedicated humanizer skill can do the language pass after a chapter is drafted: [humanizer](https://github.com/blader/humanizer) for English, [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) for Chinese. Both are optional and installed separately. They are made for prose in general, so the novel's own settings win where the two disagree.

## Questions

### I have already written part of my novel. Can I use this?

Yes. Use the second request above. The skill reads your chapters (ask for all of them, as that request does), fills in the settings file from what the text shows, and lists what it could not tell for you to answer.

### How does it stop a long novel from contradicting itself?

By not trusting the model's memory. After every chapter it updates a calendar, the state of the story and the notes, and before every chapter it reads them and the previous chapter. The fact check then searches the earlier text for dates, numbers, objects and who knows what.

### Will it pass an AI detector?

It is not built for that. It aims to remove the habits readers notice. Detectors measure other things and are often wrong in both directions.

### It follows a rule I don't want. What do I do?

Tell it. Your word in the chat comes first, then the novel's settings file, then the skill. The prose rules are defaults: a comic book may have quips, and a mystery may turn on exact dates. The exception is written into the settings so that it holds in later sessions.

### Does it write the book for me?

No. It will not have ideas for you, and a chapter is not good because it passes a count. It helps stop the model from breaking your story's facts and from writing in its own worn phrases. How well it works depends on the model following it, so read what you publish.

## Thanks

Some rules here grew out of ideas in two public projects, rewritten in our own words: [oh-story](https://github.com/zenstory-ai/oh-story) and [chinese-fiction-deai](https://github.com/ARSIITELA/chinese-fiction-deai). The language passes it can hand off to are [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) and [humanizer](https://github.com/blader/humanizer).

## Licence

MIT. See [LICENSE](LICENSE).
