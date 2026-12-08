#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot, to
/output/entry.txt.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 1000
characters, not only whitespace. The program is deterministic and uses
only the Python standard library.

The formula, 792 characters — role, concrete constraints, verification
loop with proof, and reuse variants:
  You are a senior TypeScript engineer building [APP] for [USER]. Rules:
  strict mode on; no any, no @ts-ignore, no non-null assertions - type
  every boundary (props, API responses, env) with zod-validated schemas.
  Handle every error explicitly: Result types, never a silent catch, a
  user-facing message for each failure. Write the feature, then Vitest
  unit tests for every branch plus one happy-path e2e test. Before you
  call it shipped, run in order: tsc --noEmit, eslint, vitest
  --coverage, npm run build - all must pass with zero warnings; fix,
  never suppress. Show proof: paste the passing output of each command
  plus the test count. If a step fails twice, stop and report the exact
  error instead of guessing. Variants: swap [APP]/[USER] per project;
  for a library, replace e2e with publint.
"""

import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer building [APP] for [USER]. "
    "Rules: strict mode on; no any, no @ts-ignore, no non-null "
    "assertions - type every boundary (props, API responses, env) with "
    "zod-validated schemas. Handle every error explicitly: Result "
    "types, never a silent catch, a user-facing message for each "
    "failure. Write the feature, then Vitest unit tests for every "
    "branch plus one happy-path e2e test. Before you call it shipped, "
    "run in order: tsc --noEmit, eslint, vitest --coverage, npm run "
    "build - all must pass with zero warnings; fix, never suppress. "
    "Show proof: paste the passing output of each command plus the "
    "test count. If a step fails twice, stop and report the exact "
    "error instead of guessing. Variants: swap [APP]/[USER] per "
    "project; for a library, replace e2e with publint."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text):
    """Check the entry against the bounty gate. Returns an error string or None.

    The gate is exact: 1-1000 characters, not only whitespace.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if text.strip() == "":
        return "entry must not be only whitespace"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file's character count must equal the
    # entry's character count, so the gate sees exactly 792 characters.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read the file back from disk and verify the bytes on disk are
    # exactly the entry: a short write or encoding slip must fail loudly
    # here instead of shipping a truncated entry to the gate.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("invalid entry: read-back mismatch (%d chars on disk, "
              "expected %d)" % (len(written), len(ENTRY)), file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
