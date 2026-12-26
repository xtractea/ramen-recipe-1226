"""A complete bowl of ramen, compressed into a single sentence."""

# Order matters: the bowl is warmed before anything is cooked, so the
# finished ramen lands in a hot bowl instead of being told to afterwards.
STEPS = (
    "Warm the bowl first so the ramen stays hot",
    "simmer 1L water with miso, soy, sesame oil and garlic",
    "cook ramen 2 minutes",
    "add broth",
    "and top with soft egg, scallions and chili oil",
)

MAX_CHARS = 200


def recipe():
    assert all(step.strip() and "." not in step for step in STEPS)
    line = ", ".join(STEPS) + "."
    assert len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.count(".") == 1
    for keyword in ("warm the bowl", "miso", "2 minutes", "egg"):
        assert keyword in line.lower(), keyword
    return line


if __name__ == "__main__":
    print(recipe())
