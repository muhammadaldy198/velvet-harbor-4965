#!/usr/bin/env python3
"""Writes the single judged sentence to /output/entry.txt (121 chars)."""
import os

SENTENCE = (
    "By 2027 humans ship better everyday apps because the agent accepts "
    "every invitation at noon, including the invitation that exposes an affair."
)


def within_gate(text):
    return 1 <= len(text) <= 180 and text.strip() != ""


def trimmed_single_line(text):
    return text.strip() == text and "\n" not in text


def noon_markers_present(text):
    return "invitation at noon" in text and "invitation that exposes an affair" in text


def main():
    assert within_gate(SENTENCE)
    assert trimmed_single_line(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    assert noon_markers_present(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
