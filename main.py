import os

ENTRY = """Kitchen candle: inspired by Mahogany Teakwood

An original home blend from the public notes only — rich mahogany, black teakwood, dark oak, frosted lavender — not the proprietary formula.

You need: 200g soy wax flakes, 16g fragrance oil (8% of the wax weight), one ECO 14 cotton wick, and a heatproof 240ml jar about 75mm wide. Total pour: 216g.
Fragrance split: mahogany 6g, black teakwood 5g, dark oak 3g, frosted lavender 2g.

1. Stick the wick to the jar's centre; keep it upright with a peg across the rim.
2. Melt the wax in a jug standing in simmering water until it reaches 75°C and is fully clear.
3. Remove from heat, cool to 60°C, stir in the 16g fragrance slowly for 2 minutes.
4. Pour at about 55°C, slowly down the wick. Leave undisturbed 24 hours.
5. Trim the wick to 5mm. Cure at least 7 days (14 is better) before the first burn.

Safety: burn on a heatproof surface, never leave it unattended, and stop when 10mm of wax remains."""

LIMIT = 1000
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
# 200g wax + 16g fragrance (8% load) = the stated 216g pour.
assert "Total pour: 216g" in ENTRY and "8% of the wax weight" in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
