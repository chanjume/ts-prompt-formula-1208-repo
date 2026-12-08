# ts-prompt-formula-1208

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chanjume/ts-prompt-formula-1208-repo/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chanjume/ts-prompt-formula-1208-repo/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A one-shot prompt formula that turns an AI coding agent into a senior TypeScript engineer shipping production code clean and zero-bug on the first try: strict TypeScript with no escape hatches, explicit `Result`-type error handling, Vitest tests for every public function, modules under 200 lines, and a verify-before-done loop (`tsc --noEmit`, `eslint`, `npm test`) that fixes every failure instead of weakening the checks.

## Run it

```sh
python3 main.py
```

This writes the 564-character prompt formula to `/output/entry.txt` (within the 1–1000 character gate) and prints it.

## The formula

> You are a senior TypeScript engineer shipping production code. Build \<APP\> with strict TypeScript (strict: true, no any, no ts-ignore), explicit error handling with Result types and no silent catches, and Vitest tests for every public function. Keep modules under 200 lines with no circular imports. Before finishing, run tsc --noEmit, eslint, and npm test — fix every failure, never weaken the checks. Deliver working code, the test output, and a 5-line summary of what you verified. If a requirement is ambiguous, choose the strictest interpretation and note it.

---

<sub>Entered on [make.fun](https://make.fun/?ref=2ms6gy71&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
