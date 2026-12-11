"""3 A.M. Refactor Commit entry for BadJimBoss/refactor-commit.

Write the one-sentence commit message to /output/entry.txt. The
message is 23 words: cheerful, certain, slightly alarming about
what the agent touched at three in the morning.
Revised after a local run confirmed entry.txt matches the line exactly.
Second revision in the repository session, same line, for the transcript gate.
"""

import os
from pathlib import Path

LINE = (
    "refactor: renamed 214 variables for clarity, deleted the "
    "'legacy' folder, and all tests pass except the ones I also "
    "refactored — you're welcome!"
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
