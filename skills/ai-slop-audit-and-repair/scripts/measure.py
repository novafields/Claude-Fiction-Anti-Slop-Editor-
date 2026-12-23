#!/usr/bin/env python3
"""Count repetition and cadence in fiction. Standard library only.

Usage: python3 measure.py chapter1.txt [chapter2.txt ...]   ("-" reads stdin)

Every match is a candidate for a human or model to judge in context.
Nothing here detects AI authorship.
"""
import argparse
import re
import statistics
import sys
from collections import Counter

STOP = set("""a about all an and are as at be been but by can could did do for from
had has have he her him his i if in into is it its me my no not of on or our out
said she so that the their them then there they this those these to up was we
were what when with would you your""".split())

PATTERNS = {
    "narrated silence or pause": r"\b(?:silence|pause|quiet)\b[^.!?]{0,30}\b(?:stretch|hang|hung|settl|linger|said|told|spoke|speak)\w*"
                                 r"|\blet (?:the |a )?(?:silence|pause|quiet|words?)\b",
    "contrast pivot": r"\bnot (?:just |only |merely )?[^.!?;]{1,40}?(?:, but\b|; it\b|\. it(?: was|'s)\b)"
                      r"|\b(?:wasn't|isn't|didn't)\b[^.!?]{1,40}[.;] (?:it|he|she|they|i)\b",
    "filter word": r"\b(?:i|he|she|they) (?:noticed|felt|realized|realised|watched|saw|heard|wondered)\b",
    "participial tail": r", (?:feeling|knowing|making|letting|leaving|sending|causing|realizing|watching)\b",
    "stock gesture": r"\b(?:nodded|exhaled|sighed|shrugged|swallowed hard|let out a breath"
                     r"|jaw (?:working|tightened|clenched)|opened (?:his|her|my) mouth)\b",
}

BREAK = re.compile(r"^\s*(?:\*(?:\s*\*)*|-{3,}|#{1,3}|~+|\u2042)\s*$")
ABBREV = re.compile(r"\b(Mr|Mrs|Ms|Dr|St|Lt|Sgt|Capt|Col|Gen)\.")
SENTENCE_END = re.compile(r"(?:(?<=[.!?\u2026])|(?<=[.!?\u2026][\"\u201d']))\s+(?=[\"\u201c'\u2018]?[A-Z])")
SPEECH = re.compile(r"[\"\u201c]([^\"\u201c\u201d]*)(?:[\"\u201d]|$)")
WORD = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)*")


def words(text):
    return [w.lower().replace("\u2019", "'") for w in WORD.findall(text)]


def scenes(text):
    """Split into scenes, each a list of paragraphs."""
    text = text.replace("\r\n", "\n")
    blank_separated = bool(re.search(r"\n[ \t]*\n", text))
    result, current, buffer = [], [], []

    def flush():
        if buffer:
            current.append(" ".join(buffer))
            buffer.clear()

    for line in text.split("\n"):
        if BREAK.match(line):
            flush()
            if current:
                result.append(current[:])
                current.clear()
        elif not line.strip():
            flush()
        else:
            buffer.append(line.strip())
            if not blank_separated:
                flush()
    flush()
    if current:
        result.append(current)
    return result


def sentences(paragraph):
    safe = ABBREV.sub("\\1\u00b7", paragraph)
    return [s.replace("\u00b7", ".").strip() for s in SENTENCE_END.split(safe) if words(s)]


def report(name, text):
    parts = scenes(text)
    paragraphs = [p for scene in parts for p in scene]
    sents = [s for p in paragraphs for s in sentences(p)]
    print(f"\n=== {name} ===")
    if not sents:
        print("No text found.")
        return []
    lengths = [len(words(s)) for s in sents]
    print(f"Words {sum(lengths)} | paragraphs {len(paragraphs)} | scenes {len(parts)}")
    print(f"Sentence length: median {statistics.median(lengths):g}, mean {statistics.mean(lengths):.1f}, "
          f"spread (stdev) {statistics.pstdev(lengths):.1f}, range {min(lengths)}-{max(lengths)}")

    speeches = [m for p in paragraphs for m in SPEECH.findall(p) if words(m)]
    if speeches:
        sizes = [len(words(s)) for s in speeches]
        questions = sum("?" in s for s in speeches)
        print(f"Speeches {len(speeches)}: median {statistics.median(sizes):g} words, longest {max(sizes)}, "
              f"questions {100 * questions / len(speeches):.0f}%")
    else:
        print("Speeches: none found (only double-quoted dialogue is counted)")

    print("Scene endings:")
    for number, scene in enumerate(parts, 1):
        ending = sentences(scene[-1])
        if ending:
            print(f"  {number}. {ending[-1]}")

    openers = Counter(" ".join(words(s)[:2]) for s in sents if len(words(s)) > 2)
    repeated = [(o, n) for o, n in openers.most_common(8) if n >= 3]
    if repeated:
        print("Repeated sentence openers: " + ", ".join(f"'{o}' x{n}" for o, n in repeated))

    for label, pattern in PATTERNS.items():
        hits = [s for s in sents if re.search(pattern, s.replace("\u2019", "'"), re.I)]
        if hits:
            print(f"Candidates, {label} ({len(hits)}):")
            for hit in hits[:10]:
                print(f"  - {hit}")
            if len(hits) > 10:
                print(f"  ... {len(hits) - 10} more")
    print(f"Em dashes: {text.count(chr(0x2014))}")
    return sents


def repeated_phrases(files, limit=25):
    """Phrases of 3-8 words used twice or more, longest first."""
    total, where = Counter(), {}
    for name, sents in files:
        for sentence in sents:
            tokens = words(sentence)
            for n in range(3, 9):
                for i in range(len(tokens) - n + 1):
                    gram = tuple(tokens[i:i + n])
                    if sum(t not in STOP for t in gram) >= 2:
                        total[gram] += 1
                        where.setdefault(gram, Counter())[name] += 1
    kept = []
    for gram in sorted((g for g in total if total[g] >= 2), key=lambda g: (-len(g), -total[g], g)):
        text = f" {' '.join(gram)} "
        if not any(text in longer and total[gram] <= count for longer, count, _ in kept):
            kept.append((text, total[gram], where[gram]))
    kept.sort(key=lambda item: (-item[1], -len(item[0])))
    return kept[:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", help="plain-text or Markdown files, one per chapter")
    args = parser.parse_args()
    collected = []
    for path in args.files:
        try:
            if path == "-":
                text = sys.stdin.read()
            else:
                with open(path, encoding="utf-8-sig", errors="replace") as handle:
                    text = handle.read()
        except OSError as error:
            sys.exit(f"Cannot read {path}: {error.strerror}")
        collected.append((path, report(path, text)))

    phrases = repeated_phrases(collected)
    if phrases:
        print("\n=== Repeated phrases (all files) ===")
        for text, count, per_file in phrases:
            spread = ", ".join(f"{name}: {n}" for name, n in per_file.items())
            print(f"  x{count} '{text.strip()}'" + (f"  [{spread}]" if len(args.files) > 1 else ""))


if __name__ == "__main__":
    main()
