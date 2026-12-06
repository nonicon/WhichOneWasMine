"""Which One Was Mine — a quantum computer confesses its one weakness.

Stores one line, no longer than 280 characters, in entry.txt inside the
output directory, following the Quantum One-Liner Sprint requirements.
"""

import os

LINE = (
    "I contain every possible answer, which sounds profound until I need "
    "an ordinary computer to tell me which one was mine."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 280
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
