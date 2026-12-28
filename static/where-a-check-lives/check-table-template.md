# Where a check lives — your stack

Five slots where a check can live around a coding agent, from the codebase that makes a mistake hard to write down to the person who makes the final call.

Fill in the tool you actually use in each slot, for one session and for a factory workflow (a workflow implemented as skills, jobs, or prompts). Leave a cell blank when no tool lives there yet. The blank cells are your gaps: places where no check lives.

| Slot | What fits here | What it buys | Session · your tool | Factory workflow · your tool | Status |
|---|---|---|---|---|---|
| 1 · Codebase | Good API design, architecture, refactoring, deep modules | Prevention — the wrong call is hard to write |  |  |  |
| 2 · Static analysis | Lints, types, compilers, tests, CI | Certainty, repeated fast and identically |  |  |  |
| 3 · Verification | Formal and empirical evidence | Proof that behavior matches intent |  |  |  |
| 4 · Prose | Rules, skills, AGENTS.md, stage prompts | The only slot for judgment and taste |  |  |  |
| 5 · Human review | A person reads, questions, approves, merges | Ownership and the final decision |  |  |  |

## Status

Write one of these in the Status column for each row:

- **covered** — a tool you can name lives in the slot, in both a session and a factory workflow
- **partial** — one side (session or factory) has a tool, the other is empty
- **gap** — neither side has a tool

## How to read a gap

A gap is useful evidence, not a failure. Start with the highest empty slot you can afford: a fix in the codebase or static analysis makes every lower check cheaper. A gap in Human review means the final decision has no named owner. A gap in Verification means a green suite is the only evidence.

Source and worked example: https://www.tacoda.dev/where-a-check-lives/
