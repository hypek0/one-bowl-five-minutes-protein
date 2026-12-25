from pathlib import Path


def main():
    fragments = [
        "Whisk 200g Greek yogurt, ",
        "100g cottage cheese, ",
        "1 tbsp peanut butter, cinnamon and honey; ",
        "top with 30g granola and banana — ",
        "38g protein, tastes like cheesecake that lifts.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 180, len(text)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
