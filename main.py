#!/usr/bin/env python3
# Bus excuse: warm-engine + cold-feet pun, first-person smug vehicle voice.
"""Bus excuse: writes one-sentence bus-driven excuse to /output/entry.txt."""


def main():
    excuse = "Half my focus was on keeping that warm engine loop\u2014your stop can handle getting cold feet."
    output_path = "/output/entry.txt"
    import os

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


if __name__ == "__main__":
    main()
