# BOOT, ianrhett/nhrf-research

This file is static. It copies nothing: every row below is a link to the one
place that fact lives, so this file is always current. It changes only when a
source moves. One row per fact; if two rows ever disagree, the linked source
wins and this file is the bug.

## How you got here

1. A boot phrase (`boot so nhrf-research`, `boot fo nhrf-research`) resolves in the fleet
   index: [`BOOT-INDEX.md`](https://github.com/ianrhett/spaice/blob/main/BOOT-INDEX.md).
2. The index sends you to your role file in spaice `prompts/`. It sets who you
   are, how you think, and your boot steps, starting with the root layer
   [`prompts/OPERATING-STANDARDS.md`](https://github.com/ianrhett/spaice/blob/main/prompts/OPERATING-STANDARDS.md).
3. Your role file sends you here for this lane. Load the rows your role names
   below, nothing more. Boot is not free.

## Sources of truth for this lane

| Row | What | Single source |
|---|---|---|
| A | What this lane is, and its hazards | [`CLAUDE.md`](https://github.com/ianrhett/nhrf-research/blob/main/CLAUDE.md) |
| B | Direction and priorities | none yet. GAP: this lane has no standing STRATEGY issue; the SO opens one titled `STRATEGY (standing)` and this row is updated to point at it |
| C | Lane-specific SO notes | none yet (`SO.md` does not exist in this repo) |
| D | Lane-specific FO notes | none yet (`FO.md` does not exist in this repo) |
| E | Current state, in brief | none yet (`STATE.md` does not exist in this repo) |
| F | Work queue and execution record | [FLIGHT LOG #4](https://github.com/ianrhett/nhrf-research/issues/4), newest comments first |
| G | Work packages | [`dispatch/`](https://github.com/ianrhett/nhrf-research/tree/main/dispatch) |
| H | Work in review | [open pull requests](https://github.com/ianrhett/nhrf-research/pulls) |
| I | Decisions of record | none yet. The first decision of record creates `docs/adr/0001-<slug>.md` here and this row is updated; open questions carry the `decision` label: [decision issues](https://github.com/ianrhett/nhrf-research/issues?q=label%3Adecision) |
| J | Hosts, paths, ssh aliases for this lane | [`ATLAS.md`](https://github.com/ianrhett/spaice/blob/main/ATLAS.md), section `### https://github.com/ianrhett/nhrf-research` |
| K | Where every secret lives (names, never values) | [`docs/INFRASTRUCTURE.md`](https://github.com/ianrhett/spaice/blob/main/docs/INFRASTRUCTURE.md) |
| L | Orders from the Captain | [Captain's Orders, spaice #190](https://github.com/ianrhett/spaice/issues/190) |
| M | Gates waiting on the operator | [Operator gates, spaice #3](https://github.com/ianrhett/spaice/issues/3) |

## Load by role

| Role | Rows to load at boot | Read on demand |
|---|---|---|
| SO (Strategy Officer) | A, B, C, E, I, L | F, H, J |
| FO (Flight Officer) | A, D, E, F, G, H, J, L | B, I, K, M |
| XO (when working this lane) | B, E, F, H, M | everything else |
| CSO (when this lane is under discussion) | A, B, E, I | F |

## Writing back

- Handoffs post where your role file names them, in the handoff format of
  [`prompts/OPERATING-STANDARDS.md`](https://github.com/ianrhett/spaice/blob/main/prompts/OPERATING-STANDARDS.md)
  standard 24: decisions made, corrections received, findings, and
  improvement opportunities travel with every handoff.
- A decision made in a session becomes an ADR on row I before the handoff posts.
- If a row here is wrong or a source moved, fix this file in the same change.
