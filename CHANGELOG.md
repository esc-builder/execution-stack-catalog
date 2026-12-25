# Changelog

## Catalog: document readers

- Add MinerU, Marker, PyMuPDF, OpenDataLoader PDF, OXR and img2table to source capture.
- Docling, MarkItDown, MinerU, Marker, PyMuPDF and img2table were tried on ten public documents without a graphics card. Their notes hold the counts: Docling leads on PDFs with real text and Office files, MinerU on old scans. OpenDataLoader PDF and OXR were not tried.

## Catalog: agents that analyse markets, and tests for skills

- Add clawock, TradeMonty Trading Agent for Hermes, OpenMobius-skill and Condor. BMad Method 7.3.0 now also carries the layers for skills and for evaluation, because its Toolsmith builds skills and its bmad-eval tests them.
- Facts come from the projects' own files at a fixed commit. None was installed or tested, and nothing here says that a trading agent makes money.

## Catalog: reading video transcripts

- Add yt-dlp, YouTube Transcript API, tube-bridge, yttranscript-mcp and Supadata to source capture. Three of them also offer tools over MCP, and two search local collections by meaning, so they carry those layers too.
- Facts come from the makers' own pages. This entry batch tested none of them. A software licence gives no rights to the videos.

## Catalog: hosting, remote jobs, backup and offline tools

- Add Litestream, Duplicati and Gickup (backup); Apache CouchDB, PowerSync, Electric and cr-sqlite (databases that can work apart and join again); SkyPilot and Nomad (running work on several machines); Buildkite and Conductor (jobs and workflows); netcup VPS and Contabo VPS (rented servers).
- Add a layer to five entries: `apps-script` (serverless), `gitlab-com-free` (workflow automation), `dockge` (hosting), `freestyle-vms` (hosting provider) and `kubernetes-agent-sandbox` (sandbox).
- Facts come from the makers' own pages. None was installed or tested.

## Catalog: ten desktop assistants

- Add Skyfall, Glidebridge, localdive, PROJECT OASIS, OpenSkydive (Mars-CRM-Agent), Open Source Skydive, OpenClicky, openSkydive (ThinkFlowLab), ShowMe and FriedLiver Code. Facts come from each project's own page and licence file at a fixed commit. None was installed or tested.

## Catalog: optional workspace visualization layer

- Add a visualization and layout layer distinct from authoritative task records, monitoring and computer control. Reclassify Cytoscape.js, Mermaid and NetworkX; add sourced diagram, layout, 3D and XR entries. Include the matching guide step and order, not a claim that any of these tools has been installed or tested.

## Checks: a monthly freshness report

- New `tools/freshness/` and the workflow `catalog freshness`. Once a month they run [hecat](https://github.com/nodiscc/hecat) on the catalog and report projects that were archived, moved or removed, and pages that no longer open. The report changes no entry. In a trial with four planted cases it named all four and raised no false alarm. The first real run missed 75 projects, because a few organizations refuse requests from GitHub's shared machines; those are now asked for one by one.

## Catalog: seven links that no longer opened

- `amica`, `flowise`, `guardrails-ai`, `ui-tars-desktop` and `vibekit` now link to the repository, because the maker's own site did not open on 2026-12-22. `vibekit` also links its documentation, which still opens. `cleanuparr` links the new address of its documentation page. `iex-cloud`, a closed service, keeps its old link as a record and says that it no longer opens.

## Viewer: plain words for how well an entry was checked

- Each catalog card now says Checked, Short look or Lead instead of the internal evidence grade, and a new filter narrows the list to one of them. The page explains each word and says that none of the tools was tried. The words come from the grade each entry already stores; no entry, format or exported file changed.

## Catalog: two layers approved

- The layers `evaluation` and `security-scan`, added on 2026-12-22 as proposals, are approved and stay. Their guide steps are still untested.

## Catalog: corrections to the task layer, status words and mixed-up tools

- The task layer (`task-graph`) is for tools where one task can block another. All 65 entries with it were checked again. 29 more now cite the maker's page for it. 15 lost the tag because the pages read show no such link: `weft`, `trello`, `google-sheets`, `dolt`, `cloudflare-d1`, `json-logic-js`, `strictdoc`, `doorstop`, `trellis`, `multica`, `nimbalyst`, `plane-mcp`, `squawkbox`, `rdflib` and `apache-jena`.
- `donetick` is withdrawn. It was added on 2026-12-22 under that layer only, and its pages show no such link. Nine older entries have the same problem and no other layer: `taiga`, `git-bug` and `tasklease`, and the code libraries `pyshacl`, `mermaid`, `cytoscape-js`, `dagrejs-graphlib`, `graphology` and `networkx`. They stay, with a note.
- Correction: the entry below for 241 tools said every layer had a phrase from the maker's page. For six task tools it did not.
- Two new status words: `archived` (the public repository is read-only, which is not the same as a stopped product) and `gone` (the address no longer opens). 11 entries move from `dormant` to `archived`; `cloudquant-backtrader-mcp` and `maax6-media-stack` move to `gone`. `dormant` now only means no change for over 18 months.
- `cronicle` records the end of version 1 on 2026-12-31. `notion-mcp` and `docker-mcp-toolkit` say more in their status text.
- Ten tools were wrongly treated as part of another entry and now have their own: `foreman-steamfield`, `nod-n8n`, `google-workspace-mcp-community`, `vercel-agent-skills`, `libsql`, `claude-code-hooks-karanb192`, `openmemory`, `cloudflare-mcp-servers`, `alertmanager` and `rivet`. None is installed, tested or recommended.
- `foreman-thruwire` no longer says real use is free. `mistral-api` has a current source for its plan limits. `strands-agents` shows the version of its Python package.

## Catalog: twelve more tools for testing, scanning and skills

- 12 new fact-only entries found when every project named in earlier notes was checked one by one: `strix`, `shannon`, `docker-bench-security`, `longmemeval`, `windows-agent-arena`, `langchain`, `wsl`, `restic-exporter`, `sentry-skills`, `claude-for-legal`, `trailofbits-claude-code-config` and `context-harness-parallax`. Each has a phrase from the maker's page. None is installed, tested or recommended.
- `strix` and `shannon` run real attacks. Their entries say to use them only on systems you own.

## Catalog: tools named without a link, and Chroma Cloud

- 44 new fact-only entries for tools that earlier notes named without a web address: self-hosted apps, speech tools, hosted sandboxes, scanners and more. Same rule as before: a phrase from the maker's page for each layer. None is installed, tested or recommended.
- `chroma` no longer offers Chroma Cloud. The maker closed the hosted service; reads stop on 2026-12-22. The open-source database is unchanged.
- The task tools added this week were checked again for a link that says one task blocks another. `jotty` and `5dive` lose that layer. `donetick`, `super-productivity`, `weft` and `orbit-noveum` keep it with a warning. `taskwarrior`, `kanboard` and `ccpm` have a source for it. Older entries with this layer were not rechecked.

## Catalog: tools found in earlier research

- 241 new fact-only entries for tools that earlier research named but the catalog lacked: chat apps, coding agents, agent frameworks, notes, memory, MCP gateways and servers, self-hosting platforms, backup, sandboxes, desktop control, evaluation, scanners and hosted services.
- Each one has a phrase from the maker's own page for every layer it is tagged with. A layer with no such phrase was left out. Licences were read from the licence file, except two that say so.
- Project activity comes from the date of the last change, and archived projects say so. Prices were not checked unless the entry gives one. None is installed, tested or recommended.

## Catalog: status corrections, and two layers for testing and scanning

- New optional layers `evaluation` (testing prompts, agents and models) and `security-scan` (leaked keys, known holes, risky add-ons), each with a guide step. PROPOSED, not approved. Both guide steps are untested.
- `langfuse`, `langsmith`, `arize-phoenix` and `mlflow` also get `evaluation`; `gitleaks` also gets `security-scan`; `arcade` also gets `credentials`. Each has an official page.
- Every GitHub address in the catalog was checked on 2026-12-22. `docker-mcp-gateway` and `openadapt-flow` are now marked dormant because their repositories are archived; `docker-mcp-toolkit` and `polymarket` note the same about theirs. `maax6-media-stack` and `cloudquant-backtrader-mcp` are marked dormant because their repositories are no longer public. Six links now point to the new address of a moved repository.

## Catalog: more tool gateways, and Docker Pass

- Five new fact-only entries: `kong-ai-gateway`, `azure-ai-gateway`, `azure-api-management`, `stacklok-connector-gateway` and `docker-pass`. None is installed, tested or recommended.
- `litellm` also gets the `skills-mcp` layer, `portkey` gets `skills-mcp` and `credentials`, and `docker-sandboxes` gets `credentials`, each with an official page.

## Catalog: credential brokers for agents

- Five new fact-only entries for tools that keep an API key away from the agent that uses it: `aegis-credential-proxy`, `agentcordon`, `keys-on-the-wire`, `tremelay` and `agent-iap`. All are young. None is installed, tested or recommended.
- One more, `agentvalet`: the client side is open source, but the vault, rules and audit store run at the maker.
- `cloudflare-mcp-portals` and `composio` also get the `credentials` layer, each with an official page. The portals entry now says that a portal needs an active domain on Cloudflare.
- `infisical` notes its Agent Vault feature and the status of the older open-source repository.

## Catalog: desktop and browser control

- New optional layer `computer-control` for tools that let an assistant see and operate apps on a computer or pages in a browser, with its guide step.
- 44 new fact-only entries: desktop control tools, browser tools, desktop assistants, local speech recognition, containers for agents and one sign-in service. Sources were read as excerpts on 2026-12-18. None is installed, tested or recommended.
- `openclaw`, `hermes-agent`, `goose` and `e2b` also get the new layer, each with an official page. No other fact in them was changed.

## New home and project page

- The project now lives at `esc-builder/execution-stack-catalog`. Old repository links redirect; the old site address does not.
- New README, contributing guide, security policy, and issue and pull request forms.

## Templates: self-run trading research

- `guides/examples/self-run-trading-research/` appears in the Templates tab: a planning-only stack for running your own data, rules, backtests and screen. Most layers are left open, and its guide compares it with the TradingView-only `manual-trading-research`. It has never been built.

## Torrent template: skipped file endings

- The torrent setup files (v0.3) tell qBittorrent not to download shortcuts, scripts and screensavers. The guide lists the endings, how to change them, and why installers, `.js` and `.com` are left out. Tested with client 4.6.3 in a sandbox; 5.3.1 was not run.

## Catalog: Cleanuparr

- New fact-only entry `cleanuparr`: a queue cleaner for Sonarr, Radarr and similar apps, with its version floor and 2026 security history. It is not part of the torrent template, which does not use those apps.

## Torrent template: built-in search

- The torrent guide explains qBittorrent's own search: which search to use, how to turn it on, common fixes, and why each plugin script should be read first. The `qbittorrent` entry records the same facts and sources. The setup files are unchanged.

## Catalog: messaging apps and agent triggers

- Nine new fact-only entries: `slack`, `discord`, `telegram-bot-api`, `mattermost`, `zulip`, `matrix-messaging`, `paperclip`, `chatgpt-mcp-events` and `chatgpt-workspace-agent-trigger`. Sources were read as excerpts on 2026-12-15. None is installed, tested or recommended; a delivered message is not proof that an agent started or finished work.

## Templates: two planning-only stacks

- `guides/examples/openclaw-self-hosted/` and `guides/examples/research-evidence-store/` appear in the Templates tab. Both are lists of choices that have never been built; each card says so.

## Viewer: data, rights and area facts

- Cards, the Builder and Readiness now say which pieces hold your data and need a backup; "not recorded" is shown as such.
- Cards also show whether a trial needs a payment card, what you may do with a source, the replacement for a renamed entry, Python versions and cross-checks. Sources marked blocked carry a warning.
- Layers are grouped into areas, with what each area needs and the order data moves through it. Exports and drafts are unchanged.

## Viewer: Templates tab

- New **Templates** tab lists the ready-made stacks in `guides/examples/` and loads one into the Builder. `guides/examples/index.json` is the list, including what was and was not tested.
- The stack-spec inspector now opens format 0.4, and entry cards show `runs_inside`, `depends_on`, `part_of` and lifecycle.

## Example: torrent setup files

- `guides/examples/torrent-retrieval/setup/`: container files, a home-network guard, a check-and-release script and an optional VPN overlay. Never started on a real computer; sandbox test results and unrun tests are listed. `quarantine-check-release` and `block-home-network-from-app` are now `prototyped` on that evidence.

## Example: torrent retrieval build template

- New illustrative example `guides/examples/torrent-retrieval/` (stack spec and plain-language guide): isolated downloads, an offline file check, an optional VPN and the choices a user can change. It is not a tested installation; its known gaps and unrun acceptance tests are listed. The guide tests accept it as the second approved example.

## Torrent and VPN layers, entries

- Seven new layers: `vpn-service`, `vpn-gateway`, `file-check` and `torrent` with `torrent-client`, `torrent-search` and `torrent-seedbox`. Each has a library guide step. A `torrent` domain links search, client and file check.
- 37 new fact-only entries: torrent clients and their engine, search tools, VPN gateways, commercial VPN services, seedbox providers, ready-made stacks, the ClamAV scanner and four design patterns. Prices and plan rules carry a 30-day recheck window.
- `docker-engine`: version floor for Docker Desktop on Windows (4.98.0, with WSL 3.0.3).
- The default layer order in the selection rules now places the new layers. Nothing here is installed or recommended.

## Catalog: Sysmon version update

- `windows-sysmon`: latest standalone release is now v15.31 (2026-12-15); dated recheck of the vendor page added. Earlier v15.3 source kept.

## Catalog: Windows endpoint and agent monitoring entries

- New fact-only `monitoring` entries for watching a Windows workstation and the AI agents that run on it: `windows-sysmon`, `opentelemetry-collector-contrib`, `grafana-alloy`, `telegraf`, `fluent-bit`, `windows-exporter`, `osquery`, `wazuh`, `velociraptor`, `meshcentral` and `codex-opentelemetry`. Each carries licence, latest release as of 2026-12-14, official sources with access times and markers, privacy notes and falsifiers. No grade or selection; the four collectors are recorded as overlapping alternatives, not layers to stack. `meshcentral` is remote management and is marked as a separate authority path, not read-only monitoring.
- `claude-code-opentelemetry`: dated recheck of the tool-content and raw API body flags (both off by default) and an overlap with `codex-opentelemetry`.
- Nothing here is installed, tested or recommended; Windows-native sources (security auditing, performance counters, Defender status, ETW, event forwarding, application control) stay as research leads until their edition and policy facts are sourced.

## Viewer: Architecture and Readiness views

- The stack builder gains two read-only tabs over the last prepared snapshot: Architecture (layers, entries, pieces and modes, shared copies, recorded relations and build order) and Readiness (failing, warning and unknown checks, open decisions, gaps, entries that can act on accounts). Builder stays the default and the only place that changes choices or downloads; exported files are unchanged.

## Viewer: approval tier for entries that can act on accounts

- The stack builder now blocks preparation when an entry that can act on accounts has approval tier A or B, the same rule `checks/esc_check.py` applies. C or blank is accepted; the page never sets a tier itself.

## Guide template and catalog formats 0.4

- Source capture and operation-specific rights, component hosts, runtime range checks, trading flow and admission gates, M0 move readiness, evidence-linked tracking and contract examples. The template is 0.4.0; no real build or runtime guard activation is claimed.

## Assets: family security pack (metadata only)

- `claude-code-control-level-profiles`: known gaps now reflect the source's subagent deny at levels 1 to 3 and its second-layer deny rules for secret-file variants and protected paths.
- `claude-code-family-core-guard` re-checked after its source closed the cheap bypasses: known gaps now list what is still allowed and what was closed; verification stays failed because forms a word-level parser cannot see still pass.
- New records `claude-code-family-core-guard` (verification failed: a synthetic bypass table run against a copy of the hook allowed many plain bypass forms, listed in known_gaps; kept separate from `claude-code-bash-guard`, whose launcher and variable handling differ), `claude-code-core-skills` (five skills as parts) and `claude-code-reviewer-agent`. All three: source null, gate user-yes-after-outside-review. The pack declares delegated reviewers unsupported and names an owner-held pin outside the guarded checkout as its trust root.
- `claude-code-control-level-profiles`: level 3 and up auto-allow sandboxed commands; known gaps now name the rules the shared deny list does not carry; a test for the subagent deny is added.
- `checks/test_asset_checks.py` lists the new records.

## Acceptance examples

- `checks/acceptance/`: two stack specs drawn from real stacks (options-focused trading research, evidence-first research), checked in the guide tests. Their README lists what the formats could not say and what is now closed (feed facts, acting on accounts, asset classes) or still open, with reasons.

## Guide template 0.3.0

- Safeguards: `AGENTS.md.jinja` now opens its rules with the shared seed block (R-SEED-01 to R-SEED-10, seed v0.1), copied word for word, followed by the build rules. R-ESC-11 is retired because it was the same rule as R-SEED-04; its ID is not reused. New `safeguards/rule-map.md` maps every build rule to the seed and is copied to `guide/safeguards/`. Builds gain four rules: read back every write (R-SEED-03), archive instead of delete (R-SEED-06), say which rules are enforced (R-SEED-09) and roles instead of names (R-SEED-10).
- `checks/guide_checks.py` stops when the rules file and the rule map disagree.
- Steps: optional `Example:`, `Expect:` and `Gate:` sub-lines under a numbered line, and a tier A **Floor check** line that reads entry version floors (`step-format.md` section 2a); `checks/guide_checks.py` checks where they sit and how they are marked. `L-credentials` opens with a floor check. `S-backup-restore-drill` notes each snapshot's ID and restores by that ID, never by "latest", with gate lines on the first backup and on the restore.
- Trading steps: every `L-trading*` step's Stop and ask names trading Tier C (orders on any account including paper, going live without a dated decision, publishing strategy files or results). Selection rule 3 makes lines that act on an entry that can act on accounts Tier C; decision points show the trading safety facts.

## Asset format 0.2

- Optional `parts` (core, add-on or variant), `module` block (applies_when, undo, must_refuse, conflicts), `source.version`, and kinds `module` and `generator`. `checks/asset_checks.py` checks the version, part ids, part roles, paths and module rules. New metadata-only record `claude-code-control-level-profiles` (levels 1 to 4 as variants of one settings asset; verdict rework: the presets do not yet say which rules they enforce). Its source has since fixed level 4, which now leaves the mode to user settings or `--permission-mode auto` because project settings ignore auto.

## Stack spec format 0.3

- Optional `asset_classes` and the `asset-classes-covered` check, which `checks/esc_check.py` recomputes from the chosen trading entries. The viewer's spec inspector reads 0.3 files; the stack builder still writes 0.2.

## Entry format 0.3

- Optional `asset_classes` and market-data `feed` facts (granularity, history, live, delivery, stated cost and terms, adjusted, point-in-time, delisted, option history). Harvested from the Trading Stack registry (checked 26 Oct 2026; not re-verified): asset classes for 78 entries, feed facts for 47. The viewer shows them. The schema-subset checker now enforces `uniqueItems`.
- Optional trading safety facts `acts_on_accounts`, `deterministic` and `llm_role`. `checks/esc_check.py` stops a stack spec that gives a choice that can act on accounts an `approval_tier` lower than C. Harvested for 123 entries from the Trading Stack registry (checked 26 Oct 2026; not re-verified): 20 can act on accounts, 76 cannot, 27 unknown. The viewer shows them on entry cards.
- Optional `floors`: minimum version, reason, how to check it and one official source. Needs `format_version: "0.3"`; 0.1 and 0.2 files stay valid. `checks/esc_check.py` checks the piece, duplicates and that the source is official. The viewer shows floors on entry cards. First use: `gitleaks` (8.19.0).

## Guide template 0.2.5

- Distinguish dated catalog versions, evidence-backed asset minimums, actual artifact pins and supported host releases.
- Clarify supported-LTS selection and equivalent rehearsal without changing installation approval, safeguards, schemas or checker code.
- Update template release stamps; unchanged safeguard files retain their previous stamps. No end-to-end build is claimed.
