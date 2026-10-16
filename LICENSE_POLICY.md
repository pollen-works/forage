# Pollen Forage — License Policy

This document defines how Pollen tracks, classifies, and decides on upstream
open source projects. The key words "MUST", "MUST NOT", "SHOULD", "SHOULD
NOT", and "MAY" in this document are to be interpreted as described in
[RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).

## 1. Scope

This policy applies to every entry registered in `upstreams.yaml`. It does
not replace, and MUST NOT be used as a substitute for, each product
repository's own dependency manifest and Dependabot/Renovate configuration.
Routine third-party libraries are out of scope for Forage; Forage tracks
**strategic** upstreams only (see "Kind" below).

## 2. Kind of tracking

Every upstream entry MUST declare a `kind`:

- **`reference`** — The upstream is tracked for its ideas, architecture, or
  design decisions. No code from the upstream is copied, vendored, or used
  as a runtime or build dependency.
- **`dependency`** — The upstream is a strategic dependency actually used by
  a Pollen product (e.g. an MQTT broker, a database engine). Routine
  libraries (HTTP clients, test frameworks, etc.) belong to each
  repository's own Dependabot configuration, not here.
- **`code-source`** — The upstream's code is intended to be copied, adapted,
  or maintained as a fork inside a Pollen repository.

## 3. License fields

Each entry MUST record the license in two separate fields so that a claim
and its verification are never conflated:

- `license.declared` — the SPDX identifier the upstream project itself
  states (e.g. in its README, package metadata, or GitHub's license
  detector).
- `license.verified` — the SPDX identifier actually confirmed by inspecting
  the upstream's `LICENSE`/`LICENSE.md` file (or equivalent), or `null` if
  this has not been done yet.
- `license.verified_at` — the date `license.verified` was last confirmed, or
  `null`.
- `license.notes` — caveats, such as subdirectories under a different
  license, ambiguity about which repository is canonical, or how
  verification was performed.

An entry MUST NOT have `license.verified` populated unless a human or AI
reviewer actually read the license text. Declared values MUST NOT be copied
into `verified` without that check.

## 4. License tiers

### 4.1 Software/code licenses

| Tier | Licenses |
|---|---|
| `allowed` | MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, Zlib |
| `careful` | MPL-2.0, LGPL-2.1, LGPL-3.0, EPL-2.0 |
| `banned` | GPL (any version), AGPL (any version), SSPL, BUSL, Elastic License, Commons Clause, "fair-code" licenses (e.g. the Sustainable Use License used by n8n), and **no license at all** (absence of a license means all rights reserved) |

### 4.2 Documentation and specification licenses

Some upstreams are not software but documents (standards, specifications,
conventions). Software license tiers do not apply to prose, so a separate
table governs them:

| Tier | Licenses |
|---|---|
| `allowed` | CC-BY-4.0, CC0-1.0 |
| `careful` | CC-BY-SA-4.0 |
| `banned` (for copying or adapting text) | CC-BY-NC-* (any NonCommercial variant), CC-BY-ND-* (any NoDerivatives variant) |

This table applies when the upstream's licensed material is itself
documentation or a specification (e.g. a convention repository whose
`LICENSE.md` covers the written text). It does not apply to source code
inside the same repository, which MUST be evaluated against the table in
§4.1 if it is tracked as `dependency` or `code-source`.

### 4.3 Unknown tier

`tier: unknown` MUST be used whenever:

- the license has not yet been verified (per §3), or
- the verified (or, absent that, declared) license does not appear in
  either table above.

A reviewer MUST NOT invent or guess a tier for a license that is not listed.

## 5. Status

Every entry MUST declare a `status`:

- `approved` — a human reviewer has explicitly signed off.
- `pending` — registered, but not yet reviewed/approved by a human.
- `blocked` — reviewed and rejected.

## 6. Decisions on upstream updates

When a new version of a tracked upstream is reviewed, the decision MUST be
one of: `adopt`, `adapt`, `ignore`, `investigate`. See
`decisions/_template.md`.

## 7. Policy rules

The validator (`scripts/validate_upstreams.py`) MUST enforce all of the
following rules. Error messages MUST identify both the offending project
and the rule number.

1. A project with `tier: banned` MUST have `kind: reference`. Banned
   licenses MUST NOT be used as a dependency or as a source of code.
2. A project with `kind: code-source` MUST have `tier: allowed`.
3. A project with `kind: dependency` MUST have `tier` equal to `allowed` or
   `careful`. If `tier: careful`, the entry MUST have `status: approved`
   and a non-empty justification in `license.notes`.
4. A project MUST NOT have `status: approved` while `license.verified` is
   `null`. Nothing may be approved on the strength of an unverified claim.
5. A project whose `targets` includes `pollen-collector` (firmware
   distributed together with the hardware) MUST be either `kind:
   dependency` or `kind: code-source` with `tier: allowed`. Code that ships
   on-device carries the least tolerance for license risk.
6. Every value in `targets` MUST be one of the known Pollen repositories.
   This list is defined in exactly one place in the validator so it never
   drifts out of sync.
7. `tier` MUST be coherent with `license.verified` (or, if not yet
   verified, with `license.declared`) according to the tables in §4. A
   license that does not appear in either table MUST be `unknown`
   (§4.3), never guessed into an adjacent tier.

## 8. AI analyzes, a human decides

An AI assistant MAY research a license, propose a tier, and draft a
registry entry. **No license tier is finalized, no entry's `status` is set
to `approved`, and no upstream code is copied or adapted into a Pollen
repository without explicit human review and sign-off.** AI-proposed values
MUST remain `status: pending` until a named human reviewer approves them in
`upstreams.yaml` and/or a decision record under `decisions/`.

## 9. Not legal advice

This policy is a conservative engineering practice adopted by Pollen to
reduce license risk. It is deliberately stricter than what the law may
strictly require in every case. It is **not legal advice**. Any
non-obvious licensing question (dual licensing, patent grants, license
compatibility in a specific jurisdiction, etc.) SHOULD be escalated to
actual legal counsel before a final decision is made.
