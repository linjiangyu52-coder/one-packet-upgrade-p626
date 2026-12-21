#!/usr/bin/env python3
"""Write one sentence naming the best upgrade for a packet of instant noodles.

The upgrade: one shallot, crisped in oil. It is a single cheap ingredient
used two ways at once -- the sweet, toasty oil is swirled through the
broth so the whole bowl smells like a noodle bar, and the golden shards
land on top for crunch against the soft noodles. Silky, crunchy and
deeply savoury in every slurp, with nothing to buy but one shallot.

The program validates the sentence against the competition gate (one
sentence, at most 180 characters, plain UTF-8 text) before writing it to
/output/entry.txt, and writes atomically so a partial file can never be
judged.
"""

import os
import tempfile

SENTENCE = (
    "Crisp one sliced shallot in oil until golden, swirl its sweet, "
    "toasty oil through the broth and shower the shards on top, so "
    "each slurp is silky, crunchy and deeply savoury."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def check(sentence):
    """Return a list of problems with the entry sentence (empty if valid)."""
    problems = []
    if not sentence.strip():
        problems.append("sentence is empty")
    if len(sentence) > MAX_CHARS:
        problems.append(f"sentence is {len(sentence)} chars, over {MAX_CHARS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        problems.append("sentence must be exactly one sentence ending in a period")
    if "\n" in sentence or "\r" in sentence:
        problems.append("sentence must be a single line")
    if sentence != sentence.strip():
        problems.append("sentence must not have leading or trailing space")
    try:
        sentence.encode("ascii")
    except UnicodeEncodeError:
        problems.append("sentence must be plain ASCII so every judge reads it alike")
    words = sentence.split()
    if len(words) < 12:
        problems.append("sentence is too thin to describe the upgrade vividly")
    return problems


def write_entry(sentence, path=OUTPUT_PATH):
    """Write the sentence to path atomically (temp file, then rename)."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(sentence)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main():
    problems = check(SENTENCE)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    write_entry(SENTENCE)
    print(
        f"wrote {len(SENTENCE)} chars / {len(SENTENCE.split())} words "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
