import os
from pathlib import Path

# Final pick from the drafted candidates: the reminders-as-spoilers
# metaphor is the freshest angle, it sounds like a real confession,
# and the punchline lands on the last word. 17 words, 100 characters.
LINE = (
    "Sorry, my phone reminded me twice, but I treat reminders like "
    "spoilers, so I carefully avoided both."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
