# Private target viewer and optional Windows tray

Build an operator-supplied stack and requirements into a separate local viewer. The repository does not provide a real deployment target, credentials, or an installation receipt.

- Supply the ordinary static catalog build and a separate target directory, each with SHA256SUMS. The target has stack-spec.json, stack-spec.md, target-requirements.json and PRIVATE-BUILDER-HANDOFF.md. Its catalog_ref must match the static catalog cut.
- Requirements JSON contains baseline (status string) and groups (id, title, requirements). Each requirement has id, title, kind, outcome, acceptance, source, sourceRevision and optional sourceBlob, baseline and note. Group and requirement IDs form stable receipt keys.
- Run `python private-target/build.py BASE TARGET OUTPUT`, choosing a new output directory outside the repository. The existing Builder historical-spec inspector opens the exact uploaded stack read-only; choices are not imported into the editable draft. Open the resulting index.html locally or use `python private-target/serve.py OUTPUT`.
- On Windows use `--tray` to register an isolated native tray. Closing ESC closes only its owned browser process tree. No autostart.
- Optionally pass `--hangtime-control PATH --hangtime-sha256 HASH --hangtime-python PYTHON`, selecting the installed program and its independently verified hash. The protected local viewer reads filtered status only. The native owner menu may request Show or explicitly labeled global Hangtime stop. Neither is a scoped target lifecycle operation. HTTP mutations are rejected.
- Source receipts are hash-bound and displayed as reported evidence only; unknown installation and readiness stay unknown. Target-specific runtime observation adapters are not included.
- Keep all real target inputs, outputs, paths, receipts and generated viewer files outside this repository.

Tests: `python checks/test_generic_private_build.py`, `python checks/test_hangtime_consumer.py`, `python checks/test_private_target_server.py`, `node checks/test_generic_private_target.js`.
