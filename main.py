"""Entry for the make.fun bounty "The 3-Ingredient Home Recipe That
Tastes Expensive".

Prize pool: $2 across 3 paid places ($1 / $0.60 / $0.40).

Gate: this program must write ``/output/entry.txt`` as UTF-8 containing
one line of at most 160 characters naming three cheap ingredients and
the one small trick that makes the dish taste like fine dining.

Pairwise judging criteria, in order: appetite, specificity,
cookability.

Selection: five candidates were run through the local judge filter
(``judge_text.py``) with the criteria verbatim and in order and
``--max-chars 160``. Ollama was unavailable, so the filter used its
heuristic fallback; this line was the recommended winner at 76/100
(index 0, tied top score). The runners-up slow-scrambled eggs in
chili crisp, warmed Medjool dates with goat cheese and walnuts,
charred corn with lime and cotija, and shingled potatoes with
parmesan and rosemary.

Why the winner works: exactly three cheap ingredients - cherry
tomatoes, tinned sardines, sourdough - and one concrete trick,
blistering the tomatoes in the sardines' own oil so nothing is
wasted and the sauce builds itself. It is specific and cookable in
one pan, and the result reads jammy, smoky and restaurant-rich.
"""

import os
from pathlib import Path

ENTRY = (
    "Blister cherry tomatoes in the oil from tinned sardines, spoon "
    "both over charred sourdough while bubbling: jammy, smoky, "
    "restaurant-rich."
)


def check(text: str) -> str:
    """Validate *text* against the bounty gate and return it unchanged.

    Raises ValueError with a plain reason if any rule is broken.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text or "\t" in text:
        raise ValueError("entry must not contain doubled spaces or tabs")
    if not text.isascii():
        raise ValueError("entry must use plain ASCII punctuation only")
    for ingredient in ("cherry tomatoes", "sardines", "sourdough"):
        if ingredient not in text.lower():
            raise ValueError(f"entry must name the ingredient {ingredient!r}")
    # Revision after local gate review: the one trick must stay
    # explicit - tomatoes blistered in the sardines' own oil, served
    # bubbling - or the line collapses into a plain sardine toast.
    if "oil from tinned sardines" not in text.lower():
        raise ValueError("entry must name the trick: the sardines' own oil")
    if "bubbling" not in text.lower():
        raise ValueError("entry must serve it bubbling, straight from the pan")
    if any(f" {mark}" in text for mark in ".,!?;:"):
        raise ValueError("entry must not have a space before punctuation")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def main() -> None:
    """Write the checked entry, then read it back and re-check it."""
    line = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    check(written)
    if written != line:
        raise ValueError("read-back does not match the entry that was written")

    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
