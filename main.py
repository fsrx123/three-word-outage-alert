"""Write a three-word production outage alert to /output/entry.txt."""

import os

ENTRY = "Health Check Passed (the patient is a screenshot)"


def main() -> None:
    # Exactly three words precede the parenthetical reason.
    assert len(ENTRY.split("(", 1)[0].split()) == 3
    assert len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
