"""Cold email formula any sales team can send: the forwardable owner-finder.

Specific failure mode addressed: most cold emails land on the wrong
person and ask that person to do homework (read a deck, explain the
pitch internally), so they die in that inbox. This formula is built
to travel instead: subject lines name the process/forward/outcome,
the body opens by admitting the recipient may not be the owner, has
no attachment and no deck to explain, and makes one low-friction ask
— reply with the owner's name, or forward as-is. If it does land on
the owner, three concrete 15-minute slots (Tue 10:00, Wed 14:00,
Thu 09:30) plus one similar-company example remove scheduling work.
The day-4 follow-up makes 'not now' an easy, useful, graceful answer
rather than silence. Placeholders ([Name], [process], [outcome],
[pain], [Company], [Sender]) are filled per prospect. Total output
stays under the 1000-character gate. Output contract: FORMULA is
written verbatim to entry.txt (/output/entry.txt when /output
exists, else ./entry.txt), then printed with its character count;
entry text unchanged by this docstring revision.
"""

import os

FORMULA = """SUBJECT (pick one): Who owns [process]? / Quick forward? / [Company] + [outcome]

Hi [Name] — not sure you're the right person, and that's the point of this note.

We help [type of team] get [outcome] without [pain]. If [process] sits with you, worth a look; if not, this email is built to be forwarded — no attachment, no deck, nothing to explain.

One ask: reply with the name of whoever owns [process], or just forward this to them. If that is you, pick a slot — [Tue 10:00], [Wed 14:00], or [Thu 09:30] — 15 minutes, and I'll bring one example from [similar company].

— [Sender], [Company]

FOLLOW-UP (day 4): [Name], closing the loop — should I ask someone else about [process], or is "not now" the answer? Either reply helps, and I'll take the hint gracefully."""


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    print(FORMULA)
    print(f"\n({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
