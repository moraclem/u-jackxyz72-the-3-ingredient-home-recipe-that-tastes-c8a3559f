"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

LINE = (
    "Chicken thighs, red grapes, and shallots: roast skin-up at 220°C, "
    "untouched, until the grapes collapse into a glossy sauce and the "
    "skin shatters."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
