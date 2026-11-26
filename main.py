"""Two-Sentence Horror.

Writes one two-sentence horror story to $MAKEFUN_OUTPUT_DIR/entry.txt.

Why this story: the first sentence sets up an ordinary mystery — piano
music drifting up from a flat the landlord says is empty. The second
sentence reframes it completely: the piano is in the narrator's own
living room, so whatever has been playing it is inside the narrator's
home, not below it. The dread is quiet and specific — no monster, no
"it was behind me", just the realisation that the sound was never
coming from somewhere else. The wording also avoids abbreviations with
periods, so the text is unambiguously two sentences.
"""

from pathlib import Path
import os

LINE = "Every night after midnight, the tenant downstairs plays the piano, and the landlord swears the flat below mine has been empty for six months. The piano is in my living room."


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


def main() -> None:
    # Second revision: replaced "at 2 a.m." with "after midnight" so the
    # story is unambiguously two sentences, and trimmed the first sentence
    # so the twist lands sooner.
    write_line(entry_path())


if __name__ == "__main__":
    main()
