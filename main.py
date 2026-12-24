import os

ENTRY = """Santal 33 at the Kitchen Table (inspired-by, not the original)
100g batch (~14% strength), 0.1g scale:
perfumer's alcohol 86.0g, sandalwood oil 5.0g, iris accord 2.0g,
cedarwood oil 2.0g, ambrox 1.5g, leather accord 1.0g,
violet accord 0.9g, cardamom oil 0.8g, papyrus accord 0.8g = 100.0g.
Swaps (same g): cypriol for papyrus, Sandalore for sandalwood.
Method: alcohol into a clean amber bottle. Add ambrox, iris, leather;
swirl till fully dissolved - ambrox is slow; don't rush. Add
sandalwood, cedar, papyrus, then cardamom and violet last so the
bright top stays fresh. Cap tightly; label the date.
Macerate 3-4 weeks cool and dark: shake daily in week one, then cure
undisturbed. Harsh first; by week three, dry wood, powder and leather.
Optional: chill overnight, coffee-filter, rest 48h, then wear.
Safety: patch test first - dab the inner elbow, wait 24 hours; do not
use if itchy or red. Keep from eyes, flames and children; never wear
oils undiluted; check suppliers' IFRA skin limits.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
