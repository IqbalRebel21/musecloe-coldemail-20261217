#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula — make.fun entry.

Judge criteria, in order: on-subject (one reusable fill-in formula plus
one filled example, under 40 words total), practicality (a busy stranger
would actually open the example; clear at a glance; no spam gimmicks),
specificity (concrete recipient/offer details, not vague praise),
reusability (obvious, few slots; works for another recipient, offer and
sender), and craft (natural, compact, example follows the formula
exactly).

Candidate patterns weighed pairwise against those criteria:
- Peer proof ("[Name] — [peer] cut [metric] by [number]; same for
  [company]?") is specific, but only reusable for senders who happen to
  have a named peer result, so it loses on reusability.
- A tiny-asset ask ("want a 9-word opener?") is practical and curious,
  but the offer stays vague, so it loses on specificity to a measurable
  gain stated in numbers.
- An internal-pain claim ("your demos no-show 38%") is specific yet not
  credible from a stranger; a publicly observable trigger (hiring,
  launch, expansion) proves the email is not a mass blast and can be
  refilled for any recipient, so it wins on practicality.
- "Quick idea for [company]..." and similar openers read as generic
  outreach gimmicks and carry no concrete detail of their own.

The chosen formula therefore leads with the recipient's name and a
public trigger, then promises a measurable gain while naming the added
cost it avoids. Four obvious slots, one short question, no caps, no
exclamation, nothing that reads as spam.
"""

FORMULA = (
    "Formula: [Name], noticed [public trigger] — "
    "[measurable gain] without [added cost]?"
)

# The filled example mirrors the formula slot for slot, in order:
# [Name] = Maya, [public trigger] = Brightpath hiring 3 SDRs,
# [measurable gain] = 22% more demos, [added cost] = another hire.
# A real-sounding company (not a placeholder name), a counted hiring
# trigger a stranger could genuinely have seen, a quantified gain in
# the recipient's own unit (demos), and the exact cost a sales leader
# hiring SDRs is trying to avoid. Eleven words: readable at a glance
# in an inbox list, personal enough to open, concrete enough to trust.
EXAMPLE = (
    "Example: Maya, noticed Brightpath hiring 3 SDRs — "
    "22% more demos without another hire?"
)

ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    # Task cap: formula plus example under 40 words in total.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip()
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
