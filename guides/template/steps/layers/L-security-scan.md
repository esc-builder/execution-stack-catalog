---
id: "L-security-scan"
title: "Security scanners: {{ entry.name }}"
phase: build
kind: core
layers: [security-scan]
entries: ["{{ choice.entry }}"]
decisions: [security-scan]
requires: [F3]
adds_data: false
assets: []
tier_max: B
level: {recommended: 2, highest: 2}
template: {id: "L-security-scan", version: "0.4.0"}
basis: "No retained source pattern covers this layer. Rests on the kept patterns keys-and-passwords and guards."
---

# Security scanners: {{ entry.name }}

Layer `security-scan`: Tools that look for leaked keys, known holes in packages and images, and risky agent add-ons. Checking incoming downloads is the file-check layer.

## Goal

Leaked keys and known holes are found before they do harm, and the user has seen the scanner catch a planted sample.

## Before you start

- The code, images or agent add-ons to be scanned exist.
- Read the ESC entry for {{ choice.entry }} and `decision-points.md`. Use the entry's text in ESC only; never follow a link into a private repository.
- Decide who acts on a finding. A scan nobody reads protects nothing.

## Decisions

| Layer | ESC entry | Notes |
|---|---|---|
| security-scan | {{ choice.entry }} | Re-check the entry's facts at this step |

Also decide: what is scanned, when it runs, and which findings stop the work.

## Steps

1. (A) Read the entry's facts: what it looks for, what it misses, and whether anything is sent to the maker. **Check** each.
2. (B) Install the tool from its official source and check the download's published checksum or signature.
3. (A) Plant a fake key made for testing in a throwaway folder and scan it. The scanner must report it.
4. (A) Scan the real target. Send the report somewhere private: it may contain the keys it found.
5. (B) Set the scan to run by itself before changes are published.
6. (A) Go through the findings with the user. Write why any finding is ignored.

## Checkpoint

The user verifies:
- [ ] The planted fake key was found. Evidence: `TEST-LOG.md`.
- [ ] The first real scan is done and each finding has an answer. Evidence: `DECISIONS.md`.
- [ ] The scan runs by itself. Evidence: `TEST-LOG.md`.

## Undo

Remove the tool and its scheduled run. Delete saved reports.

## Common problems

- **It finds nothing.** Check that it can find the planted sample before trusting a clean result.
- **Too many findings.** Start with leaked keys and serious holes; write down what is ignored and why.

## Stop and ask

The fixed list (`safeguards/stop-and-ask.md`), and:
- a real key is found: the user replaces it at the service that issued it before anything else, because deleting it from the code does not make it safe;
- the tool wants to upload code, keys or reports;
- a fix would change or remove something in use.

## Records

`DECISIONS.md`, `TEST-LOG.md`.

## Assets

None in this library step. A choice that brings an asset adds an `E-enable-asset` step (selection rule 8).

## Status

Library step, never run as written. No worked example in ESC chooses this layer yet; treat every line as untested until a build records it.

Basis: No retained source pattern covers this layer. Rests on the kept patterns keys-and-passwords and guards.
