"""Save the Oversalted Soup — one rescue plan, at most 120 words."""

import os

ENTRY = """1. Ladle half the soup (about 1.5 litres) into a container; cool and freeze it as tomorrow's seasoned base — nothing wasted. (2 minutes)
2. Add 1.2 litres hot water, 400g unsalted chopped tomatoes, 2 grated carrots and 1 small potato in 1cm cubes. (3 minutes)
3. Simmer 10 minutes, stirring twice, until the potato is tender; mash a few pieces against the pot to restore body.
4. Stir in 1 tablespoon lemon juice, 1 teaspoon sugar and a handful of chopped herbs; taste. Still sharp? Add 200ml hot water, simmer 2 more minutes.
Why it works: replacing half the salty liquid with unsalted ingredients halves the salt, while acid and sweetness rebalance the flavour."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
