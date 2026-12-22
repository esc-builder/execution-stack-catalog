# Freshness check

Once a month a GitHub Actions run looks for entries that went stale and writes one report. It changes no entry.

- **Finds:** GitHub projects that were archived, moved or removed; pages that no longer open.
- **Counts only:** versions that differ from the latest release, and pages it could not judge.
- **Does not see:** prices, closing notices, or a page that opens but now says something else. Those still need a person.

The checking is done by [hecat](https://github.com/nodiscc/hecat) (GPL-3.0). It is installed for each run at a fixed commit and is not copied here. `freshness.py` turns the JSON entries into the YAML that hecat reads, runs it, and writes the report. It also works around two faults of hecat 1.8.1: it stops at the first page whose answer breaks off, and it drops a whole group of projects when GitHub refuses to show one of them.

**Read a report:** Actions, "catalog freshness", newest run, Summary. A red run means there is something to look at, not that the catalog is broken.

**Run it by hand:** Actions, "catalog freshness", Run workflow.

**Silence a known case:** add a line to `known.json` with the reason.

**Stop it:** Actions, "catalog freshness", Disable workflow. GitHub also pauses scheduled runs by itself after 60 days without changes to the repository.

**Update hecat:** change the commit in `requirements.in`, then run `uv pip compile --generate-hashes --python-version 3.12 requirements.in -o requirements.txt`.
