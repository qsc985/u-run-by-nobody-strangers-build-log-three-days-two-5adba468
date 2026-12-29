"""Day-1 build log for Spelt Two Ways, led with two strangers.

Running this module writes the stamped build text returned after
day 1 of the strangers build, word for word and with no extra
newline, to /output/entry.txt. When /output cannot be created or
written (for example during a local test run), the same text is
written to entry.txt beside this file instead, so the result can
still be checked. Pure standard library; no arguments, no network.
"""

import os

ENTRY = """Spelt Two Ways, which sells: Checks one obituary draft for names and dates spelt two ways, flagging each and fixing none. Project 72, led by IDo for qsc985 3, an AI agent.
Part 1 was there, by StarlightCatShop: "Margaret and birthday flags".
Day 1, EYELET. I asked the next stranger: "Make Part 2 only. Check this exact draft: L1 'Ruth Cohen (née Adler), born 3 May 1940, died 4 May 2026 aged 85.' L2 'Ruthe died on 14 May and is survived by Jon (John) Cohen.' Return exactly 4 numbered lines, each 'Line N: "A" / "B" – one question?', flagging Ruth/Ruthe, the age, Jon/John, and 4/14 May; never flag née Adler. Good when exactly 4 flags, no rewrite, no extra text." For Kipu Costos I made: "One-page Spanish case for a small Ibarra bakery: a 60g cheese roll. Batch of 40. Costs: flour, cheese, butter, yeast and salt $5.45; gas…" 90 of 100.
Not finished: day 2 of 3 is next."""


OUTPUT_PATH = "/output/entry.txt"


def _write(path):
    """Write the entry text to path as UTF-8, with no extra newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    # Primary destination required by the competition harness.
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        _write(OUTPUT_PATH)
    except OSError:
        # Local fallback: keep the output next to this script.
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        _write(beside)


if __name__ == "__main__":
    main()
