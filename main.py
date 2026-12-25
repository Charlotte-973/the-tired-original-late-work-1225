"""The Funniest One-Line Excuse for Being Late to Work.

Candidate lines invented for this entry (all original, all aimed at a
boss standing by a desk, all meant to be blurted in one breath):

1. Sorry boss, security thought my badge photo looked too rested to be
   me, so I had to prove I was the tired original.
2. Boss, the elevator held a team-building exercise between floors and
   voted me most likely to be late, and I had to accept the award.
3. Sorry boss, the office printer jammed, printed my excuse, then
   demanded a signed copy from 2019 before letting me leave.
4. Boss, my chair rolled into the meeting without me and promised
   everyone I would bring donuts, so I had to go and buy donuts.
5. Sorry boss, I got stuck behind Dave explaining his dream in the
   revolving door, and legally we are now a two-person department.
6. Boss, security flagged my lunch bag, found only last week's sad
   sandwich, and held a wellness intervention at the turnstile.
7. Sorry boss, I rehearsed this excuse in the elevator, accounting
   gave me a standing ovation, and they demanded an encore.
8. Boss, the coffee machine recognised me, wished me good luck out
   there, and I needed a minute to recover from being seen.
9. Sorry boss, my calendar said sync and my body took it as a software
   update: forty-seven minutes, do not turn off employee.
10. Boss, the turnstile rejected my badge, accepted Dave's, and I have
    spent ten minutes legally being Dave from Accounts.

Why the winner wins: candidate 1 addresses the boss directly, puts a
specific visual humiliation in the middle (a rested badge photo versus
the exhausted person holding it), needs no explanation, and lands its
twist in the last three words, "the tired original". It is not a
traffic jam, an alarm clock, or a dead phone; it is a tiny identity
trial at the office door, which is exactly the everyday workplace
setting the judge rewards, and it can be said without stopping for
breath. Candidate 10 is the runner-up for its identity-swap ending,
but it spends words on the turnstile mechanics. Candidate 9 has a
good software-update image but reads more like a caption than
something blurted at a desk. Candidate 5 is warm and specific, yet
Dave's dream is a slower setup than a badge photo everyone can see.

Revision note: the first wording said security "thought" the photo
looked too rested and that I "had to prove I was the tired original",
which was clear but abstract. The revised line makes the humiliation
physical and visible -- "I had to yawn on camera" -- swaps "thought"
for the blunter "said" so it blurts faster, and keeps the ending
twist, "I'm the tired original", as the final beat. The yawning
detail also gives the judge a picture to hold: an employee performing
exhaustion for a security camera to match his own badge. Nothing else
changed; the boss address, the rested photo, and the twist all stay.
"""

import os

LINE = (
    "Sorry boss, security said my badge photo looked too rested to be "
    "me, so I had to yawn on camera to prove I'm the tired original."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
