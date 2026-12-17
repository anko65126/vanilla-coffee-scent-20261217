"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

RECIPE = """VANILLA-COFFEE ROOM SCENT (stovetop simmer)

YOU NEED
- 500 ml water in a small saucepan
- 30 g whole coffee beans, lightly cracked
- 1 vanilla pod, split (or 5 ml vanilla extract)
- 1 cinnamon stick, 2 cloves, 5 g brown sugar

METHOD
1. Bring the water to a bare simmer, never a rolling boil.
2. Add everything, stir once, heat to its lowest setting,
   lid off.
3. Top up with hot water every 30 minutes; one pot scents a
   medium room for about 3 hours. Strain, chill, and reuse
   the beans and spices once more the next day.

THE SCENT
Warm espresso first, vanilla cream underneath, cinnamon only
as a whisper at the end: a quiet cafe at closing time, not a
candle shop. Nothing burns, so no smoke fights the coffee.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
