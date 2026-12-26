"""A complete bowl of ramen, compressed into a single sentence."""

STEPS = (
    "Simmer 1L water with miso, soy, sesame oil and garlic",
    "cook ramen 2 minutes",
    "add broth",
    "top with soft egg, scallions and chili oil",
    "and warm the bowl first so it stays hot",
)


def recipe():
    line = ", ".join(STEPS) + "."
    assert len(line) <= 200, len(line)
    for keyword in ("miso", "2 minutes", "egg", "warm the bowl"):
        assert keyword in line, keyword
    return line


if __name__ == "__main__":
    print(recipe())
