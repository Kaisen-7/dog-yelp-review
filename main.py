"""Writes the dog's one-line Yelp review of living with its owner."""

import os

REVIEW = (
    "4/5 stars. Walks: inconsistent. Snacks: excellent. He narrates his day "
    "to me like a coworker and cries at dog movies. Docked one star: vacuum."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(REVIEW + "\n")
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
