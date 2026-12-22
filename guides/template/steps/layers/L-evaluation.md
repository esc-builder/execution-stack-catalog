---
id: "L-evaluation"
title: "Testing prompts, agents and models: {{ entry.name }}"
phase: build
kind: core
layers: [evaluation]
entries: ["{{ choice.entry }}"]
decisions: [evaluation]
requires: [F3]
adds_data: true
assets: []
tier_max: C
level: {recommended: 2, highest: 2}
template: {id: "L-evaluation", version: "0.4.0"}
basis: "No retained source pattern covers this layer. Rests on the kept patterns data-and-privacy and monitoring."
---

# Testing prompts, agents and models: {{ entry.name }}

Layer `evaluation`: Tools that run an assistant or model against test cases and score the results, so a change can be compared with what came before.

## Goal

A small set of real test cases runs on demand, and the user can see whether a change made the assistant better or worse.

## Before you start

- The assistant or prompt to be tested is running.
- Read the ESC entry for {{ choice.entry }} and `decision-points.md`. Use the entry's text in ESC only; never follow a link into a private repository.
- Collect five to ten real cases with the answer you wanted. Leave out private details.

## Decisions

| Layer | ESC entry | Notes |
|---|---|---|
| evaluation | {{ choice.entry }} | Re-check the entry's facts at this step |

Also decide: what counts as a pass, who or what does the scoring, the most a run may cost, and where results are kept.

## Steps

1. (A) Read the entry's facts: where cases and results are sent, whether scoring calls a paid model, and how to turn off usage reporting. **Check** each.
2. (A) Write the cases and the pass rule in a file the user can read.
3. (C) Install the tool. If scoring uses a paid model, the user sets a spending limit first.
4. (B) Write where cases and results are stored (`DATA-MAP.md`).
5. (A) Run the cases on the current setup and save the result as the baseline.
6. (A) Break one thing on purpose and run again. The score must drop.
7. (A) If a model does the scoring, have the user score the same cases by hand and compare.

## Checkpoint

The user verifies:
- [ ] The baseline result is saved. Evidence: `TEST-LOG.md`.
- [ ] The run with the deliberate fault scored worse. Evidence: `TEST-LOG.md`.
- [ ] The model's scores and the user's scores were compared, and the difference is written down. Evidence: `TEST-LOG.md`.

## Undo

Remove the tool, its stored cases and results, and any key made for it.

## Common problems

- **Every change looks better.** The cases may be too easy, or were used to write the prompt. Add cases that failed in real use.
- **Scores move between runs.** Run the same case several times before believing a small difference.

## Stop and ask

The fixed list (`safeguards/stop-and-ask.md`), and:
- a run would cost more than the limit the user set;
- a test case holds someone's private details;
- the test would send, buy, delete or change something real.

## Records

`DECISIONS.md`, `DATA-MAP.md`, `TEST-LOG.md`.

## Assets

None in this library step. A choice that brings an asset adds an `E-enable-asset` step (selection rule 8).

## Status

Library step, never run as written. No worked example in ESC chooses this layer yet; treat every line as untested until a build records it.

Basis: No retained source pattern covers this layer. Rests on the kept patterns data-and-privacy and monitoring.
