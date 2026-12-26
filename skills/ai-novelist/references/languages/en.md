# English

**Always on for a novel written in English.** These are the forms the habits in [prose-rules.md](../prose-rules.md) take in English, plus the natural-language pass.

Where this list comes from: the rule categories were learned over many full-length novels written mostly in Chinese. The English wording below applies those categories to the tells that English readers most often report. It has had less testing than the Chinese file. When a user points at a phrase this file misses, add it to the novel's `_SETTINGS.md`, and consider sending it to the project.

## Natural-language pass

Do it after the chapter is drafted and before the fact check. It edits a finished draft; it is not a way of drafting.

- Reread the chapter against the lists below and fix what you find.
- **Lose nothing:** events, order, who knows what, foreshadowing and each character's voice stay as they were.
- **Leave a passage that already reads well.** The aim is not to change every sentence.
- **Do not trade one tell for another.** Cutting "a breath she didn't know she was holding" and writing "her lungs finally remembered their job" is the same fault in a new coat. Say the plain thing or cut the line.
- The [humanizer](https://github.com/blader/humanizer) skill, if it is installed, may be used for this pass. It is optional, and it is made for prose in general: take its sentence-level fixes and keep the fiction rules in this file. The novel's settings win where they disagree, and it must not flatten a character's deliberate way of speaking.

## 1. Sentence shapes

- **Fragment drama.** "And then, nothing." "Silence." "Just that." "Gone." Join it to the sentence it belongs to.
- **"Not X, but Y"** and its family: "It wasn't anger. It was something colder." "Less a room than a cupboard." "It wasn't that she… It was that…". One or two a chapter, and only when someone could really have thought X.
- **Threes.** "Cold, sharp and final." "She was tired, she was hungry, and she was done." Two things, or one, most of the time.
- **Trailing participle.** A sentence that ends ", her eyes never leaving his" or ", his voice barely a whisper". Once in a while is fine; on every line of dialogue it is a tic.
- **Simile stacks.** One comparison per paragraph at most, and only if it shows something a plain word cannot.
- **Hedges.** "Seemed to", "almost as if", "something like", "a kind of". Say what happened.
- **"Something" feelings.** "Something shifted in his chest." "Something flickered behind her eyes." "Something unreadable crossed his face." Name the thing or show the act.
- **Em dashes.** A handful in a chapter. Not one in every paragraph, and not in pairs around every aside.
- **Colons and semicolons in narration** used to deliver a punchline: "He knew one thing: she was lying." Write the sentence.

## 2. Stock phrases

Search for these and their near relatives. Each is fine once in a book; a model will use each once a chapter.

- a breath she didn't know she was holding; let out a breath
- voice barely above a whisper; her voice was low, dangerous
- a shiver ran down her spine; a chill that had nothing to do with the cold
- heart hammered against his ribs; pulse quickened; stomach dropped
- jaw tightened; knuckles whitened; fingers curled into fists
- eyes widened; eyes narrowed; eyes glinted with mischief
- the silence stretched between them; the air was thick with tension
- the weight of it settled on her shoulders; the words hung in the air
- for the first time in years; and somehow, that was enough
- a mix of fear and excitement; equal parts X and Y
- he couldn't help but; she found herself
- little did she know
- a smile that didn't reach his eyes; a ghost of a smile
- smelled of X and something uniquely his
- the scent of ozone; a testament to; a tapestry of; a symphony of

## 3. Dialogue

- **Tags.** "Said" and "asked" for most lines, or no tag when the speaker is clear. Not "he growled", "she breathed", "he ground out" line after line.
- **Adverbs on tags.** "she said softly", "he said quietly", repeated. Let the line carry it.
- **Everyone speaks in complete, well-formed paragraphs.** Real speech has false starts, half-answers and people who do not finish.
- **Therapy and corporate talk:** "I hear you", "that's valid", "I need you to understand", "let's unpack that", "boundaries", in mouths that would never say them.
- **On-the-nose feelings:** "I'm scared of losing you." People usually say something else and mean that.
- **Name use.** People rarely say each other's names in a two-person talk. Not "Listen, Mara," in every third line.
- **Quips.** Not every character is witty, and not every exchange ends on a comeback.
- **Period fit.** No "okay", "process", "toxic" or "trauma" in a setting that would not have the word.

## 4. Openings and endings

- **Chapter openings:** not the weather, not waking up, not a one-line paragraph of portent ("The letter arrived on a Tuesday.") every time.
- **Chapter endings:** no closing line of reflection ("Whatever came next, she would face it."), no "little did they know", no fragment cliffhanger bolted on. End on the event.
- **Scene endings:** no one-line paragraph that restates the scene's meaning.

## 5. Names

Models reach for the same names. For a new book or a new character, avoid these and their close relatives:

- Given names: Elara, Lyra, Kael, Kaelen, Aria, Seraphina, Elias, Thorne, Finn, Zara, Marcus, Eleanor, Lena, Orion, Silas, Rowan.
- Family names: Chen (especially "Sarah Chen"), Voss, Vance, Blackwood, Thorne, Nightshade, Ashford, Sterling, Hale.
- Places: Eldoria, Aethel-anything, Silverbrook, Ravenwood, Willowbrook, Oakhaven.

Pick names that fit the world's languages and each other, and check that no two main names start with the same letter or sound alike.

## 6. Paragraphs

- Narration paragraphs of mixed length. If the script shows that a large share of them are one sentence, the chapter is chopped.
- Not every paragraph ends on its shortest sentence.
- Dialogue is not broken after every line by a gesture.

## What the script counts

`scripts/check.py` reports, for English: length, paragraph sizes, the share of one-sentence paragraphs and of very short sentences, em dashes, "not X, but Y" shapes, "something" feelings, hedges, silence beats, stock phrases, overused names, dialogue verbs other than said and asked, and (over a range) phrases repeated across chapters.

It does not see threes, trailing participles, stacked similes, adverbs on tags, colon punchlines, or weak openings and endings. "Nothing over the marks" means only that the countable habits are under control. Read for the rest.
