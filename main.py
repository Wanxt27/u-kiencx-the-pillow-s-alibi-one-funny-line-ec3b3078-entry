"""The Cold Side Defense.

One funny line spoken by a pillow defending itself for making
its owner late, written to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Your Honor, he flips me for the cold side every night — "
    "I simply returned the favor and flipped his morning."
)


def check_gate(line: str) -> None:
    """Keep the alibi inside the 160-character gate, one line only."""
    if not 1 <= len(line) <= 160:
        raise ValueError("pillow alibi must be 1-160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("pillow alibi must be one non-empty line")


def main() -> None:
    check_gate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    staging = output_dir / ".entry.txt.tmp"
    staging.write_bytes(payload)
    staging.replace(output_dir / "entry.txt")
    if (output_dir / "entry.txt").read_bytes() != payload:
        raise RuntimeError("entry.txt readback did not match the alibi")


if __name__ == "__main__":
    main()
