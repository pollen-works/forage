# Decision: United Manufacturing Hub

- **Date**: 2026-10-17
- **Upstream**: United Manufacturing Hub
- **Version reviewed**: code repo `united-manufacturing-hub/united-manufacturing-hub` (last reviewed tag in `upstreams.yaml`: v0.44.43); docs repo `united-manufacturing-hub/umh.docs.umh.app` (default branch, pages under `/docs/legacy/datamodel*`, reviewed 2026-10-17)
- **Decided by**: Gabriel Henrique da Silva (upstream classification in `upstreams.yaml`, approved 2026-10-15; protocol-facing design decisions below approved 2026-10-17).

## What changed

First deep-dive review of UMH beyond the original registry entry, focused on
the questions for pollen-protocol step 2: production count modeling,
machine-state taxonomy, data origin/quality, and device capability
declaration. This review also separately re-verified the license of UMH's
documentation/data-model materials, which had not been checked
independently from the code license before.

## Decision

adopt (as `kind: reference` — ideas and data-model concepts only; no UMH
code or text is copied or distributed). This confirms the existing
`upstreams.yaml` classification; no change to `tier`, `status`, or
`clean_room` for this entry.

## Justification

- UMH's own written explanation of its machine-state and data-model
  concepts (the `umh.docs.umh.app` site) is documentation, but the
  **license is a software license applied to that documentation**, not a
  Creative Commons license — see Facts §1 below. Under
  `LICENSE_POLICY.md` §4.1 this is `tier: allowed`, consistent with the
  existing registry entry.
- Only concepts are reused (described in our own words below); no UMH
  source code, docs text, diagrams, or branding are copied into Pollen
  repositories.

## Affected repositories

- pollen-protocol

## Clean room

See `LICENSE_POLICY.md` §8.

- **Applicable**: no
- **Upstream consulted**: United Manufacturing Hub
- **Idea, in our own words**: see Facts §2–§5 below for the specific
  concepts studied (state taxonomy shape, count-message framing,
  `originID` addressing). Recorded here even though not required, for
  continuity with the MTConnect decision record.
- **Date**: 2026-10-17
- **Who studied**: Claude (AI assistant), on behalf of Gabriel Henrique da
  Silva
- **Who implemented**: a new session (Claude, AI assistant), on behalf
  of Gabriel Henrique da Silva — see the 2026-10-19 addendum under Notes
  for the release this produced.
- **Process followed**: not applicable for UMH itself — `tier: allowed`
  (Apache-2.0) gives Pollen an actual license to copy or adapt, so no
  clean-room separation is required for this upstream on its own.
  The implementation session was nonetheless a new session, separate
  from the one that studied UMH together with the MTConnect
  specification PDFs, because that combined research session had read
  MTConnect's restricted (`careful`-tier) material and so could not
  write the implementation per `LICENSE_POLICY.md` §8.4 — see
  `decisions/mtconnect.md`.

## Facts documented (with sources)

### 1. License: code vs. documentation, checked separately

- Code repo `united-manufacturing-hub/united-manufacturing-hub`:
  `LICENSE` file read directly — Apache License 2.0 text.
  <https://github.com/united-manufacturing-hub/united-manufacturing-hub/blob/staging/LICENSE>
- Docs repo `united-manufacturing-hub/umh.docs.umh.app` (the site behind
  `umh.docs.umh.app`, where the data-model pages used below live):
  `LICENSE` file read directly (not inferred from GitHub's detector) —
  also Apache License 2.0 text, independently confirmed, not assumed from
  the code repo.
  <https://github.com/united-manufacturing-hub/umh.docs.umh.app/blob/main/LICENSE>
- Caveat not covered by either LICENSE file: the UMH name/logo and any
  trademark rights are not part of a code license grant regardless of
  tier; Forage does not reuse UMH branding or verbatim diagrams, only the
  underlying modeling ideas described below.
- Caveat on provenance: UMH's machine-state taxonomy (Facts §3) is UMH's
  adoption of the **Weihenstephan Standard**, a pre-existing external
  academic standard — UMH's article does not name the standard's
  original authors/institution, and Forage has not independently located
  or verified the Weihenstephan Standard's own license. Forage is not
  tracking the Weihenstephan Standard as a separate upstream; this is
  noted only so a future reviewer does not assume UMH's Apache-2.0
  license covers the Weihenstephan Standard itself.

### 2. Production counts

UMH's legacy (v0) data model sends a `count` message type specifically
"when the machine has produced a product, but it does not make sense to
give the product its ID" (e.g. high-volume bottling). This is framed as
**incremental** per message (one message per count event or per batch of
units), not as a running cumulative total carried in the message itself.
Source: <https://umh.docs.umh.app/docs/legacy/datamodel_old/>

The documentation reviewed does not discuss counter-reset-on-restart
behavior or how to distinguish a collector restart from lost/missed count
events — this is an open gap in UMH's own public docs, not a Pollen
finding to adopt.

### 3. Machine state

UMH adopts the **Weihenstephan Standard**'s `WS_state`/`WS_Mode`/`WS_Prog`
tags (UMH's own notes say `WS_Mode` was dropped as not adding value) and
maps raw values to a standardized, hierarchical numeric state space, e.g.
(name — numeric code, from UMH's own state documentation):
`ProducingAtFullSpeedState` (10000), `ProducingAtLowerThanFullSpeedState`
(20000), `UnknownState` (30000), `UnspecifiedStopState` (40000),
`IdleState` (40100), `OperatorInteractionState` (40200),
`MicrostopState` (50000), `InletJamState` (60000), `OutletJamState`
(70000), `CongestionBypassState` (80000).
Source (narrative): <https://www.umh.app/insight/consolidating-data-models-and-multiple-tags-to-a-standardized-machine-state-weihenstephan-standard-example>

**Important factual finding for the "is a fault a separate dimension"
question**: UMH's model does **not** separate faults/stoppage-causes from
"state" — jams, microstops, and operator interaction are themselves
states in the same single-valued enum as the running states. A machine
cannot be simultaneously "running" and "jammed" in this model; a jam
*replaces* the running state. This is a single-axis (one current state)
model, not a two-axis (state + coexisting condition) model.

### 4. Data origin

The topic structure is
`umh/v1/enterprise/site/area/productionLine/workCell/originID/_schema`.
`originID` is documented only as "where the data is coming from. Good
options include the senders MAC address, hostname, container id" — i.e.
it identifies the **sending gateway/collector process**, not the specific
physical sensor, PLC tag, or robot controller that produced the value.
Source: <https://umh.docs.umh.app/docs/legacy/datamodel/messages>

The documentation reviewed does not define a data-quality or confidence
field at the message level.

### 5. Capability declaration

No mechanism was found, in the pages reviewed, for a device/collector to
declare ahead of time what it is capable of observing (no schema
negotiation or capability-advertisement phase is documented). Devices
appear to just publish to topic-specific channels as data becomes
available. This is treated here as a documented absence, not a feature to
adopt.

## Design decisions for protocol step 2 (APPROVED by Gabriel Henrique da Silva, 2026-10-17)

These are design decisions for a future pollen-protocol implementation
session to follow — not implemented here (no pollen-protocol code was
touched in this task).

- UMH's single-axis state enum (Facts §3) is **not** adopted as-is: it
  conflates "running" with "why it's stopped," which forecloses
  expressing "running but with an active warning" — see
  `decisions/mtconnect.md`'s approved design, which uses a separate
  fault/condition signal instead.
- UMH's `count`-message framing (Facts §2: one message per production
  event, not a running total) matches the approved design in
  `decisions/mtconnect.md` (`count >= 1` increment events). UMH's own
  docs leave the collector-restart/lost-event distinction unresolved, so
  that part follows MTConnect's sequence-number/instanceId idea
  instead (`seq` + collector boot id, per `decisions/mtconnect.md`).
- `originID`'s device-level (not sensor-level) granularity (Facts §4)
  supports the approved decision to record origin/source **once per
  device registration** (per `decisions/mtconnect.md`), not repeated on
  every event. pollen-protocol would still need its own, finer-grained
  source field if per-sensor/per-tag provenance is wanted, since UMH
  does not provide that level of detail to borrow from.
- **The Weihenstephan Standard is not used as a reference** for
  pollen-protocol's step-2 design. UMH's own article adopts it without
  naming its original authors/institution or license (Facts §1,
  caveat), and Forage has not independently located or verified that
  standard's license. Only UMH's own Apache-2.0-licensed description of
  it (Facts §3) was read, and even that is not being copied — Pollen's
  design instead follows the MTConnect-based split in
  `decisions/mtconnect.md`. If the Weihenstephan Standard's own license
  is identified and verified in a future review, this decision may be
  revisited.

## Notes

No code, pseudocode, or verbatim text from UMH is included anywhere in
this file; all of Facts §2–§5 are paraphrased summaries with source URLs.

**2026-10-19**: the protocol step-2 event types (production count,
machine state, collector status) designed above and in
`decisions/mtconnect.md` were implemented, released as `protocol`
`v0.2.0` (see the `pollen-works/protocol` PR #3 and the `v0.2.0`
tag/release for the full normative text). Per `LICENSE_POLICY.md` §8.4,
the implementation was done in a session that had not read the UMH
documentation or the MTConnect specification PDFs — only this decision
record and `decisions/mtconnect.md`.
