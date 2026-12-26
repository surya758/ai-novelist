---
name: ai-novelist
description: Plan, write, continue and check long novels and web serials so they stay consistent and do not read as AI-written. Use this whenever the user wants to start, outline or plan a novel, web novel, serial or fanfiction, write or continue chapters, revise or fact-check chapters, or fix prose that "sounds like AI", even when they give a long description and ask you to start writing at once. Works in any language; has per-language lists of the mistakes models make (English and Chinese so far).
---

# AI Novelist

A working method for writing a long novel with an AI model. It came out of many full-length novels and the corrections their author had to give again and again. It does three things:

1. **Asks before it writes.** The costliest rewrites come from something assumed instead of asked.
2. **Keeps one settings file per novel,** so a rule given in chapter 3 can still be followed at chapter 300 and in a new session.
3. **Checks every chapter** for broken facts and for the habits that make prose read as machine-written.

It holds no story, character or plot. Those belong to the user and live in the novel's own folder.

## Which job is this?

| The user wants to | Do this |
|---|---|
| Start a new novel | Read [references/interview.md](references/interview.md). Interview, show a brief, get a yes, then create the folder and `_SETTINGS.md`. Write nothing before the yes. (Running unattended with nobody to ask: see strict rule 2) |
| Write or continue chapters | Follow "Writing a chapter" below |
| Check, fix or revise chapters | Read [references/chapter-check.md](references/chapter-check.md) and the novel's `_SETTINGS.md` |
| Fix prose that sounds like AI | Read [references/prose-rules.md](references/prose-rules.md) and the language file |

If the folder already has a `_SETTINGS.md` or chapters, it is not a new novel: do not interview again, read its settings.

If the user has chapters but no `_SETTINGS.md`, read the chapters (all of them if they fit, otherwise the first few and the latest few), fill in the template from what the text shows, list what you could not tell under "Still open", and ask the user to confirm it.

## The novel's folder

Create it where the user says, or in the current working folder if they have not said.

```
<Novel title>/
  _SETTINGS.md     what is chosen and switched on for this book; corrections
  brief.md         the brief from the start of the book (a record; not updated)
  progress.md      plan, calendar, and the state of the story after each chapter
  chapters/        one file per chapter: 001 Title.md, 002 Title.md
  notes/           characters, places, the story's rules, research
```

`_SETTINGS.md` is the file that counts. Where it and `brief.md` differ, the settings are newer and win.

## Order of authority

1. What the user says in the chat now.
2. The novel's `_SETTINGS.md`.
3. The files in this skill.

When the user corrects something, fix the chapter **and** write the rule into `_SETTINGS.md` under "Rules for this novel only", with the date. A correction that is not written down will be broken again.

## Strict rules

1. **Never assume. Ask.** Protagonist, kind of story, tone, point of view and ending have no default. Not from the genre, not from habit, not from another book.
2. **When nobody can answer** (the user said "you decide", or you are running unattended), choose what fits this book, write it in `_SETTINGS.md` under "Choices made by the AI", and carry on. Never choose silently, and never record something as confirmed that the user has not seen: write "not yet confirmed".
3. **Opt-in means off** until the user switches it on for this book.
4. **One novel at a time.** Do not read another novel's folder or carry over a character, name, plot shape or ending, unless the user names that novel and says what to take from it.
5. **Read only what the novel uses.** In [references/modules.md](references/modules.md), follow only the sections the settings switch on.
6. **Chapters go in files,** not in the chat. If you have no file access, give the chapter in the chat and ask the user to save it, and give them the updated `_SETTINGS.md` text whenever it changes.

## Writing a chapter

1. **Read first:** `_SETTINGS.md`; `progress.md` (the calendar and the latest state); the previous chapter in full; the notes for every person and place in this chapter. For chapter 1 there is nothing to read yet, so first write short notes for the main characters and places, and the story's rules if it has any (a power ladder, how the system works), and start the calendar.
2. **Load the rules:** [references/prose-rules.md](references/prose-rules.md), [references/working-rules.md](references/working-rules.md), the language file named in the settings ([English](references/languages/en.md), [Chinese](references/languages/zh.md)), and the sections of [references/modules.md](references/modules.md) that the settings switch on.
3. **Decide the chapter before drafting,** in a few lines for yourself: what the user said it must contain, which of the protagonist's settled traits will show on the page (a trait in the settings that never appears in a scene does not exist for the reader), what changes in it, what the reader will want to know at the end, what is planted for later, and what each person in it knows. If you plant a clue or a secret, settle what it means, at least provisionally, and write that in `notes/`. A mystery with no answer behind it cannot be kept consistent.
4. **Write the chapter** to `chapters/`. Write it yourself; do not hand the drafting to a subagent. Aim within about a tenth of the chapter length in the settings. Never pad to reach it.
5. **Natural-language pass:** reread the draft against the language file and fix what it lists. This edits a finished draft. It must not change events, order, who knows what, or a character's voice.
6. **Run the script** if the language has one (`<skill folder>` is the folder this file is in):
   `python3 "<skill folder>/scripts/check.py" "<novel folder>" <chapter number>`
   Reread whatever it flags and fix it where it is a real fault. A flag is a prompt to reread, not a verdict, and a clean result does not mean the chapter is good.
7. **Check the chapter** with all three lists in [references/chapter-check.md](references/chapter-check.md): the facts, the style, and "read it as a reader". Search the earlier text; do not trust memory. If you changed much, run the script again.
8. **Update the records:** the calendar and a short "after chapter N" state in `progress.md`, and `notes/` for anyone or anything new. Do this after every chapter, not only at the end of a batch. The next session knows only what is written down.
9. **Reply briefly:** chapter number, title, length, a two- or three-sentence summary, the path, and anything the check found and fixed. Show changed lines when you edited an earlier chapter.
10. **After a batch** (about ten chapters): have an independent checker read the batch ([references/chapter-check.md](references/chapter-check.md)).

## Do not write timidly

The rules remove habits. They must not remove energy. In a small blind test (two pairs of first chapters), chapters written with this skill had cleaner prose and fewer continuity errors than chapters written without it, and were also a little quieter: less pull at the end, fewer lines a reader would remember. So after the checks, ask whether the chapter still has a scene someone would retell, a line with bite where the tone allows it, and an ending that makes the reader want the next one. If the checking sanded those off, put them back in plain words.

## Tone and the rules

The prose rules are defaults. What the user chose for this book comes first: a comic book may have quips, a mystery may turn on exact dates, a game-like story may have meters. When a rule fights the book's chosen tone or plot, follow the book, and note the exception in `_SETTINGS.md`.

## Languages

The structure rules are the same in every language. The prose mistakes are not: a model writing English reaches for different crutches than one writing Chinese.

- The novel's language is asked in the interview and written in `_SETTINGS.md`.
- If `references/languages/` has a file for it, that file is always on.
- If it has none, say so. Apply [references/prose-rules.md](references/prose-rules.md), and each time the user points at a phrase that sounds machine-made, add it to `_SETTINGS.md`. That list becomes the language file for this book.
- A humanizer skill, if one is installed, may be used for step 5: [humanizer](https://github.com/blader/humanizer) for English, [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) for Chinese. It is optional; the language file is enough. These skills are made for prose in general, so use them for the sentence-level tells and keep the fiction rules here. Where it and the novel's settings disagree, the settings win.

## What this skill leaves out

It has no guidance for explicit sexual content. Romance as part of a plot is covered like any other relationship. Everyone in a romantic scene is an adult.
