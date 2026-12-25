"""The suitcase speaks after the trip (revised). Finisher pass: output verified deterministic.

Overpacking, airport sitting, and the unopened-by-the-door ending
in one line under the 160-character cap.
"""
import os
from pathlib import Path

VOICE = ("You packed for five days, shopped for twelve, sat on me to close "
         "me at the airport - now I live unopened by the door, the real souvenir.")


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(VOICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()  # deterministic entrypoint
