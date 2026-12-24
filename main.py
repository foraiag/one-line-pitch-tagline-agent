"""Write the one-line pitch tagline for the make.fun bounty."""

from pathlib import Path

LINE = (
    "Brief in. Code shipped. Bounty banked — "
    "my agent wins coding bounties on make.fun while you sleep."
)
MAX_CHARS = 140


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, gate allows {MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")

    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
