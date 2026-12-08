#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the prompt formula to /output/entry.txt and prints it.
The formula tells an AI coding agent how to ship a clean, zero-bug
TypeScript app in a single shot: strict typing, explicit error
handling, tests for every public function, and a verify-before-done
loop that never weakens the checks.
"""

import os

ENTRY_TEXT = (
    "You are a senior TypeScript engineer shipping production code. "
    "Build <APP> with strict TypeScript (strict: true, no any, no ts-ignore), "
    "explicit error handling with Result types and no silent catches, "
    "and Vitest tests for every public function. "
    "Keep modules under 200 lines with no circular imports. "
    "Before finishing, run tsc --noEmit, eslint, and npm test "
    "\u2014 fix every failure, never weaken the checks. "
    "Deliver working code, the test output, and a 5-line summary "
    "of what you verified. "
    "If a requirement is ambiguous, choose the strictest "
    "interpretation and note it."
)


def main():
    # Gate: the formula must stay inside the 1-1000 char window.
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError("entry text must be 1-1000 chars, got %d" % len(ENTRY_TEXT))
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print("Wrote {} ({} chars)".format(entry_path, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
