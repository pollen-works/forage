# Decision: MTConnect

- **Date**: 2026-10-17
- **Upstream**: MTConnect
- **Version reviewed**: MTConnect Standard Part 1.0 — Overview and
  Fundamentals, Version 1.8.0 (published 2021-09-06); Parts 2.0
  (Components/DataItems) and 3.0 (Streams) consulted for the same
  version family
- **Decided by**: Gabriel Henrique da Silva (2026-10-17) — license
  classification and the design recommendations below are both approved.

## What changed

First attempt to resolve the licensing question left open in
`upstreams.yaml` (no canonical GitHub spec repo for the standard text),
per the task's amended instruction: check the terms published on the
MTConnect Institute's own site/documents instead of a repository. A
license was found and read directly. This review also answers the
protocol step 2 research questions for MTConnect specifically.

## Decision

adopt — as `kind: reference` only. No MTConnect specification text,
tables, or names are copied literally into Pollen repositories; only
ideas, described in our own words, are reused.

`tier` is `careful`, under the explicit single `LicenseRef-AMT-MTConnect`
entry added to `LICENSE_POLICY.md` §4.2 and to the validator's
`DOC_LICENSE_TIERS` (see Facts §1 for the analysis this classification
rests on). `clean_room` stays `required` — `careful`-tier material
requires it for any copying/adaptation (`LICENSE_POLICY.md` §8.1).
`status` is `approved` (Gabriel Henrique da Silva, 2026-10-17).

## Justification

- The MTConnect Institute's specification documents (hosted at
  `docs.mtconnect.org`, linked from `www.mtconnect.org`) carry an
  explicit, named copyright notice and license grant in their own front
  matter — not CC-licensed, not unlicensed, but a custom AMT license. See
  Facts §1 for the exact text and URL.
- This is a **document license** distinct from the licenses on MTConnect
  GitHub code repositories (e.g. `mtconnect/schema`,
  `mtconnect/cppagent`, both Apache-2.0) — those cover the XML
  schema/agent software, not the prose standard text, and are not what
  Forage is evaluating here. `LICENSE_POLICY.md` §4.2 applies to the
  document, and Apache-2.0 on a code repo does not transfer to it.
- Because the license is custom, it is identified with the SPDX
  `LicenseRef-` convention (`LicenseRef-AMT-MTConnect`) rather than an
  invented SPDX id, and classified `careful` — not `allowed` — because
  it is materially more restrictive than any cataloged permissive or
  CC license (no modification, revocable, non-sublicensable). This is a
  single, explicit table entry for this one license, not a general rule
  for `LicenseRef-*` identifiers: any other `LicenseRef-*` value still
  falls through to `unknown` (see `tests/test_license_tiers.py`).
- **Why the revocability does not block adoption**: the grant can be
  revoked by AMT at any time, so Pollen does not rely on it for anything
  essential — `kind: reference` means Forage only studies the standard's
  ideas (described in our own words, per Facts §2–§5) to inform
  pollen-protocol's own, independently-implemented design. If the grant
  were revoked tomorrow, nothing Pollen ships would stop functioning or
  become unlicensed, because no MTConnect text, schema, or code is
  copied into any Pollen repository — only the already-recorded ideas in
  this decision file, which do not depend on the license continuing to
  exist.

## Affected repositories

- pollen-protocol

## Clean room

See `LICENSE_POLICY.md` §8. Filled in per §8.7/§8.1 because `tier` is
`careful` and this record relies on the upstream for ideas.

- **Applicable**: yes
- **Upstream consulted**: MTConnect (specification documents at
  `docs.mtconnect.org`)
- **Idea, in our own words**: the observation-category split
  (continuous values vs. discrete state changes vs. health/fault
  signals), the specific Execution/Availability/Condition/PartCount
  distinctions, the device-capability-manifest idea, and the
  restart/gap-detection idea — all described in Facts §2–§5 below, in
  prose, with no XML samples, schema fragments, or other literal
  excerpts from the standard copied in.
- **Date**: 2026-10-17
- **Who studied**: Claude (AI assistant), this session, on behalf of
  Gabriel Henrique da Silva
- **Who implemented**: a new session (Claude, AI assistant), on behalf
  of Gabriel Henrique da Silva — see the 2026-10-19 addendum under Notes
  for the release this produced.
- **Process followed**: followed. This record's study phase (above) was
  done by the session that read the MTConnect specification PDFs; per
  `LICENSE_POLICY.md` §8.4, that session did not write the
  implementation. Per the same requirement, the implementation was done
  in **a new session that read only this decision record and
  `decisions/umh.md`** — not the MTConnect specification PDFs or the UMH
  documentation.

## Facts documented (with sources)

### 1. License of the specification text

Page i ("MTConnect Specification and Materials") of MTConnect Standard
Part 1.0 — Overview and Fundamentals, v1.8.0, states, in the document's
own words:

> "The Association For Manufacturing Technology (AMT) owns the copyright
> in this MTConnect Specification or Material. AMT grants to you a
> non-exclusive, non-transferable, revocable, non-sublicensable,
> fully-paid-up copyright license to reproduce, copy and redistribute
> this MTConnect Specification or Material, provided that you may only
> copy or redistribute the MTConnect Specification or Material in the
> form in which you received it, without modifications, and with all
> copyright notices and other notices and disclaimers contained in the
> MTConnect Specification or Material."

Source (fetched and read directly, page i):
<https://docs.mtconnect.org/MTConnect_Part_1-0-Overview_and_Fundamentals_1-8-0.pdf>

What this permits/forbids, read plainly:
- Permits: verbatim reproduction and redistribution of the document
  as-received, with notices intact (so a Pollen engineer may read and
  keep a copy of the spec — compatible with `kind: reference`).
- Forbids: **modification** of the specification text itself, and the
  grant is **revocable** by AMT and **non-sublicensable** — materially
  different from, and more restrictive than, any permissive or
  CC-BY-style license, which is why it does not belong in either
  `LICENSE_POLICY.md` §4 table.
- A **separate** agreement — the "MTConnect Specification Implementer
  License Agreement" or "MTConnect Intellectual Property Policy and
  Agreement" — governs *implementing* (not just reading) the standard in
  a product; Forage did not locate the full text of either agreement
  (only this reference to their existence, same page). This only matters
  if Pollen ever moves from "reference" to actually claiming MTConnect
  conformance — out of scope while `kind: reference`.
- This same boilerplate notice format appears to be standard across the
  MTConnect Part documents (observed from PDF titles returned by search,
  not individually re-verified page-by-page for every part/version);
  only Part 1.0 v1.8.0's front matter was directly read for this record.
- Corroborating, separate evidence: the `mtconnect/documentation` GitHub
  repository ("Documentation for the standard. Master branch will be
  replicated to https://docs.mtconnect.org") carries **no** detected
  LICENSE file on GitHub — consistent with the standard text not being
  under an open-source license, unlike the org's code repositories
  (`mtconnect/schema`, `mtconnect/cppagent`, etc., which are Apache-2.0
  and cover the XML schema/software, not the prose).

### 2. Execution, PartCount, Availability, Condition — distinct categories

MTConnect's Streams Information Model (Part 3.0) assigns every DataItem
one of three categories:
- **SAMPLE** — a continuous numeric value (e.g. position, RPM,
  temperature).
- **EVENT** — a discrete value that changes at specific moments (e.g.
  program execution state, availability).
- **Condition** — a dedicated category for the device's own report of
  its operating health/fault state.

Within these: **Execution** is an EVENT representing the controller's
program-execution state (values such as READY/ACTIVE/STOPPED/etc.).
**Availability** is an EVENT representing whether the device/connection
itself is up (AVAILABLE/UNAVAILABLE) — i.e. "can we hear from this
device at all," independent of whether it is running. **PartCount** is a
SAMPLE: an integer count the agent must **not** compute itself — it is
only reported if the controller itself provides/exposes the count.
**Condition** is its own category (not SAMPLE or EVENT), with a defined
value set: Normal, Warning, Fault, or Unavailable.
Source (concepts cross-checked against the Part 1.0/2.0/3.0 documents at
docs.mtconnect.org; exact defining text not reproduced here).

### 3. Is a fault a state, or a separate, coexisting signal?

Because **Condition** is a category independent from **Execution**, a
device can report Execution = ACTIVE (running) and simultaneously report
a Condition = Warning or Fault on some other DataItem (e.g. a specific
axis or spindle condition) — i.e. MTConnect's model treats "is it
running" and "is something wrong" as two independent, coexisting axes,
not one enum where a fault replaces the running value. This is the
opposite structure from UMH's single-axis state enum (see
`decisions/umh.md` Facts §3).

### 4. Observation vs. interpretation

MTConnect's agent reports raw **observations** (SAMPLE/EVENT/Condition
values with a timestamp and sequence number) as they occur; it
explicitly does **not** compute or interpret business-level metrics
(e.g. PartCount is only ever a pass-through of what the controller itself
reports — the standard is explicit that the agent must not count parts
on its own). This observation/interpretation split is the standard's own
stated design stance, not a Pollen inference.

### 5. Origin and quality of data; restart vs. lost-event detection

- **Capability declaration**: a Device's structure (its Components and
  DataItems) is published once via a "probe" response, separate from the
  observation stream itself — this is a **declared-once-per-device**
  capability manifest: a consumer can tell "this device has no
  PartCount DataItem at all" (never going to report it) apart from "this
  device has a PartCount DataItem but hasn't reported a value yet"
  (UNAVAILABLE). This directly answers the "missing data vs. event that
  didn't happen" question in the task brief.
- **Initial/no-data state**: every DataItem that isn't constant must be
  initialized with an explicit UNAVAILABLE observation until a real value
  arrives — "no data yet" is itself an observable, timestamped value, not
  silence.
- **Restart vs. lost events**: every observation gets a monotonically
  increasing sequence number from the agent, and the agent also carries
  an `instanceId` that changes whenever the agent's sequence counter is
  reset to 1. A consumer that sees the `instanceId` change knows the
  counter restarted from zero (not that events were lost); a consumer
  that sees a gap in sequence numbers under the **same** `instanceId`
  knows data was lost from the buffer. These are two distinct,
  independently observable signals for two distinct failure modes.
  Sources (concepts cross-checked, not verbatim, from the Part 1.0 and
  Part 3.0 documents and secondary summaries of the same requirements).
- Origin at the sensor/PLC/controller level is implicit in which
  DataItem/Component reported the value (the probe's device tree), not a
  separate per-event "origin" field — consistent with "declared once per
  device" rather than repeated per event.

## Design decisions for protocol step 2 (APPROVED by Gabriel Henrique da Silva, 2026-10-17)

These are design decisions for a future pollen-protocol implementation
session to follow — not implemented here (no pollen-protocol code was
touched; see Clean room, §8.4 above, on why that must be a separate
session).

- Model machine state and "is something wrong" as **two independent
  fields** in the step-2 state-change event (e.g. a running/stopped-type
  state plus a separate fault/condition signal that can be present at
  the same time), following MTConnect's Execution/Condition split
  (Facts §2–§3) rather than UMH's single enum
  (`decisions/umh.md` Facts §3). Answers the brief's "falha é um estado
  ou uma condição separada" question: **separate**.
- Machine-state values observable by a simple digital-signal collector
  or PLC without business interpretation: exactly three —
  **running, stopped, unknown** — not UMH's cause-of-stop taxonomy
  (jam, microstop, operator interaction), which requires interpretation
  a bare collector cannot do. This mirrors MTConnect's deliberately
  coarse Execution values.
- **Collector offline/unreachable is explicitly NOT a machine-state
  value.** It is connectivity information about the collector itself,
  not an observation about the machine — mirrors MTConnect's separate
  Availability axis (Facts §2–§3), but is addressed as the collector's
  own online/offline status (`device.status`), via an MQTT Last Will and
  Testament or equivalent, to be designed in protocol step 3, not as a
  fourth value squeezed into the step-2 machine-state enum.
- Production counts: a count event carries **`count >= 1`** (an
  increment — the event represents one or more units produced since the
  last count event), mirroring MTConnect's rule that the agent/collector
  must not compute or interpret counts (Facts §2, §4) — it only passes
  through what the source reports. When the source (PLC/controller)
  additionally exposes a running cumulative counter, that value goes in
  a **separate, optional** field alongside the increment — never in
  place of it, since not every source has one.
- Use **`seq` + a per-collector boot id** to let a consumer distinguish
  "collector restarted" from "we missed events," conceptually adapting
  MTConnect's sequence-number + `instanceId` pattern (Facts §5) — not
  its literal field names. pollen-protocol already has a `seq` extension
  attribute (`decisions/cloudevents.md`); pairing it with a boot id that
  changes on every collector restart reuses that existing mechanism
  instead of inventing a new one.
- Declare device capabilities (what a given collector/device *can*
  observe) **once**, at device registration — not per event — and use
  that declaration (not a per-event null) to distinguish "this signal
  doesn't exist on this device" from "this signal exists but has no
  value yet," per Facts §5.
- Record data origin (which physical sensor/PLC tag/robot controller)
  **once per device/signal registration**, not repeated on every event —
  per Facts §5's probe-tree model and consistent with UMH's
  once-per-device `originID` (`decisions/umh.md` Facts §4), even though
  UMH's version is coarser (device-level, not signal-level).

## Notes

No XML samples, schema fragments, or literal sentences from the
MTConnect standard are reproduced in this file beyond the one directly
quoted license paragraph in Facts §1, which is quoted specifically
because recording a license's own text verbatim is the normal, expected
way to document a license (as already done for CloudEvents, Sparkplug,
etc. in this registry) — it is not spec *content* being reused.

**2026-10-19**: the protocol step-2 event types (production count,
machine state, collector status) designed above and in
`decisions/umh.md` were implemented, released as `protocol` `v0.2.0`
(see the `pollen-works/protocol` PR #3 and the `v0.2.0` tag/release for
the full normative text). Per `LICENSE_POLICY.md` §8.4, the
implementation was done in a session that had not read the MTConnect
specification PDFs or the UMH documentation — only this decision record
and `decisions/umh.md`.
