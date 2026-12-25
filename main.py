# Quick white bean and smoked salmon salad, ready in four minutes.
from pathlib import Path


def main():
    fragments = [
        "Warm 160g white beans ",
        "with 60g smoked salmon; ",
        "add 20g rye crisps, ",
        "dill and lemon; ",
        "34g protein, ready in 4 minutes — ",
        "a salad that quietly replaced lunch.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 180, len(text)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
