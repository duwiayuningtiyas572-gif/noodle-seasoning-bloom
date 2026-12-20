import os
from pathlib import Path

ENTRY = (
    "Brown sliced garlic in a spoon of butter, fry the seasoning in that fat "
    "30 seconds before water; glossy, nutty, savoury broth then clings to "
    "every strand instead of pooling thin."
)


def main() -> None:
    # Guard the bounty format: one sentence, at most 180 characters
    # including the trailing newline written to entry.txt.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert len(ENTRY) + 1 <= 180
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
