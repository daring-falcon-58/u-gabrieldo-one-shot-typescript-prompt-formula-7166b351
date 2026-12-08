#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula (the text a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in a single pass) to
/output/entry.txt. Deterministic: no network, no randomness, no clock.
"""
import hashlib
import os

ENTRY = """You are the senior TypeScript engineer on this sprint. Build [APP] on [STACK] in a single pass — no second attempt: [FEATURES].
SPEC — before code: write each feature's inputs, outputs, and error cases as TypeScript types.
BUILD — strict tsconfig (strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes); no any, as, @ts-ignore, !; errors as typed Result<T,E>; no empty catch; no unhandled promises; no dead code.
TEST — every public function: happy path, edge case, error path.
VERIFY — run tsc --noEmit, eslint --max-warnings 0, vitest run, npm run build. All four must exit 0. Fix failures, re-run until green.
SHIP — paste the four passing outputs as proof. Until the proof is pasted, the app is not shipped.
REUSE — [APP], [STACK], [FEATURES] are the only project-specific parts; add the CLI, API, or UI variant line (argv validation / request validation + typed error JSON / loading, error, empty states) as needed."""

# The formula is the entry: a trailing newline would change the text the
# judge reads, so the file holds exactly ENTRY, no more.
OUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate in the program itself: the sealed scorer
    # refuses entry.txt outside 1-1000 UTF-8 chars or whitespace-only, so a
    # future edit that breaks the gate must fail here, loudly, instead of
    # shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry out of gate: {len(ENTRY)} chars (need 1-1000)")
    if not ENTRY.strip():
        raise SystemExit("entry is whitespace-only")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    # Read back and verify: what the grader sees is byte-identical to ENTRY.
    with open(OUT_PATH, "rb") as f:
        assert f.read() == data, "entry.txt mismatch after write"
    print(f"wrote {OUT_PATH}: {len(ENTRY)} chars, {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
