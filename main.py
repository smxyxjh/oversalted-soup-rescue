import os

# Rescue plan, at most 120 words: dilute with unsalted volume rather
# than masking salt with sugar, and keep half the pot untouched so
# nothing is wasted if the first fix overshoots.
ENTRY = """1. Ladle half the soup into a second pot; keep it as your salt reserve.
2. To the first pot add 750 ml hot water, 400 g frozen peas or sweetcorn, and 200 g potato cut in 1 cm cubes; simmer 8 minutes, until just tender.
3. Blend one-third smooth, stir back, then add 1 tablespoon lemon juice, 2 tablespoons olive oil, and a handful of chopped herbs if you have them.
4. Taste. If still salty, stir in more water 250 ml at a time; if bland, add back reserved soup a ladle at a time.
Why it works: extra unsalted volume dilutes the salt; acid and fat rebalance flavour without hiding it."""


def main() -> None:
    words = len(ENTRY.split())
    assert words <= 120, f"entry is {words} words, over the 120-word limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({words} words)")


if __name__ == "__main__":
    main()
