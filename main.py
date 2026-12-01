#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes the tournament-winning excuse line to entry.txt.

The line was chosen by an internal pairwise tournament over 32 candidate
variants, judged against the published judge brief (must be an excuse a
human gives for missing a deadline; funnier wins; concrete human detail;
sounds said out loud; fresh wording) and the 8 one-liner winner rules from
the 26 Nov 2026 study. Payout curve: winner-takes-all, $2 to #1 only, so
the entry is built against the single top spot, not a pay line.

Tournament (16 seeded from the 32 after the 8-rule screen; the AGENTS.md
frame candidate was generated but screened out on brief criterion 4 -- it
is not something a real person says out loud):
  R1: #1 dog/vet > #2 parrot PIN; #14 landlord/wallpaper > #4 poop file;
      #30 hold-music ringtone > #26 cleaner note; #18 cat/Dave > #6 $5 password;
      #13 wrong Karen/legal > #28 burnt pizza; #25 hostage outbox > #11 laptop smile;
      #27 no flowers > #17 14 finals; #8 divorce > #9 timeshare salesman.
  QF: #1 > #14; #18 > #30; #13 > #25; #8 > #27.
  SF: #1 > #18 (the 'bold strategy' kicker is a known meme phrase, costing
      freshness); #8 > #13 (the divorce personification is the bigger laugh).
  Final: #1 > #8 -- #1 upgrades the most tired excuse in history (dog ate
      my homework) with a courtroom reframe; #8's snoozed-alarm setup is
      itself the most familiar excuse of all.
"""

import os
import sys

# Tournament winner (32 candidates, 16-seed bracket). Three beats: the dog
# eats the draft, destroys the evidence, and the vet wants a bribe to
# testify. Specifics: Dr. Patel (name), $400 (digit). 112 chars.
# REVISED after first run: the kicker was "testify in my defense" (the
# speaker on trial); "testify for the dog" is the better punch -- it puts
# the dog itself on trial, lands the callback word "dog" last, and is the
# more surprising reframe of the courtroom frame.
ENTRY = (
    "My dog ate the draft, then threw up the evidence, and now Dr. Patel "
    "wants $400 before he'll testify for the dog."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Plain open() honours the process umask, which can leave the file
    # 0660 and unreadable to the grader's uid (a sibling entry was rejected
    # for exactly that). Force world-readable 0644 on the deliverable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
