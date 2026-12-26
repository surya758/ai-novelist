# Working rules

**Always on.** How the work is done, not what the story is.

## Files

- **Write chapters to files only.** Never paste a full chapter in the chat. Reply with the number, title, length, a two- or three-sentence summary and the path.
- One file per chapter in `chapters/`, named with a zero-padded number first: `001 The Ferry.md`.
- Characters, places and research go in `notes/`. The plan, the calendar and the state of the story go in `progress.md`.
- **Keep a calendar** in `progress.md` from chapter 1: the date or day of each chapter in story time. Most continuity errors are date errors.
- **Update `progress.md` and `notes/` after every chapter.** A new session knows only what is written there.

`progress.md` has this shape:

```
# Progress: <title>

## Plan
<the arc in a few lines; no chapter numbers promised>

## Calendar
| Chapter | Story date or day | Where | What happened, in a line |
|---|---|---|---|
| before | | | dated events before chapter 1 that the story depends on |

## State after chapter N
- Where each main person is, and what each one knows
- Open threads and what was planted
- Running numbers: levels, money, counts
- Injuries, objects that matter and where they are
```

Keep only the latest state in full; older states may be cut to a line each.

Notes are one short file per main character, per important place, and per rule set (power ladder, system). Facts only: age, looks, speech, what they want, what they know. A secret's true answer goes in `notes/` too, marked as not yet revealed.

If the settings switch them on, after each batch also make:
- **a merged file of the batch,** chapters in order, rebuilt whenever a chapter in it is edited;
- **a glossary** of every name, place, organisation, title and setting term, added to with each batch. Fanfiction uses the source's official names.

## Editing

- **Edit earlier chapters when a fix needs it.** The user says when a chapter is published and must not be touched.
- **Show the changed lines** in the reply: chapter number, the old line where the contrast matters, the new line. For a long rewrite, quote the key lines.
- **A factual fix stays short.** Swap the wrong fact or cut the clause. No added recap or backstory.
- **A line-level request changes that line only.** Keep the wording around it unless a related correction is needed.
- **When restyling a scene, change the sentences,** not the events or the dialogue that works.
- **If readers of a published serial need an old event explained,** put it in an author's note, not in a passage bolted onto the story.
- Existing chapters are not reworked to a new rule unless the user asks.

## Planning

- A plan the story depends on is saved in `progress.md`, not left in the chat.
- **No fixed chapter budget for an arc.** A batch of chapters is a unit of output, not a unit of story. It may end mid-arc. Outlines do not promise chapter numbers.
- When people with history meet, write the meeting. Do not summarise it away.
- Before a new volume with a large cast, ask which characters to focus on.

## Corrections

- A correction about this book goes in its `_SETTINGS.md` under "Rules for this novel only", with the date, in the user's words.
- Then search the existing chapters for the same fault and say what you found. Fix them if the user wants.
- Do not turn one correction into a wider rule than the user stated. If its scope is unclear, ask.

## Agents

- **Write the chapters yourself.** Drafting split across subagents loses the voice and the thread.
- Use subagents for checking and research, on the strongest model available.
- A checker reports; it does not rewrite. The writer decides what to change.

## Memory

Everything about one novel is saved in that novel's folder. Do not store a novel's facts or rules anywhere that another novel's session would read them.
