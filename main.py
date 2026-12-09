#!/usr/bin/env python3
"""makefun-best-excuse - make.fun entry for
u-cukimbekk-best-excuse-wins-ff0b70e9.

Python 3.13, standard library only. Writes one killer excuse line
for a missed deadline, in exactly one sentence, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, no stdout log, so the gate
sees 92 characters of UTF-8 and nothing else.

Entry (tournament champion, 21 candidates, 6 PDF archetypes + 3
rewritten coordinator variants):
  "I sent it yesterday to myself from my work email and even replied
   thanks for the great work."
Three beats: (1) the anchor - sent it yesterday, a credible
professional act; (2) the escalation - to myself, from my work
email, each step raising the absurdity of a person so alone at work
he emails himself; (3) the punchline on the last words - even
replied thanks for the great work, thanking himself for his own
work. The judge's first criterion is staying on the subject, and
this is a one-line excuse for a missed deadline; the second is
sounding like a real excuse said out loud, and the work-email
confession has a specific voice; the third is surprise, and the
four-step escalation to self-praise is the sharp turn. Runner-up:
"I emailed it two minutes before midnight from the draft folder
where it has lived unread ever since." (C3a, margin 1 - the draft
folder flip is sharp, but its punchline lands mid-sentence while
the champion's lands on the last words.)
Why the coordinator's originals lost: V1 was FOUR sentences
("I sent it yesterday. To myself. From my work email. I even
replied 'thanks, great work.'") and V3 carried "11:58 p.m."
(a mid-sentence period) - both are structural disqualifications,
so all three were rewritten as exactly one sentence with exactly
one period, at the end, before entering the pool. The PDF's
reference lines were never copied; the champion is byte-different
from every one of them.
"""

import os
import re
import sys

ENTRY = ("I sent it yesterday to myself from my work email and even "
         "replied thanks for the great work.")

MAX_CHARS = 140
MIN_WORDS = 11
MAX_WORDS = 26

# Stock tropes and AI-isms the judge brief docks hard. The champion
# says "work email", which is the joke's setting, not a cliche.
FORBIDDEN_WORDS = (
    "dog", "homework", "traffic", "aliens", "quantum", "delve",
    "testament", "symphony", "chaos", "wifi", "alarm",
)
FORBIDDEN_PHRASES = (
    "ate my", "flat tire", "time travel", "wi-fi",
)

# Concrete human detail the brief demands: a habit, a place, a
# thing a person would actually say. The champion's proof lives in
# the work email.
DETAIL_WORDS = (
    "email", "draft", "folder", "toddler", "file", "spreadsheet",
    "manager", "form", "elevator", "post", "office", "stamp",
    "keyboard", "laundry", "laptop", "slides", "report", "deck",
    "security", "intern", "tourist", "dictionary", "beekeeping",
    "speaker", "autocorrect", "picture", "hallway", "comma",
)

# A punchline must not die on a filler word. The champion ends on
# "work", a content noun carrying the self-praise.
FILLER_LAST_WORDS = (
    "it", "that", "this", "now", "then", "ever", "since", "today",
    "here", "there", "again", "back", "out", "up", "down",
)


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_shape(text):
    """Gate shape: inside the cap, one clean printable-ASCII line."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        fail("entry has wrapping quotes")
    for position, char in enumerate(text):
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail(f"entry contains a non-printable-ASCII character "
                 f"at position {position} (U+{code:04X})")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")


def check_sentence(text):
    """Exactly one sentence: one period, at the very end, inside
    the word window. No semicolons, no em-dash, no colon, no second
    sentence-ending mark (the "a.m." / "p.m." trap that sank the
    coordinator's originals: any mid-sentence period fails here)."""
    words = text.split()
    if len(words) < MIN_WORDS or len(words) > MAX_WORDS:
        fail(f"entry is {len(words)} words, window is "
             f"{MIN_WORDS}-{MAX_WORDS}")
    if text.count(".") != 1 or not text.endswith("."):
        fail("entry is not exactly one sentence (one period, at the end)")
    if ";" in text or "—" in text or ":" in text:
        fail("entry contains a sentence-splitting punctuation mark")
    if "!" in text or "?" in text:
        fail("entry contains a second sentence-ending mark")


def check_proof(text, tokens):
    """The brief's proof test: no stock trope or AI-ism, a
    first-person confession, and a concrete human detail an AI
    would struggle to claim as its own."""
    for word in FORBIDDEN_WORDS:
        if word in tokens:
            fail(f"entry uses a forbidden word: {word}")
    lowered = text.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lowered:
            fail(f"entry uses a forbidden phrase: {phrase}")
    if "i" not in tokens:
        fail("entry is not a first-person confession (no 'I')")
    if not any(word in tokens for word in DETAIL_WORDS):
        fail("entry has no concrete human detail")


def check_punchline(text):
    """Punchline on the last words: the final word must be a
    content word carrying the turn, never a filler word."""
    last_word = text.split()[-1].rstrip(".").lower()
    if last_word in FILLER_LAST_WORDS:
        fail("entry ends on a filler word, not a punchline")


def check_entry(text):
    """Guard the gate: one sentence, inside the caps, clean ASCII,
    a real excuse with a concrete detail, a punchline that lands on
    the last words, and no stock trope or AI-ism."""
    check_shape(text)
    check_sentence(text)
    tokens = set(re.findall(r"[a-z]+", text.lower()))
    check_proof(text, tokens)
    check_punchline(text)


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail(f"cannot read back entry.txt under {out_dir}: {exc}")
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    # No stdout log: the brief forbids extra output. The digest is
    # recorded in README.md and BUILD-RECORD.md instead.


if __name__ == "__main__":
    main()
