# Decision: Eclipse Mosquitto

- **Date**: 2026-10-21
- **Upstream**: Eclipse Mosquitto
- **Version reviewed**: `master` branch LICENSE files (living repo, no
  specific tag pinned in this task)
- **Decided by**: Gabriel Henrique da Silva (2026-10-21) — the EDL-1.0
  election and the two-entry split below are both approved.

## What changed

Initial review of Eclipse Mosquitto as the MQTT broker for `infra`, and
as a configuration reference (ACL, TLS) for `protocol`. The repository's
own `LICENSE.txt` and the two license files it points to (`epl-v20`,
`edl-v10`) were read directly — not inferred from a GitHub license
badge.

## Decision

Elect the **Eclipse Distribution License 1.0 (EDL-1.0)** side of
Mosquitto's dual license, never EPL-2.0 (Facts §1–§2), and register
**two separate `upstreams.yaml` entries** for the two distinct uses,
since the schema's `kind` field is a single scalar per entry and the
two uses genuinely differ in kind (Facts §3), per the convention now
documented in `LICENSE_POLICY.md` §2:

1. **"Eclipse Mosquitto"** — `kind: dependency`, `targets: [infra]`,
   `tier: allowed`, `status: approved`. The actual running broker:
   **Pollen runs Mosquitto as an unmodified binary/package in `infra`
   — it is not patched, forked, or redistributed in modified form.**
   This is what makes the EDL-1.0/BSD-3-Clause election safe without
   even reaching EPL-2.0's reciprocal-disclosure terms: those terms are
   triggered by modifying and distributing modified EPL-covered files,
   which Pollen does not do.
2. **"Eclipse Mosquitto (config reference)"** — `kind: reference`,
   `targets: [protocol]`, `tier: allowed`, `status: approved`.
   Documenting ACL and TLS configuration *patterns* for `protocol`'s
   own docs; no Mosquitto code, config file, or text is copied.

Both entries share the same license facts (Facts §1–§2) and point back
to this one decision record.

## Justification

- Mosquitto is dual-licensed: EPL-2.0 OR EDL-1.0, and the project's own
  `LICENSE.txt` states its SPDX identifier as `EPL-2.0 OR BSD-3-Clause`
  — i.e. Mosquitto's own maintainers equate EDL-1.0 with BSD-3-Clause
  for SPDX purposes, which Facts §2 confirms by comparing the actual
  `edl-v10` text to the standard 3-clause BSD license.
- **Electing EDL-1.0 (≡ BSD-3-Clause, `allowed`) over EPL-2.0 (`careful`)**:
  running Mosquitto as an unmodified broker package in `infra` needs no
  license grant beyond "permission to run it," which both options give
  equally. The difference only matters if Pollen ever **modifies and
  redistributes** Mosquitto's own source — EPL-2.0 is a weak-copyleft
  license with reciprocal source-disclosure obligations on modified EPL
  files; EDL-1.0/BSD-3-Clause has none. Electing EDL-1.0 now avoids
  taking on EPL's reciprocal obligations for a hypothetical future
  patch, the same reasoning already used for mbedtls's dual license in
  `decisions/esp-idf.md` Facts §4 (there: elect Apache-2.0 over
  GPL-2.0-or-later).
- Using Mosquitto's configuration model (ACLs, TLS setup) as a reference
  for `protocol`'s own documentation does not copy any Mosquitto code,
  config file, or documentation text — only the general shape of the
  concepts (e.g. "per-topic read/write ACL entries," "mutual TLS client
  certificates") is described in `protocol`'s own words, which is
  exactly `kind: reference`.
- `tier: allowed` on both entries means no clean-room process is
  required (`LICENSE_POLICY.md` §8.1) for either use — neither copies
  or adapts Mosquitto's code or text, and `infra` runs it unmodified.

## Affected repositories

- infra
- protocol

## Clean room

See `LICENSE_POLICY.md` §8.

- **Applicable**: no
- **Upstream consulted**: Eclipse Mosquitto
- **Idea, in our own words**: not applicable for the `infra` dependency
  use (running the published broker under license, not reusing an
  "idea"). For the `protocol` reference use: the general shape of
  topic-based ACL rules and TLS client-certificate authentication,
  described abstractly — no Mosquitto `mosquitto.conf` syntax, ACL file
  syntax, or documentation text is copied.
- **Date**: 2026-10-21
- **Who studied**: Claude (AI assistant), this session, on behalf of
  Gabriel Henrique da Silva
- **Who implemented**: not applicable — no `infra` or `protocol` code
  was touched in this task
- **Process followed**: not applicable — clean room is not required for
  either entry (`tier: allowed` on both).

## Facts documented (with sources)

### 1. License file, read directly

`LICENSE.txt` at the repository root, read directly (text identical
whether fetched from the `eclipse/mosquitto` or the current
`eclipse-mosquitto/mosquitto` location — the former redirects to the
latter):

> "This project is dual licensed under the Eclipse Public License 2.0 OR
> the Eclipse Distribution License 1.0 as described in the epl-v20 and
> edl-v10 files.
>
> SPDX-License-Identifier: EPL-2.0 OR BSD-3-Clause"

<https://github.com/eclipse-mosquitto/mosquitto/blob/master/LICENSE.txt>

Confirms: this is a genuine dual license (either option may be elected
independently), and the project's own SPDX tag already maps the EDL-1.0
option to `BSD-3-Clause`.

### 2. EDL-1.0 text is the standard 3-clause BSD license

`edl-v10` at the repository root, read directly — the text is the
standard Redistribution/modification-permitted, attribution-required,
no-endorsement-without-permission, "AS IS" 3-clause BSD license, with
"Eclipse Foundation, Inc." as the named copyright holder:
<https://github.com/eclipse-mosquitto/mosquitto/blob/master/edl-v10>

This directly confirms the SPDX tag in Facts §1: EDL-1.0 is textually
BSD-3-Clause under an Eclipse-branded name, already in
`LICENSE_POLICY.md` §4.1's `allowed` tier. `epl-v20` was not re-quoted
here; EPL-2.0 is already a cataloged `careful`-tier license in §4.1.

### 3. Why one registry entry can't hold both uses

The schema (`schemas/upstream.schema.json`) defines `kind` as a single
string enum per entry, not a per-target mapping. Mosquitto's two uses
are genuinely different kinds, not a formatting inconvenience:

- In `infra`, Mosquitto is a real runtime dependency — the broker
  process `infra` actually runs. That is `kind: dependency` by
  `LICENSE_POLICY.md` §2's own definition ("a strategic dependency
  actually used by a Pollen product").
- In `protocol`, nothing runs or links against Mosquitto; `protocol` is
  a specification/documentation repository that only documents
  configuration *patterns* inspired by how Mosquitto's ACL/TLS features
  work. That is `kind: reference` ("tracked for its ideas [...] no code
  [...] used as a runtime or build dependency") by the same definition.

Forcing one `kind` to cover both would misrepresent one of the two uses
to the validator's business rules (e.g. rule 3's dependency-specific
checks, or a future rule keyed on `kind: reference`'s no-embedding
guarantee) — this is the same reasoning that led
`LICENSE_POLICY.md` §7 rule 5 to special-case `kind: reference`
separately from `dependency`/`code-source`. Two entries, sharing one
decision record, keep each `targets` entry's `kind` factually accurate
without requiring any schema or validator change.

## Notes

No Mosquitto source code, configuration file syntax, or documentation
text is copied into this file; Facts §1–§2 quote only the license files
themselves (the normal, expected way to document a license, as already
done for CloudEvents, MTConnect, etc.), and Facts §3/Justification
describe configuration *concepts* in prose.
