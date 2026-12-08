"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the complete, repeatable AI Shorts formula (279 chars) to
/output/entry.txt. Applied beat by beat to "I Let My AI Farm a Testnet
While I Slept": hook 0-2s, per-word captions, second-by-second retention
beats, exact tool chain, and how the three locks carry across the series.

The formula is built from the five judged sections (hook, captions,
beats, tools, series) so each lock can be swapped without touching the
others. The sealed gate allows at most 280 characters, so the joined
entry is asserted against that ceiling before anything is written.
"""
import os

# H: hook lock - exact 0-2s frame, first spoken line, open loop.
HOOK = "H:0-2 alarm 06:00,$412>$438,VO 'My AI traded all night-1 trade broke it?'"
# C: caption lock - per-word, font, placement, highlighted words + why.
CAPTIONS = "C:per-word,Anton,low,yellow $/time=stakes."
# B: retention lock - second-by-second beats, re-hook, loop payoff.
BEATS = "B:2-8 02:00/03:30/05:00 1L,8-12 rehook '05:00 fail',12-20 fix,20-26 $,26-30 '2x?' loop."
# T: tool chain - generate, voice, caption, cut with exact settings.
TOOLS = "T:GPT-4o,E11 Adam,CapCut,9:16/30fps."
# S: series lock - what stays fixed from one Short to the next.
SERIES = "S:same alarm/font/times,new fail/day."

ENTRY = " ".join([HOOK, CAPTIONS, BEATS, TOOLS, SERIES])

assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Verify the round-trip: what landed on disk must be exactly the formula.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == ENTRY, "entry.txt content mismatch"
assert written.strip(), "entry must not be blank"

print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
