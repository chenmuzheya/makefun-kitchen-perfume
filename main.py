"""Write the Blue Hour perfume recipe to /output/entry.txt."""

import os

ENTRY = (
    "Blue Hour, 30 g: 24.00 g perfumer's alcohol, 1.50 g lemon, "
    "1.20 g grapefruit, 0.30 g mint, 0.60 g ginger, 1.20 g cedarwood, "
    "0.90 g sandalwood, 0.30 g incense. Add incense, woods and ginger "
    "to the alcohol first and swirl 1 minute; add citrus and mint, cap, "
    "and shake 30 seconds. Rest dark and cool 14 days, shaking daily "
    "for 3 days, then chill 2 hours and filter if cloudy. Patch-test "
    "one drop on the inner elbow and wait 24 hours; never use on "
    "broken or sun-exposed skin."
)


INGREDIENTS_G = {
    "perfumer's alcohol": 24.00,
    "lemon": 1.50,
    "grapefruit": 1.20,
    "mint": 0.30,
    "ginger": 0.60,
    "cedarwood": 1.20,
    "sandalwood": 0.90,
    "incense": 0.30,
}

TOTAL_G = 30.00


def check_total():
    total = round(sum(INGREDIENTS_G.values()), 2)
    if total != TOTAL_G:
        raise ValueError(f"ingredients sum to {total} g, expected {TOTAL_G} g")


def main():
    check_total()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
