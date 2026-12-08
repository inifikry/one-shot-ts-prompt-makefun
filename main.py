#!/usr/bin/env python3
"""Write a reusable one-shot TypeScript prompt formula to /output/entry.txt.

The formula is a paste-ready prompt a developer hands to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass. It sets
the role, names concrete non-negotiable constraints, gives a build order,
a verification gate, and the proof the agent must show before calling
the app shipped. Placeholders keep it reusable across projects.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build {APP}: {ONE_LINE_GOAL}. "
    "Stack: {STACK}.\n\n"
    "Constraints (non-negotiable): strict mode on; no `any`, no `as` casts, "
    "no `// @ts-ignore`, no non-null assertions; explicit types on every "
    "function and export; validate all external input at the boundary; "
    "handle every error path explicitly (no silent catch, no unhandled "
    "promise); no dead code, no TODOs.\n\n"
    "Build in order: 1) types and interfaces, 2) pure logic with unit "
    "tests, 3) wiring and UI, 4) end-to-end smoke test.\n\n"
    "Gate before done: run `npm ci`, `npm run build`, `npm run lint`, "
    "`npm test`. All must pass with zero errors and zero warnings. Fix the "
    "cause; never silence a check. After any fix, re-run the full gate "
    "from the start.\n\n"
    "Proof: paste the exact commands you ran and their final output, plus "
    "the test count. Only then call it shipped."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote /output/entry.txt ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
