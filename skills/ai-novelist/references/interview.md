# New novel interview

The goal is a confirmed **brief** and a filled **`_SETTINGS.md`** in the novel's own folder. No plan, character list or chapter is written before the user confirms the brief. The one exception is a run with nobody to ask ("Before asking", step 4).

Rewrites that each came from one unasked question: a romance built step by step where the user wanted it to happen naturally; a kind hero where they wanted a ruthless one; game terms written as if the reader knew the game; a story opened in the wrong place; first person where they wanted third.

## Strict rules

1. **Earlier novels are not a source.** Do not open them, and do not offer an option because another book used it. The one exception is a novel the user names in this request, and then only for the thing they named.
2. **Protagonist, kind of story, tone, point of view and ending have no default.** If the user has not said, ask. Never fill one in from the genre.
3. **Opt-in means off** until named for this book.
4. **Everything you decide yourself is marked as yours** in the brief, under "Choices made by the AI".

## Before asking

1. Read what the user has already said. Never ask what is answered; confirm it in the brief.
2. Read the menus you will ask from: [story-options.md](story-options.md) and the list of modules at the top of [modules.md](modules.md).
3. Look at the working folder. If it has a `_SETTINGS.md` or chapters, this is not a new novel: stop and say so.
4. **If the user has already given a full brief,** do not ask what it answers. Put it into the brief's shape, decide the rest, list every decision under "Choices made by the AI", then show the brief and get one yes.
5. **If nobody can answer** (you are running unattended), do the same but skip the yes and go to "After the user confirms". Write "Not yet confirmed" where the brief and the settings ask for a confirmation date. Never write a date for a confirmation that did not happen.

## How to ask

- Use a question tool with clickable options if one is available: a few questions a round, two to four options each. Without one, ask each round as a short numbered list.
- Describe each option in plain words. A code or a genre label alone means little.
- **Do not recommend an option for the protagonist, kind of story, tone or ending.** Those are the user's taste. A recommendation is fine for practical matters such as chapter length.
- Skip a question that is already answered or made pointless by an earlier answer.
- "You decide" is a valid answer. Choose what fits this story and list it under "Choices made by the AI".
- Five or six short rounds is normal. Never ask the same thing twice.
- If the user says to skip the interview, ask only the protagonist, the kind of story, the point of view and "what is this novel not?". State your assumptions for the rest in the brief and get a yes.

## The rounds

### 1. The book
- World: original, or fanfiction of what? Which part, and when in its timeline?
- **Language.** Then check whether `languages/` has a file for it and tell the user.
- Length: how many chapters, how long each. Where it will be read (a serial site, a book, private), if that changes the shape.
- Genre and tone ([story-options.md](story-options.md)).
- The main plot in a sentence or two. Working title.

### 2. The protagonist
- A type from [story-options.md](story-options.md), or the user's own description. Put "my own" first.
- The traits listed there that the answer leaves open. Ask the ones that change the story; list the others as choices made by the AI.
- Name. Where and when the story opens, and the protagonist's position there.
- For fanfiction: beside the original protagonist, or instead of them?

### 3. The cast and relationships
- Who matters most in the first part. Anyone who must be in or must stay out.
- Romance: none, a side thread, or the centre. If there is one: with whom, who moves first, how fast, and anything it must never be.
- Opponents: one main opponent, several, or none yet. Do they have a plan of their own?
- Ending: ask. Do not assume a happy one, a tragic one or an open one.

### 4. Point of view and voice
- First person, close third, omniscient. One viewpoint or several.
- Past or present tense, where the language has the choice.
- A book or author whose prose the user wants this to feel like, if any. It is a direction for feel, not text to copy.
- Conventions that must stay fixed for the whole book: for English, British or American spelling and single or double quotation marks.

### 5. Extras
- The modules the story needs ([modules.md](modules.md)): system or game panel, fights, deaths, power levels, rankings, fanfiction, several worlds. Multi-select.
- For each module switched on, the questions that module lists under "Ask".
- The optional rules at the end of [prose-rules.md](prose-rules.md): offer the list once. They are off unless chosen.
- Extra files after each batch: a merged file of the batch, a glossary of names and terms. Off unless chosen.
- **"What is this novel NOT?"** This often gets the clearest answer of the interview.
- **"Is there anything you never want to see in your books?"** Words, props, tropes, subjects. These go in the settings as the user's own never-list.

### 6. What to do first
- A character list, a plan, a plan and one chapter, or chapters 1 to N?
- Anything the first chapter must contain.
- When to check in: every chapter, every batch, each new arc, never.

## The brief

Show it in the chat in this shape:

```
# <working title>: brief

Confirmed on <date>.   (or: Not yet confirmed)

## The book
## The protagonist
## Cast, relationships, opponents
## Point of view and voice
## Tone and ending
## Modules ON
## What this novel is not
## Never in this book
## First deliverable, what it must contain, and check-ins
## Switched OFF for this book
## Choices made by the AI (the user may overrule)
## Still open
```

- Put the user's own words in quotation marks where the wording matters.
- "Switched OFF" names every optional item not chosen, so a wrong one is easy to spot.
- Anything unanswered goes under "Still open", with what you will assume if nothing is said.
- Ask for one clear confirmation. Apply changes and show the changed lines.

## After the user confirms

1. Create the novel's folder with `chapters/` and `notes/`. Save the brief as `brief.md`.
2. Copy [settings-template.md](settings-template.md) into it as `_SETTINGS.md`, delete the instruction lines at its top, and fill it from the brief. The full list of "Choices made by the AI" lives in the settings; the brief may simply point to it. Leave out rows that do not fit this book. Later sessions follow this file, not the brief.
3. Start `progress.md` in the shape given in [working-rules.md](working-rules.md): the plan, the calendar with the story's opening date or day, and an empty state section. If the user asked for no plan, still write a few provisional lines on where the story is going and mark them as the AI's; a mystery or a long arc cannot be kept consistent without them.
4. Write short notes in `notes/` for the main characters and places, and for the story's rules if a module needs them (the power ladder, how the system works).
5. Do the first deliverable. For fanfiction, check the source's current state before listing its characters; your knowledge and the user's may both be out of date.
6. Keep everything about this novel inside its folder, so it cannot leak into another book.
