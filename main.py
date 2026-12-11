import os
from pathlib import Path

ENTRY = (
    "500g potato gnocchi, 60g butter, 12 sage leaves: sear gnocchi unboiled, "
    "undisturbed 3 min, crisp sage as butter turns nut-brown, spoon over—bistro-gold."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
