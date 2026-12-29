# T0Mua · v1.0.1 · Local Offline Developer Assistant Edition Showcase

[![skills.sh](https://skills.sh/b/Songsong13667288759/t0mua)](https://skills.sh/Songsong13667288759/t0mua)

> **Status: public source repository; skills.sh repository page exists (1 skill, 0 aggregated installs), no directory ranking and no platform approval.**
> License: MIT, selected by the owner on 2026-12-30. The verified v1.0.1 Agent Skill layout is published here for source distribution. One genuine local install was performed by the owner on 2026-12-30 via the open skills CLI; no directory web form, curated-list PR, marketplace submission, or install-count claim has been made.

T0Mua is a local offline functional plugin that lets a developer verify and preview two self-contained, byte-frozen product HTML pages through a standard open Agent Skill (`SKILL.md`). It is designed for zero external network, zero credentials, no MCP server, no hosted endpoint, and no payment intermediation.

## Install

```bash
npx skills add Songsong13667288759/t0mua
```

Installation is performed by the end user through the open skills CLI. One genuine install was performed by the owner on 2026-12-30 with telemetry enabled and no CI flag; platform-aggregated install count and search ranking remain at 0 and are not claimed.

## Layout

```
skills/t0mua-frontier-edition/SKILL.md
skills/t0mua-frontier-edition/version.json
skills/t0mua-frontier-edition/scripts/{verify_editions.py,serve_editions.py}
skills/t0mua-frontier-edition/templates/{frontier-global-edition.html,guofeng-edition.html}
skills/t0mua-frontier-edition/references/{honesty-boundary.md,release-facts.md}
```

## Verify locally

```bash
cd skills/t0mua-frontier-edition
python3 scripts/verify_editions.py --json
python3 scripts/serve_editions.py --check
```

## Honesty boundary

- Local offline only; two read-only Python 3 standard-library scripts; loopback `127.0.0.1` preview; zero external network requests.
- No connectors, MCP server, standalone CLI tool, authorization form, or credentials.
- Does not intermediate user payments. No approval, listing, settlement, certification, or security audit is claimed.
- "Helping developers ship their works worldwide" is a product positioning line, not a statement of completed publication.
- `100/100 · A+` (if mentioned) is a local engineering self-check for rev84 only and must not be conflated with AllWays 8.6.4 `200/200 A+`.

## License and remaining owner decisions

1. MIT (`LICENSE`, owner-selected 2026-12-30). Note: ClawHub requires MIT-0 and is therefore not used under this license.
2. Directory submissions (web forms / curated lists) and any install event remain owner decisions; no submission is made by this repository alone.
