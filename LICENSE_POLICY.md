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

Each entry has exactly one `kind`. When the same upstream is genuinely
used two different ways by two different Pollen repositories (e.g. it
is a runtime `dependency` for one repository and only a design
`reference` for another), register it as **two separate `upstreams.yaml`
entries** — one per `kind`/`targets` pairing — rather than stretching one
entry's `kind` to cover a use it doesn't accurately describe. Both
entries may share the same license analysis and point to the same
decision record (see `decisions/mosquitto.md` for an example).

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
| `allowed` | MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, Zlib, `PostgreSQL` (the PostgreSQL License: OSI-approved — [opensource.org/license/postgresql](https://opensource.org/license/postgresql) — and a cataloged SPDX identifier — [spdx.org/licenses/PostgreSQL.html](https://spdx.org/licenses/PostgreSQL.html). Same permissive family as MIT/BSD: permission to use, copy, modify, and distribute for any purpose, without fee, conditioned only on keeping the copyright notice and disclaimer paragraphs; no copyleft, no attribution-in-advertising clause.) |
| `careful` | MPL-2.0, LGPL-2.1, LGPL-3.0, EPL-2.0 |
| `banned` | GPL (any version), AGPL (any version), SSPL, BUSL, Elastic License, Commons Clause, "fair-code" licenses (e.g. the Sustainable Use License used by n8n), and **no license at all** (absence of a license means all rights reserved) |

Copying or adapting `careful`-tier code, and any reference to `banned`-tier
material, is governed by the clean-room process in §8.

### 4.2 Documentation and specification licenses

Some upstreams are not software but documents (standards, specifications,
conventions). Software license tiers do not apply to prose, so a separate
table governs them:

| Tier | Licenses |
|---|---|
| `allowed` | CC-BY-4.0, CC0-1.0, `LicenseRef-OASIS-MQTT` (OASIS's own Notices section for the MQTT specification: a **perpetual** grant, which OASIS states **will not be revoked**, to copy, distribute, and prepare derivative works that comment on, explain, or assist in implementing the specification, provided the notice travels with every copy; the document itself may not be modified. `allowed` because, unlike MTConnect's grant below, it cannot be revoked — Pollen's `kind: reference` use does not depend on a grant that could be withdrawn. See `decisions/mqtt.md`.) |
| `careful` | CC-BY-SA-4.0, `LicenseRef-AMT-MTConnect` (the Association For Manufacturing Technology's own license for the MTConnect specification: a non-exclusive, non-transferable, **revocable**, non-sublicensable grant to reproduce/redistribute the specification verbatim, without modification. `careful` because it is more restrictive than any cataloged permissive or CC license — reuse is reference-only, under the clean-room process, and does not rely on the grant for anything essential given it is revocable. See `decisions/mtconnect.md`.) |
| `banned` (for copying or adapting text) | CC-BY-NC-* (any NonCommercial variant), CC-BY-ND-* (any NoDerivatives variant) |

Non-cataloged licenses identified with the SPDX `LicenseRef-` convention
are `unknown` by default (§4.3) unless explicitly listed above after a
documented clean-room analysis of that specific license's terms (see
`decisions/`); finding and reading a license is not by itself grounds for
a tier above `unknown` — the classification must rest on what the
license's terms actually permit and forbid.

This table applies when the upstream's licensed material is itself
documentation or a specification (e.g. a convention repository whose
`LICENSE.md` covers the written text). It does not apply to source code
inside the same repository, which MUST be evaluated against the table in
§4.1 if it is tracked as `dependency` or `code-source`.

Copying or adapting text under a `banned`-tier documentation license is
also governed by the clean-room process in §8: the ideas may be studied
and recorded in our own words, but the text itself MUST NOT be copied or
adapted.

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
5. A project whose `targets` includes `collector` (firmware
   distributed together with the hardware) MUST be `kind: dependency`,
   `kind: reference`, or `kind: code-source` with `tier: allowed`. Code
   that ships on-device carries the least tolerance for license risk.
   `kind: reference` is exempt from this restriction regardless of tier:
   by definition (§2) it never copies, vendors, or depends on upstream
   code, so it carries none of the on-device risk this rule exists to
   prevent — a `banned`-tier reference targeting `collector` is still
   only permitted through the clean-room process (§8, rule 8).
6. Every value in `targets` MUST be one of the known Pollen repositories.
   This list is defined in exactly one place in the validator so it never
   drifts out of sync.
7. `tier` MUST be coherent with `license.verified` (or, if not yet
   verified, with `license.declared`) according to the tables in §4. A
   license that does not appear in either table MUST be `unknown`
   (§4.3), never guessed into an adjacent tier.
8. A project with `tier: banned` MUST have `clean_room` set to `required`
   or `followed`. It MUST NOT be `not_required`: a banned-tier upstream
   can only exist in the registry as a clean-room reference.
9. A project with `tier: unknown` MUST NOT have `clean_room:
   not_required`. Until the license is verified, the upstream MUST be
   treated as potentially restricted — see §8.1.

## 8. Clean-room process

The clean-room process separates three activities that MUST NOT be
collapsed into one: **learning** an idea from an upstream, **reusing**
an upstream's implementation, and **creating** an independent
implementation. It defines how a `banned`-tier upstream can still be
referenced safely, and when copying or adapting `careful`-tier code
requires the same separation.

### 8.1 When required

- `tier: banned` — the upstream MUST NEVER be used as a dependency or as
  a source of copied code or text. It MAY be referenced, but ONLY
  through the clean-room process below.
- `tier: careful` — plain reference and use as an unmodified dependency
  follow the existing approval rules (§7 rules 3 and 7); they do not by
  themselves require clean room. Any copying or adaptation of
  `careful`-tier code REQUIRES clean room.
- `tier: unknown` — the license has not been verified, so the upstream
  MUST be treated as potentially restricted. `clean_room` MUST NOT be
  `not_required` (§7 rule 9) until the license is identified and the
  tier is reassessed per §4; clean room is a provisional safeguard here,
  not a substitute for finishing the license verification in §3.
- The requirement depends on the **intended use** (is the upstream's
  code or text being copied or adapted?), not only on the license tier.
  Each decision in `decisions/` that relies on a restricted upstream
  MUST record whether clean room applies, even when the upstream entry
  itself is `not_required` for a plain reference use (see §8.7).

### 8.2 Steps

1. **Study** the upstream: read its code, text, or specification.
2. **Record** the ideas in `decisions/`, in our own words. The record
   MUST NOT contain code, pseudocode, or verbatim excerpts from the
   upstream.
3. **Implement** from the decision record only, without the upstream's
   code or text open.
4. **Record** in the decision that the process was followed: date, who
   studied, who implemented.

### 8.3 High-risk cases

High-risk cases — for example, reimplementing an entire driver or
protocol stack — SHOULD use two different people for study and
implementation, or a formal legal review. One person studying the
upstream and then implementing from their own notes is a weaker
separation than a formal clean room with independent participants, and
SHOULD be reserved for lower-risk cases.

### 8.4 AI assistants

A session (human or AI) that read restricted upstream code or text MUST
NOT write the independent implementation. Implementation MUST start in
a new session, from the decision record alone — the upstream's own
material MUST NOT be open in that session.

### 8.5 What the validator checks vs. what evidences the process

The validator only checks the **declared** classification: that
`clean_room` is set, and that it is consistent with `tier` (§7 rules 8
and 9). It cannot verify that the process in §8.2 was actually followed.
The evidence that it was followed is the decision record in
`decisions/` (§8.2 step 4, §8.7).

### 8.6 Disclaimer

This is an engineering practice intended to reduce copyright risk when
referencing restricted upstreams. It is **not legal advice** and is not
a legal guarantee of non-infringement. See §10.

### 8.7 Decision records MUST document clean room

Any decision in `decisions/` that relies on a restricted (`banned` or
`careful`) upstream MUST fill in that record's "Clean room" section
(see `decisions/_template.md`), even when the conclusion is that clean
room does not apply (`applicable: no`). The analysis MUST always be
documented, not just the conclusion.

### 8.8 Failure path

If the clean-room process was not actually followed, `clean_room` MUST
NOT be set to `followed` — at most `required` (applies, but pending). If
the person or AI session that would implement has already seen the
restricted upstream's code or text, the work MUST stop for review before
proceeding; a different path MUST be chosen (e.g. a different person
implements, or legal review). Opening a new session does not undo a
person's prior exposure to the restricted material — only a person who
has not studied it may implement independently.

## 9. AI analyzes, a human decides

An AI assistant MAY research a license, propose a tier, and draft a
registry entry. **No license tier is finalized, no entry's `status` is set
to `approved`, and no upstream code is copied or adapted into a Pollen
repository without explicit human review and sign-off.** AI-proposed values
MUST remain `status: pending` until a named human reviewer approves them in
`upstreams.yaml` and/or a decision record under `decisions/`.

## 10. Not legal advice

This policy is a conservative engineering practice adopted by Pollen to
reduce license risk. It is deliberately stricter than what the law may
strictly require in every case. It is **not legal advice**. Any
non-obvious licensing question (dual licensing, patent grants, license
compatibility in a specific jurisdiction, etc.) SHOULD be escalated to
actual legal counsel before a final decision is made.
