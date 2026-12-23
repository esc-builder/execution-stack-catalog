---
id: "L-workspace-visualization"
title: "Workspace visualization: {{ entry.name }}"
phase: build
kind: core
layers: [workspace-visualization]
entries: ["{{ choice.entry }}"]
decisions: [workspace-visualization]
requires: [F3]
adds_data: false
assets: []
tier_max: B
level: {recommended: 2, highest: 3}
template: {id: "L-workspace-visualization", version: "0.4.0"}
basis: "The layer separates display and layout from task records, monitoring and computer control."
---

# Workspace visualization: {{ entry.name }}

## Goal

Show the selected data in a diagram or scene; preserve the source record and a usable alternative view. A layout-only library is combined with a renderer where needed.

## Before you start

- F3 done. Read the ESC entry for {{ choice.entry }} and decision-points.md. Check the input contract and whether user data is stored.

## Decisions

| Layer | ESC entry | Notes |
|---|---|---|
| workspace-visualization | {{ choice.entry }} | Confirm source, rendering role, supported devices and access requirements |

## Steps

1. (A) Check the entry, licence and supported runtime. Identify the source of each displayed item and which components are needed.
2. (B) Set up the selected piece privately with synthetic data. Keep record authority separate from the display; a rendered edge does not establish a dependency.
3. (B) Check that the same input produces the expected nodes and links or scene objects. Test a stale, missing and denied input without exposing private data.
4. (B) Check navigation, keyboard access or an equivalent non-spatial view, and rendering responsiveness at the intended device and scale. If the piece saves user data, record that in the data map and verify export and restore.

## Checkpoint

The user verifies:
- [ ] Sample view matches its input; failures are visible. Evidence: TEST-LOG.md.
- [ ] Navigation, device responsiveness and alternative view checks passed or gaps recorded. Evidence: TEST-LOG.md.
- [ ] No display confers additional rights or replaces authoritative records; saved data, if any, has an export and restore check. Evidence: TEST-LOG.md.

## Undo

Remove the view or layout integration; retain the source records and any user-owned export.

## Common problems

- **A layout library has no rendering surface.** Record the needed renderer as a glue gap rather than claiming a complete view.

## Stop and ask

The fixed list (safeguards/stop-and-ask.md), and:
- a view needs access beyond the source contract or would start capturing private windows.

## Records

DECISIONS.md, TEST-LOG.md and DATA-MAP.md if data is held.

## Assets

None in this library step.

## Status

Library step, never run as written.
