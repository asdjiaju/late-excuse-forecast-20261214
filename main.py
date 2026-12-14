"""Funniest one-line excuse for being late: blame the forecast.

Gate is 140 characters; output is entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

EXCUSE = (
    "I dressed for the forecast, the forecast changed its mind "
    "twice, and my umbrella is still in a taxi from 2019."
)


def main() -> Path:
    if len(EXCUSE) > 140:
        raise ValueError(len(EXCUSE))
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(EXCUSE, encoding="utf-8")
    return path


if __name__ == "__main__":
    print(main())
