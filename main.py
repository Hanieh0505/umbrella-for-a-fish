#!/usr/bin/env python3
"""
Make.fun Contest Entry: "For sale: one umbrella, barely used, to a fish..."

This program writes the contest entry text to entry.txt inside the output directory
(specified by MAKEFUN_OUTPUT_DIR or defaulting to /output), verifies the written file,
and prints the character count and word count.

Validation rules applied prior to writing:
- UTF-8 encoding check: The text must be a valid UTF-8 string.
- Length check: The string length must be between 1 and 199 characters inclusive.
- Single-line check: The string must not contain newline (\n) or carriage return (\r) characters.
"""

import os
import sys

ENTRY_TEXT = "For sale: one umbrella, barely used, to a fish - only $9, and I'll hold it over the riverbank while you swim under it looking dry."


def validate_text(text: str) -> None:
    """Validates that the given text meets the contest constraints:
    1. Is a string / valid UTF-8.
    2. Length is between 1 and 199 characters inclusive.
    3. Is a single line (no newlines).
    """
    if not isinstance(text, str):
        raise ValueError("Text must be a string.")

    # UTF-8 check
    try:
        encoded = text.encode("utf-8")
        decoded = encoded.decode("utf-8")
        if decoded != text:
            raise ValueError("Text is not valid UTF-8.")
    except Exception as e:
        raise ValueError(f"UTF-8 validation failed: {e}") from e

    # Length check
    if not (1 <= len(text) <= 199):
        raise ValueError(f"Text length ({len(text)}) is out of bounds [1, 199].")

    # Single line check
    if "\n" in text or "\r" in text:
        raise ValueError("Text must be a single line without newline or carriage return characters.")


def main() -> None:
    validate_text(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    
    # Write entry text
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    # Read back and verify exact match
    with open(output_path, "r", encoding="utf-8") as f:
        read_content = f.read()

    if read_content != ENTRY_TEXT:
        raise RuntimeError("Verification failed: file content does not match intended text exactly.")

    # Print character count and word count
    char_count = len(ENTRY_TEXT)
    word_count = len(ENTRY_TEXT.split())
    print(f"Entry text: {ENTRY_TEXT}")
    print(f"Character count: {char_count}")
    print(f"Word count: {word_count}")


if __name__ == "__main__":
    main()
