[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/inifikry/one-shot-ts-prompt-makefun/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/inifikry/one-shot-ts-prompt-makefun/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A small program that writes a reusable prompt formula to `/output/entry.txt`.

The formula is the text a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in a single pass. It sets the agent's
role, spells out concrete non-negotiable constraints (strict typing with
no escape hatches, explicit error handling, tests, a clean build and lint
gate), gives a build order and a verification loop with the proof the
agent must show before calling the app shipped, and stays reusable across
projects through `{APP}`, `{ONE_LINE_GOAL}` and `{STACK}` placeholders.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (UTF-8, 1-1000 characters, deterministic).

## License

MIT. See [LICENSE](LICENSE).
