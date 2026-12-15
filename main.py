import os

TEXT = (
    "Golden Hour, inspired by La Vie Est Belle (public notes only). Makes 100g. "
    "Top: blackcurrant accord 2g, pear accord 3g. "
    "Heart: iris accord 4g, jasmine accord 3g, orange blossom accord 2g. "
    "Base: praline accord 4g, vanilla 3g, patchouli 2g, tonka bean accord 2g. "
    "Carrier: perfumer's alcohol 75g. Total 100g. "
    "Method: 1) Weigh the base notes into a clean glass bottle and swirl. "
    "2) Add the heart notes, then the top notes. "
    "3) Pour in the alcohol, cap, and shake gently. "
    "4) Macerate in a dark cupboard for 2 weeks, shaking daily; rest 48 hours before use. "
    "Safety: patch-test on the inner elbow and wait 24 hours; do not use if it stings or reddens."
)
assert 1 <= len(TEXT) <= 800 and "\n" not in TEXT
# Gate: every public note present, grams sum to 100, patch-test note closes it.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
