# Chapter check

**Always on.** Check after every chapter, before starting the next. **Search the earlier text; do not trust memory.** A model's recall of chapter 12 while writing chapter 80 is a guess.

## Method

1. **After each chapter:** do the natural-language pass (the novel's language file), run the script if the language has one, then go through the fact list. Fix before moving on.
2. **After about ten chapters:** an independent checker reads the batch and reports. Use a subagent or a fresh session, on the strongest model available, so that the writer is not marking its own work. Give it the calendar, the numbers the story keeps, [prose-rules.md](prose-rules.md), the language file and the novel's `_SETTINGS.md`. Tell it which devices are allowed on purpose, so it does not flag them.
3. **Keep the state section of `progress.md` current after every chapter** ([working-rules.md](working-rules.md)): where everyone is, what each person knows, open threads, running numbers, the date in the story.
4. **Before each arc:** read the plan and the notes for every person and place in it.

## Facts to check

1. Dates, weekdays and travel times. Every "yesterday", "two days ago", "three days" against a written calendar.
2. Ages, heights, head-counts, and how many times something has happened.
3. Numbers the story keeps: points, prices, levels, rankings.
4. Names, titles, places, family relations, how people address each other, where each person comes from.
5. Clothes and objects inside a scene: what each person is wearing or carrying, where a thing was left.
6. Layout: rooms, seats, floors, which side of the street.
7. Injuries and weapons: which side, which hand.
8. Who knows what. A secret stays a secret. What each person has already seen, and what two people last said to each other.
9. The story's own rules and power limits against how they behave.
10. Each deduction rests on something that character has seen.
11. Each relationship's stage: nothing is said to have happened that was not shown.
12. Later chapters that look back on this one, when an earlier chapter is edited.

## Style to check at the same time

- Everything in [prose-rules.md](prose-rules.md) and the language file.
- The "Never in this book" and "Machine-sounding phrases" lists in `_SETTINGS.md`.
- Repeated phrases, gestures and images: count anything found in three or more chapters.
- Words left in the wrong place by a search and replace.

## Read it as a reader

Ask these after each chapter.

1. **What changed?** An event, a relationship, something learned, or a feeling. A quiet chapter may change little, but not nothing.
2. **Why turn the page?** Something the reader wants to know. It need not be a cliffhanger, and it is never bolted on.
3. **Is a turning point skipped?** "They talked for a long time" must not hide the moment someone changes their mind.
4. **Is too much arriving at once?** Faces, backgrounds and several speakers in one paragraph. Drop or delay some of it.
5. **Is the change earned?** One keepsake or one speech does not heal an old wound.

## Faults checkers keep finding

Look for these first: day references off by one or two; objects that move by themselves; a deduction placed before its evidence; counted seconds; the same gesture in every chapter.

## The script

[`scripts/check.py`](../scripts/check.py) counts things; it changes no files. It needs Python 3 and nothing else.

```
python3 "<skill folder>/scripts/check.py" "<novel folder>" 12        one chapter
python3 "<skill folder>/scripts/check.py" "<novel folder>" 1 10      a range, plus phrases repeated across it
```

It prints each count beside the mark it is compared with. It also searches the chapter for every item listed under "Never in this book" and "Machine-sounding phrases found in this book" in the novel's `_SETTINGS.md`, when those are written one per line starting with `- `.

What it cannot see: threes, sentences that all end the same way, stacked similes, over-neat dialogue, morals at the end of a scene, and anything about facts. Those are found only by reading.

It reads `chapters/*.md`, taking the chapter number from the start of each file name (`012 The Ferry.md`). Paragraphs are separated by a blank line.

It is built for English. For another language add `--lang other`: it then reports only length, paragraph sizes and, in languages that put spaces between words, repeated phrases. For Chinese and Japanese it gives sizes only.

The counts are prompts to reread, not verdicts. A chapter can pass every count and still be dull, and one flagged line may be exactly right for its scene.
