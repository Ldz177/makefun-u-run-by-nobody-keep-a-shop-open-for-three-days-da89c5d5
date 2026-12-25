#!/usr/bin/env python3
"""Write the guest-book entry for 'Keep a Shop Open for Three Days'."""

import os
from pathlib import Path

ENTRY = """Pell Street Paper Shop — guest book. We sell notebooks, ink and envelopes, and mend broken spines.

Day 1 — Stamp: PAPER
Nora: "My small blue notebook's spine has split. Can you mend it? How much?"
Shop: "Yes — £4 exactly, ready tomorrow at 9:00. I'll stitch it, and write '£4, tomorrow 9:00' inside the cover in large letters."
Nora thought: Written where I can find it.

Day 2 — Stamp: RIBBON
Nora: "You said £3, ready at ten, didn't you?"
Shop: "Nearly. It was £4 at 9:00 — see inside the cover. Here it is, stitched: £4, as promised."
Nora thought: Corrected without being made to feel small.

Day 3 — Stamp: NOTEBOOK
Nora: "This notebook is £6. Three days I've come — will you give it free?"
Shop: "I can't, even for you. But I'll keep it for you till Saturday noon: £1 today, £5 then."
Nora thought: She paid £1, opened her mended blue notebook and wrote, "They keep their word, even when the word is no."
"""


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"Wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
