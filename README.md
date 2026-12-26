# ai-novelist

A skill for writing long novels with an AI model. It keeps a long story consistent, and it removes the habits that make prose read as machine-written.

It came out of writing many full-length novels with Claude and Codex, and out of the corrections that had to be given again and again. Those corrections are now rules, checklists and a script, so you do not have to give them yourself.

## What it does

- **Asks before it writes.** A short interview settles the protagonist, the kind of story, the point of view, the tone and the ending. Nothing is assumed from the genre.
- **Keeps one settings file per novel.** A rule you give in chapter 3 is written down, so it still holds in chapter 300 and in a new session.
- **Has the model check every chapter.** Dates, ages, who knows what, where an object was left; then the prose habits: chopped sentences, "not X, but Y", stock gestures, running gags, morals at the end of a scene.
- **Knows that each language goes wrong differently.** The structure rules are shared. The prose mistakes are listed per language.

It contains no story, character or plot, and no guidance for explicit content.

## Install

**Claude Code.** Copy the skill folder into your skills directory:

```bash
git clone https://github.com/surya758/ai-novelist.git
```

```bash
mkdir -p ~/.claude/skills && cp -r ai-novelist/skills/ai-novelist ~/.claude/skills/
```

To install it for one project only, copy it into that project's `.claude/skills/` folder instead. To update, pull the repository and copy the folder again.

Then say "I want to start a new novel", or "continue my novel" inside a novel's folder.

**Codex, Cursor and other agents.** Copy both `AGENTS.md` and the `skills/` folder to the top of the folder where you keep your novels, so that `AGENTS.md` sits beside `skills/`. It tells the agent to read the skill. Or simply keep your novels inside the cloned folder.

**A chat model with no file access.** Paste `skills/ai-novelist/SKILL.md` and the files it points to into the conversation or the project's instructions. The model then gives you each chapter and the settings text in the chat, and you save them yourself.

## How a novel is kept

```
<Novel title>/
  _SETTINGS.md     what is chosen and switched on for this book; your corrections
  brief.md         the confirmed brief from the interview
  progress.md      plan, calendar, and the state of the story after each batch
  chapters/        001 Title.md, 002 Title.md ...
  notes/           characters, places, research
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

## The script

```bash
python3 skills/ai-novelist/scripts/check.py "My Novel" 1 10
```

It needs Python 3 and nothing else, and it changes no files. It is built for English; add `--lang other` for another language to get sizes and repeated phrases only. Its counts are prompts to reread, not verdicts.

## Languages

| Language | Status |
|---|---|
| Chinese | Rules collected from many full-length novels |
| English | Same rule categories, applied to the tells English readers report. Less tested |
| Others | The shared rules apply. The skill collects the phrases you point at into the novel's settings |

**Adding a language.** Copy `references/languages/en.md`, keep its headings, and replace the examples with the mistakes a model makes in your language. Include only what you have seen in real chapters. A short list of real faults is worth more than a long list of guesses. Pull requests are welcome.

## Other skills that fit with it

A dedicated humanizer skill can do the natural-language pass after a chapter is drafted:

- **English:** [humanizer](https://github.com/blader/humanizer)
- **Chinese:** [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei)

Both are optional and installed separately. They are made for prose in general, so the novel's own settings win where the two disagree, and a character's deliberate way of speaking is left alone.

## How it was tested

A small test, reported as it came out. Two first chapters (a progression fantasy and a quiet family drama) were each written from the same brief with and without the skill, on the same strong model, and compared blind.

- First version of the skill: the chapters written with it had no continuity errors where the plain ones had two each, but the judge slightly preferred the plain ones for pull.
- After fixing what that showed: two judges each preferred the skill's chapter in both pairs. Every verdict was "slight", and the plain chapters again had more date, money and movement errors.

That is four chapters, not proof. A first chapter also cannot show what the skill is mainly for, which is keeping facts steady across dozens of chapters.

## What it will not do for you

It will not have ideas for you, and it does not make a chapter good by passing a count. It helps stop the model from breaking your story's facts and from writing in its own worn phrases. How well it works depends on the model following it, so read what you publish.

## Licence

MIT. See [LICENSE](LICENSE).
