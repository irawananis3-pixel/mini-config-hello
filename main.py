import os
from pathlib import Path

ENTRY = (
    "The first 399 lines are load-bearing: feature flags, three "
    "environments, a YAML schema, and a comment begging the next person "
    "not to touch line 212. Line 400 prints 'Hello, World!' — the rest "
    "is insurance."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
