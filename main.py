#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line to entry.txt.

Judge brief (competition.yaml): a one-line excuse for missing a deadline,
judged head to head on staying on subject, sounding like a real excuse
said out loud with specific detail, earning the laugh from surprise or a
sharp turn, landing on first reading, and staying tight.

Champion (from a 16-candidate pairwise tournament): the toddler-rename
line beat the runner-up log-line on criterion #1 (stays on subject) plus
criterion #3 — the twist is a hard reversal, from "finished" to "worse
than undone", with a hyper-specific filename as the proof.
"""

import os
import stat

ENTRY = (
    "The report was finished Friday at 6 PM; then my toddler renamed it "
    "'poop_final_FINAL_v7.docx' and emailed it to the whole board."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8, 1 to 140 characters, single line.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 140:
        raise SystemExit(
            f"entry fails gate: {len(ENTRY)} chars (must be 1-140, single line)"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
