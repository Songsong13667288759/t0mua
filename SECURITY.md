# Security Policy

## Scope

T0Mua (`t0mua-frontier-edition`, display name `T0Mua`, version `1.0.1`, rev108)
is a developer-assistant skill and static edition-page distribution. Its
offline-first form ships no credentials, OAuth tokens, API keys or telemetry,
and makes no external network requests at rest.

Two delivery forms exist under the owner-confirmed dual-hosting direction:

1. **Official static site** (`https://t0mua-official-site.app.workbuddy.host/?sharecode=EZC3S54XJE`):
   sharecode-gated static pages and hash-manifested download assets; no account,
   no login, no server-side personal-data collection.
2. **Hosted MCP (target state)**: authorized by the owner on 2026-12-30 following
   the same pattern as the owner's AllWays project. The real hosted endpoint,
   appId and sharecode are `PENDING_OWNER_PROVISION`; no endpoint URL is
   fabricated in this repository. It must be provisioned by the owner and
   verified online (`/health`, `initialize`, `tools/list`) before being declared
   available. Until then, only the local offline form is operational.

## Security properties

| Property | Implementation |
|---|---|
| Least privilege | Local build and verification scripts read files inside the selected workspace only and write declared outputs. The bundled `scripts/serve_editions.py` serves only `/`, `/index.html` and two SHA-pinned whitelisted pages on `127.0.0.1`. |
| No credential handling | No API keys, OAuth tokens, headers or secrets in the package. The offline skill does not require authentication; the official static line uses a public sharecode gate only. |
| Data minimization | Does not collect or log conversation transcripts, assistant memory, unrelated personal files, or user profiles. |
| Deterministic verification | Deterministic ZIP (fixed timestamp / deflate / 0644 / UTF-8 flag) with top-level `SHA256SUMS`; the single current handoff bundle also carries a sub-directory `SHA256SUMS`. |
| Local admin isolation | Owner console state directory is `0700` with `0600` files, PBKDF2-HMAC-SHA256 passphrase auth, CSRF token and hash-chained audit log; no remote admin surface. |
| Truthful boundaries | `productionReadinessGate=blocked`, `publicLaunchAllowed=false`, `deployedGlobal=false`, `submittedGlobal=false`; approval receipts 0, payout receipts 0, signoff slots 0/11, 12 external PENDING open. |

## Optional local preview

`scripts/serve_editions.py` is a standard-library loopback-only preview server
(`127.0.0.1`, configurable port). It has no external network path, no directory
listing and no path traversal; `--check` verifies both pinned page digests
without starting a server.

## Reporting

Security issues should be reported through the marketplace publisher contact
channel associated with this listing. Do not include credentials or personal
data in reports.
