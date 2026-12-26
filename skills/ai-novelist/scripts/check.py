#!/usr/bin/env python3
"""Count the habits that make a chapter read as machine-written.

Usage:
    python3 check.py <novel folder> 12        one chapter
    python3 check.py <novel folder> 1 10      a range, plus phrases repeated across it
    python3 check.py <novel folder>           every chapter
    python3 check.py <novel folder> 1 10 --lang other
                                              not English: sizes and repeats only

Reads <novel folder>/chapters/*.md (or *.txt). The chapter number is the first
number at the start of the file name: "012 The Ferry.md". Paragraphs are
separated by a blank line. Changes no files. Python 3 only.

Built for English. The counts are prompts to reread, not verdicts.
"""
import glob
import os
import re
import sys
from collections import Counter, defaultdict

STOCK_PHRASES = [
    r"breath (?:s?he|they|i) (?:didn'?t|hadn'?t|did not|had not) (?:know|realis?ze)",
    r"let out a (?:shaky |slow |long |deep )?breath",
    r"barely (?:above )?a whisper",
    r"shiver (?:ran|went|crawled) (?:down|up)",
    r"nothing to do with the cold",
    r"(?:heart|pulse) (?:hammered|pounded|thundered|quickened|skipped)",
    r"stomach (?:dropped|lurched|twisted|flipped)",
    r"jaw (?:tightened|clenched|worked|set)",
    r"knuckles (?:whitened|went white|turned white|white)",
    r"curled into fists?",
    r"eyes (?:widened|narrowed|glinted|sparkled|twinkled|darkened|softened)",
    r"silence stretched",
    r"thick with (?:tension|unspoken)",
    r"hung in the air",
    r"weight of (?:it all|(?:his|her|their|those|that|the) (?:words|gaze|silence|stare|past|truth|moment|world|years|choice|decision|secret|loss|grief|guilt))",
    r"for the first time in (?:years|months|a long time|what felt)",
    r"somehow,? (?:that|it) was enough",
    r"a mix(?:ture)? of ",
    r"equal parts ",
    r"couldn'?t help but",
    r"found (?:himself|herself|themselves|myself) (?:\w+ing|unable|at a loss|drawn|wondering)\b",
    r"little did (?:s?he|they|i) know",
    r"didn'?t (?:quite )?reach (?:his|her|their) eyes",
    r"ghost of a smile",
    r"something (?:uniquely|distinctly|entirely) ",
    r"\bozone\b",
    r"\btestament to\b",
    r"\b(?:tapestry|symphony) of\b",
    r"sent a (?:shiver|chill|jolt|thrill)",
    r"a wave of (?:relief|nausea|fear|grief|heat|emotion)",
    r"released? a breath",
]

SOMETHING = (
    r"something (?:in (?:his|her|their|my) (?:chest|eyes|voice|expression|face|gut)|"
    r"(?:shifted|flickered|loosened|tightened|cracked|stirred|unreadable)|"
    r"(?:like|close to|akin to) )"
)

HEDGES = r"\b(?:seemed to|almost as if|as if|as though|a kind of|sort of|appeared to)\b"

NOT_BUT = [
    # "It wasn't anger. It was something colder."
    r"\b(?:it|this|that|there) (?:wasn't|isn't|was not|is not)\b[^.?!\n]{1,60}[.;,\u2014-]+\s*(?:it|this|that) (?:was|is)\b",
    # "Not anger. Something colder."  /  "not a room but a cupboard"
    r"(?:^|[.!?]\s+)Not (?:\w+\s?){1,4}[.,;]\s+(?:Something|Just|Only|But)\b",
    r"(?<!could )(?<!would )(?<!did )(?<!do )(?<!does )(?<!can)(?<!will )(?<!should )\bnot (?:a |an |the |just |only |merely |so much )[^.?!\n]{1,40},? but\b",
    r"\bless (?:a|an|of a)\b[^.?!\n]{1,40}\bthan\b",
    r"\bnot because\b[^.?!\n]{1,60}\bbut because\b",
]

STOCK_NAMES = [
    "Elara", "Lyra", "Kael", "Kaelen", "Aria", "Seraphina", "Elias", "Thorne",
    "Zara", "Orion", "Silas", "Voss", "Vance", "Blackwood", "Nightshade",
    "Ashford", "Sterling", "Eldoria", "Silverbrook", "Ravenwood", "Willowbrook",
    "Oakhaven", "Sarah Chen", "Finn", "Marcus", "Eleanor", "Lena", "Rowan", "Hale",
]

# a dialogue verb counts only right after a closing quotation mark
FANCY_TAGS = (
    r"(?:[\"\u201d]|(?<=[,.!?])')\s+(?:[\w'.]+\s+){0,2}(?:growled|breathed|murmured|hissed|snapped|purred|drawled|ground out|"
    r"gritted|rasped|quipped|intoned|chuckled|smirked|whispered|muttered)\b"
)

SILENCE = r"(?:silence (?:fell|settled|descended|stretched)|(?:nobody|no one) spoke|the room went (?:quiet|still|silent)|fell silent)"

QUOTE_OPEN = ('"', "\u201c", "'", "\u2018", "\u300c")
STOP = set(
    "the a an and or but of to in on at for with from by as is was were be been it he she "
    "they i you we his her their my your our that this had has have not no so then than "
    "there what when who how said did do does would could should will can if into out up "
    "down over him them me us its just very s t d ll re ve m".split()
)


def chapter_number(path):
    name = os.path.basename(path)
    m = re.match(r"\D{0,12}?(\d+)", name)  # "012 Title", "Chapter 12", "ch12"
    return int(m.group(1)) if m else None


def load(folder, lo, hi):
    files = sorted(
        glob.glob(os.path.join(folder, "chapters", "*.md"))
        + glob.glob(os.path.join(folder, "chapters", "*.txt"))
    )
    out = []
    for f in files:
        n = chapter_number(f)
        if n is None or not lo <= n <= hi:
            continue
        with open(f, encoding="utf-8") as fh:
            out.append((n, f, fh.read()))
    return sorted(out)


def body_of(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    lines = [l for l in text.splitlines() if not l.lstrip().startswith("#")]
    return "\n".join(lines).strip()


def paragraphs(body):
    parts = re.split(r"\n\s*\n", body)
    if len(parts) <= 2 and body.count("\n") >= 8:
        parts = body.split("\n")  # the file uses single line breaks between paragraphs
    return [p.strip() for p in parts if p.strip() and not re.fullmatch(r"[\s*#\-_~·]+", p.strip())]


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?\u2026])[\"'\u201d\u2019]?\s+", text) if re.search(r"\w", s)]


def words(text):
    # letters of any alphabet; a run of Chinese or Japanese characters counts as one
    # token, so word-based counts mean little for those languages
    return re.findall(r"[^\W\d_]+(?:['\u2019][^\W\d_]+)?", text)


def count(pattern, text):
    return len(re.findall(pattern, text, flags=re.I))


def per_thousand(n, total):
    return 1000.0 * n / max(1, total)


def own_list(folder):
    """Items under 'Never in this book' and 'Machine-sounding phrases' in _SETTINGS.md,
    written one per line as '- item'. An item may be a word or a phrase."""
    path = os.path.join(folder, "_SETTINGS.md")
    if not os.path.isfile(path):
        return []
    items, on = [], False
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            s = raw.strip()
            if s.startswith("#"):
                low = s.lower()
                on = "never in this book" in low or "machine-sounding" in low
            elif on and s.startswith(("- ", "* ")):
                item = s[2:].strip().strip("\"'`\u201c\u201d")
                item = item.replace("\u2019", "'")
                if 2 <= len(item) <= 60:
                    items.append(item)
    return items


def check_chapter(n, path, text, english=True, own=()):
    body = body_of(text)
    paras = paragraphs(body)
    # not narration: speech, and lines wholly in brackets (system panels, technique names)
    narr = [p for p in paras if not p.startswith(QUOTE_OPEN) and not re.fullmatch(r"[\[\u3010(<{].*[\]\u3011)>}][.!?]?", p, flags=re.S)]
    wc = len(words(body))
    print(f"\n=== {n:03d}  {os.path.basename(path)}")
    if wc < 50 or not english:
        chars = len(re.sub(r"\s", "", body))
        sizes = [len(re.sub(r"\s", "", p)) for p in narr] or [0]
        print(f"  words: {wc} | characters: {chars}")
        print(f"  paragraphs: {len(paras)} | narration: {len(narr)} | average narration paragraph: {sum(sizes) // len(sizes)} characters")
        print("  English pattern counts skipped")
        return
    nsent = [sentences(p) for p in narr]
    all_sent = [s for group in nsent for s in group]
    one_sentence = sum(1 for g in nsent if len(g) == 1)
    tiny = sum(1 for s in all_sent if len(words(s)) <= 3)
    sizes = [len(words(p)) for p in narr] or [0]
    print(f"  words: {wc} | paragraphs: {len(paras)} | narration paragraphs: {len(narr)} (speech and bracketed lines are left out)")
    print(f"  narration paragraph: average {sum(sizes) / len(sizes):.0f} words, longest {max(sizes)}")
    flags = []

    def line(label, value, note, bad):
        mark = "  <-- look" if bad else ""
        print(f"  {label}: {value}{note}{mark}")
        if bad:
            flags.append(label)

    p1 = 100.0 * one_sentence / max(1, len(narr))
    line("one-sentence narration paragraphs", f"{p1:.0f}%", " (mark: 40%)", p1 > 40)
    pt = 100.0 * tiny / max(1, len(all_sent))
    line("sentences of 1-3 words", f"{pt:.0f}%", " (mark: 8%)", pt > 8)
    dashes = body.count("\u2014") + body.count(" -- ") + body.count(" \u2013 ")
    line("dashes", dashes, f" ({per_thousand(dashes, wc):.1f} per 1,000 words; mark: 4)", per_thousand(dashes, wc) > 4)
    nb = sum(count(p, body) for p in NOT_BUT)
    line("'not X, but Y' shapes", nb, " (mark: 2)", nb > 2)
    sm = count(SOMETHING, body)
    line("'something' feelings", sm, " (mark: 1)", sm > 1)
    hd = count(HEDGES, body)
    line("hedges (seemed to, as if...)", hd, f" ({per_thousand(hd, wc):.1f} per 1,000 words; mark: 4)", per_thousand(hd, wc) > 4)
    sl = count(SILENCE, body)
    line("silence beats", sl, " (mark: 2)", sl > 2)
    tg = count(FANCY_TAGS, body)
    line("dialogue verbs other than said/asked", tg, f" ({per_thousand(tg, wc):.1f} per 1,000 words; mark: 5)", per_thousand(tg, wc) > 5)

    found = []
    for pat in STOCK_PHRASES:
        for m in re.finditer(pat, body, flags=re.I):
            found.append(m.group(0).lower())
    if found:
        flags.append("stock phrases")
        print(f"  stock phrases: {len(found)}  <-- look")
        for phrase, c in Counter(found).most_common(12):
            print(f"      {c} x  {phrase}")
    else:
        print("  stock phrases: 0")
    if own:
        print(f"  from _SETTINGS.md: {len(own)} listed words or phrases searched")
    for item in own:
        # match from the start of a word, so "wink" finds "winked" but not "twinkle"
        c = len(re.findall(r"(?<![A-Za-z])" + re.escape(item), body, flags=re.I))
        if c:
            flags.append("the novel's own list")
            print(f"  from _SETTINGS.md: {c} x  {item}  <-- look")
    names = [nm for nm in STOCK_NAMES if re.search(r"\b" + re.escape(nm) + r"\b", body)]
    if names:
        print(f"  overused names present: {', '.join(names)}")
    print("  " + ("to reread: " + "; ".join(dict.fromkeys(flags)) if flags else "nothing over the marks (countable habits only; read for the rest)"))


def repeated_across(chapters, size=4, min_chapters=3):
    seen = defaultdict(set)
    for n, _, text in chapters:
        grams = set()
        # stay inside one sentence, so a phrase is something a reader would hear twice
        for sent in re.split(r"[.!?\u2026;:\n\"\u201c\u201d]+", body_of(text)):
            toks = [w.lower() for w in words(sent)]
            for i in range(len(toks) - size + 1):
                g = toks[i : i + size]
                if sum(1 for w in g if w not in STOP) >= 2:
                    grams.add(" ".join(g))
        for g in grams:
            seen[g].add(n)
    raw = {g: tuple(sorted(ns)) for g, ns in seen.items() if len(ns) >= min_chapters}
    # overlapping windows of one longer phrase are joined into a single line
    starts = {}
    for g in raw:
        starts.setdefault(" ".join(g.split()[:-1]), []).append(g)
    is_continuation = set()
    nxt = {}
    for g in raw:
        tail = " ".join(g.split()[1:])
        for h in starts.get(tail, []):
            if raw[h] == raw[g] and h != g and g not in nxt and h not in is_continuation:
                nxt[g] = h
                is_continuation.add(h)
    hits = []
    for g in raw:
        if g in is_continuation:
            continue
        phrase, cur, guard = g.split(), g, 0
        while cur in nxt and guard < 40:
            cur = nxt[cur]
            phrase.append(cur.split()[-1])
            guard += 1
        hits.append((" ".join(phrase), list(raw[g])))
    hits.sort(key=lambda x: (-len(x[1]), x[0]))
    print(f"\n=== phrases of {size} or more words found in {min_chapters} or more chapters")
    if not hits:
        print("  none")
        return
    for g, ns in hits[:60]:
        print(f"  {len(ns):>3} chapters  {g}   ({', '.join(str(x) for x in ns[:12])}{'...' if len(ns) > 12 else ''})")
    if len(hits) > 60:
        print(f"  ... and {len(hits) - 60} more")
    print("  names and setting terms will show here too; ignore those")


def main():
    args = sys.argv[1:]
    english = True
    if "--lang" in args:
        i = args.index("--lang")
        english = (args[i + 1].lower() in ("en", "english")) if i + 1 < len(args) else True
        del args[i : i + 2]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if args else 1)
    folder = args[0]
    try:
        nums = [int(a) for a in args[1:3]]
    except ValueError:
        print("chapter numbers must be whole numbers")
        sys.exit(1)
    lo = nums[0] if nums else 0
    hi = nums[1] if len(nums) > 1 else (nums[0] if nums else 10 ** 9)
    if not os.path.isdir(os.path.join(folder, "chapters")):
        print(f"no chapters/ folder in {folder}")
        sys.exit(1)
    chapters = load(folder, lo, hi)
    if not chapters:
        print("no chapters found in that range")
        sys.exit(1)
    own = own_list(folder)
    for n, path, text in chapters:
        check_chapter(n, path, text, english, own)
    if len(chapters) >= 3:
        repeated_across(chapters)


if __name__ == "__main__":
    main()
