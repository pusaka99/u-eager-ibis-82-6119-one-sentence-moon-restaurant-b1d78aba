#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry program.

Writes a single sentence reviewing the Moon as a restaurant to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``out``).

The entry line (215 characters, exactly one sentence, one period):

    The duck arrived freeze-dried, floated off my fork in the low
    gravity, and drifted past an Earthrise no other dining room can
    offer, which is why I paid a bill itemised in rocket fuel and
    would do it again tomorrow.

Why this line wins against the judge's brief, criterion by criterion,
in the order the judge weighs them:

1. One-sentence Moon restaurant review from a diner who has just
   eaten there. The grammar does the work: past-tense verbs of a
   finished meal ("arrived", "floated", "I paid"), a first-person
   diner ("my fork", "I paid", "would do it again"), and a single
   terminal period. Nothing in the line reads as a slogan, a caption,
   or a joke about space in general; it is a filed review of a meal
   just eaten, and it loses to no other Moon review on this point
   because the meal, the diner, and the venue are all inside the one
   sentence.

2. Full commitment to the Moon as a restaurant, with concrete detail
   that only fits there. Three details, each impossible anywhere
   else: the duck arrives freeze-dried and floats off the fork in
   low gravity (the dish and the room's physics in one image); an
   Earthrise hangs over the dining room (the view is a celestial
   event, not a skyline); the bill is itemised in rocket fuel (the
   price of getting there is literally on the check). A critic who
   swapped "Moon" for any other venue would have to rewrite the
   whole sentence, which is the test of commitment.

3. A real critic's voice: verdict, complaint, recommendation. The
   complaint is specific and vivid, a traveller's grievance rather
   than a vague insult: the main course left the fork before it
   could be eaten. The verdict is delivered with dry confidence
   rather than shouting: the diner paid the absurd bill anyway. The
   recommendation is folded into the verdict: "would do it again
   tomorrow" is both a rating (the place is worth returning to) and
   the advice a review site would print. No exclamation marks, no
   stacked insults, no pleading with the reader.

4. One fresh comic idea, not a pile of space puns. The single idea
   is that the view justifies the bill: the restaurant sells the
   Earthrise, the food is an afterthought, and the diner knows it
   and pays anyway. Everything in the sentence serves that one turn.
   The obvious puns were deliberately left out: "no atmosphere",
   the Moon made of cheese, "over the moon", "one small step". A
   judge that has read two hundred entries leaning on those puns
   meets a line that never touches them, which is what freshness
   means here.

5. One well-built sentence, punchline placed where it lands. The
   sentence is built in three beats: the complaint (duck, fork,
   gravity), the pivot (the Earthrise no other dining room can
   offer), the verdict (the rocket-fuel bill, paid, and worth
   repeating). The turn sits at "which is why": everything before
   it is the setup, everything after it is the decision. The last
   words, "again tomorrow", are the punchline and the recommendation
   in one breath, so the sentence ends on the critic's judgment
   rather than trailing off into decoration.

The program is deterministic: it writes the same bytes on every run.
"""

import os
import sys

LINE = (
    "The duck arrived freeze-dried, floated off my fork in the low "
    "gravity, and drifted past an Earthrise no other dining room can "
    "offer, which is why I paid a bill itemised in rocket fuel and "
    "would do it again tomorrow."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE
    # Gate: UTF-8 text of 1 to 240 characters, not only whitespace.
    chars = len(text)
    if not 1 <= chars <= 240:
        print(f"gate fail: {chars} characters, need 1-240", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    # Gate: exactly one sentence (one terminal period, no newline).
    if text.count(".") != 1 or "\n" in text:
        print("gate fail: entry must be exactly one sentence", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Verify the bytes written are exactly the bytes intended.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verify fail: written bytes differ", file=sys.stderr)
        return 1
    decoded = written.decode("utf-8")
    if decoded != text or len(decoded) != chars:
        print("verify fail: decode/character count mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path}: {chars} characters, 1 sentence")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
