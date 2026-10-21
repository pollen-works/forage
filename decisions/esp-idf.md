# Decision: ESP-IDF

- **Date**: 2026-10-19
- **Upstream**: ESP-IDF
- **Version reviewed**: v6.1 (root repo); component/binary repos reviewed
  independently where noted below
- **Decided by**: Gabriel Henrique da Silva

## What changed

Initial review of ESP-IDF for `collector` (ESP32 firmware). Unlike the
existing registry entries (all `kind: reference` for `pollen-protocol`),
ESP-IDF is a real build/runtime dependency: `collector` links against it
directly, including the precompiled Wi-Fi/Bluetooth/PHY libraries and the
specific components it needs (esp-mqtt, OTA, core dump, NVS, task
watchdog, `esp_reset_reason`). Each license below was read directly from
the relevant repository's own `LICENSE` file — no value here was copied
from a `declared` field or a GitHub license-detector badge without that
check.

## Decision

adopt (`kind: dependency`, `tier: allowed`)

## Justification

- The root `LICENSE` (Apache-2.0) and every component/binary library
  `collector` actually needs were checked individually (Facts §1–§2),
  not assumed to inherit the root license automatically — several
  binaries and third-party components live in separate repositories.
- All components collector will link against are Apache-2.0. No
  `careful`- or `banned`-tier code is pulled into the firmware image by
  this decision.
- Two things found during the sweep are *not* part of this decision and
  are recorded here only as context for a future reviewer: `mbedtls`'s
  dual license (Facts §4) and `esptool_py`'s GPL-2.0 license (Facts §5).
  Neither is registered as its own `upstreams.yaml` entry in this task.

## Affected repositories

- collector

## Clean room

See `LICENSE_POLICY.md` §8.

- **Applicable**: no
- **Upstream consulted**: ESP-IDF (plus the separate repos in Facts §1–§3)
- **Idea, in our own words**: not applicable — this is not a
  reference-only use. `tier: allowed` gives Pollen an actual license to
  link against this code directly; no restricted-license material is
  embedded in `collector` by this decision.
- **Date**: 2026-10-19
- **Who studied**: Claude (AI assistant), on behalf of Gabriel Henrique da
  Silva
- **Who implemented**: not applicable — no `collector` code was touched
  in this task
- **Process followed**: not applicable — clean room is not required here.

## Facts documented (with sources)

### 1. Root license and the components collector requested

Root `LICENSE` at `github.com/espressif/esp-idf` — Apache License 2.0
text, read directly.
<https://github.com/espressif/esp-idf/blob/master/LICENSE>

| Component | Where it lives | License | Verification |
|---|---|---|---|
| esp-mqtt | **Separate repo** `espressif/esp-mqtt`, pulled via the ESP Component Registry (`idf_component.yml`) — no longer a submodule or in-tree path of esp-idf's `components/` as of current `master` | Apache-2.0 | Own `LICENSE` file read directly, not assumed from esp-idf's root |
| OTA (`components/app_update`) | in-tree | Apache-2.0 | No component-specific `LICENSE` file found; falls under root |
| core dump (`components/espcoredump`) | in-tree | Apache-2.0 | Same as above |
| NVS (`components/nvs_flash`) | in-tree | Apache-2.0 | Same as above |
| task watchdog (`components/esp_system/task_wdt`, `esp_task_wdt.h`) | in-tree | Apache-2.0 | Same as above |
| `esp_reset_reason` (`components/esp_system/port/soc/*/reset_reason.c`) | in-tree | Apache-2.0 | Same as above |

### 2. Precompiled binary libraries (Wi-Fi / Bluetooth / PHY)

These ship as prebuilt static libraries (`.a`), pulled as separate git
submodules per `.gitmodules` in `espressif/esp-idf` — each repo's own
`LICENSE` was read directly, not inferred from the parent repo:

| Binary | Repo | License |
|---|---|---|
| Wi-Fi | `espressif/esp32-wifi-lib` | Apache-2.0 |
| Bluetooth controller | `espressif/esp32-bt-lib` (+ per-chip variants: `esp32c2-bt-lib`, `esp32c3-bt-lib`, `esp32c6-bt-lib`, `esp32h2-bt-lib`, `esp32h4-bt-lib`, `esp32s31-bt-lib`) | Apache-2.0 |
| RF/PHY | `espressif/esp-phy-lib` | Apache-2.0 |
| Bluetooth host stack (NimBLE fork) | `espressif/esp-nimble` | Apache-2.0 |

No `NOTICE` file or README was found in any of these repos imposing a
binary-only or no-modification restriction beyond the plain Apache-2.0
grant.

### 3. Other third-party components bundled in-tree with different licenses

Found while scanning the esp-idf tree for `LICENSE*` files and
`.gitmodules` entries. None of these are components collector was asked
to use; recorded because the task asked for third-party components with
a different license to be listed separately.

| Component | License | Notes |
|---|---|---|
| FreeRTOS-Kernel | MIT | `components/freertos/FreeRTOS-Kernel/LICENSE.md` |
| tinycrypt (Intel) | BSD-3-Clause | `components/bt/common/tinycrypt/LICENSE` |
| micro-ecc (kmackay) | BSD-3-Clause | Bundled in the same license file as tinycrypt |
| argtable3 | Mixture of permissive BSD-family licenses (argtable itself, NetBSD `getopt`, a Tcl-style notice, a BSD-3-Clause hash table, BSD-3-Clause bstrlib) | `components/console/argtable3/LICENSE` |
| linenoise | BSD-2-Clause | `components/console/linenoise/LICENSE` |
| http_parser | MIT-style (nginx/Joyent) | `components/http_parser/LICENSE.txt` |
| `espressif/esp-lwip` (IP stack fork) | BSD-3-Clause (SICS-style) | Own `COPYING`, read directly |
| **`esptool_py`** | **GPL-2.0** | See §5 below — host tool only, not shipped |

### 4. mbedtls — dual-licensed, Pollen elects Apache-2.0

`espressif/mbedtls`'s `LICENSE` file states explicitly: *"Mbed TLS files
are provided under a dual Apache-2.0 OR GPL-2.0-or-later license. This
means that users may choose which of these licenses they take the code
under."*
<https://github.com/espressif/mbedtls/blob/mbedtls-4.1.1-idf/LICENSE>

**Pollen explicitly elects the Apache-2.0 option for mbedtls, and never
the GPL-2.0-or-later option.** This election is recorded here so a future
reviewer does not need to re-derive it, and so that if/when mbedtls is
registered as its own `upstreams.yaml` entry, its `license.verified`
should read `Apache-2.0` (the elected branch), not a value implying GPL
obligations apply to `collector`. mbedtls is not registered as a separate
upstream in this task — it is noted here only because it is reachable
from ESP-IDF's TLS stack and because the election matters for
`collector`.

### 5. esptool_py — GPL-2.0, host tool, not registered

`components/esptool_py/LICENSE` in the esp-idf tree is the plain GNU
General Public License, Version 2 text, read directly.

`esptool_py` is a **host-side Python tool** used to flash/communicate
with the chip over serial during build and development. It is never
compiled into, linked with, or shipped as part of the `collector`
firmware image — it runs on the developer's or CI machine, not on the
device. Because of that, it carries no on-device license exposure for
`collector`, and it is **not registered** as an `upstreams.yaml` entry in
this task: registering it as `kind: dependency` or `code-source` would
be factually wrong (nothing from it ships), and registering it as `kind:
reference` under `tier: banned` would require the clean-room process
(`LICENSE_POLICY.md` §8) for no benefit, since Pollen is not studying or
reimplementing esptool's ideas. This is recorded purely as a risk note
for future reviewers: if `collector`'s build or release pipeline is ever
changed to vendor, patch, or redistribute `esptool_py` itself (rather
than just invoking it as an external build tool), that would need its
own review under `tier: banned` / `kind: reference` + clean room, per
rule 1 and rule 8.

## Pending: THIRD_PARTY_NOTICES obligation for collector

`collector` ships as a binary firmware image to a hardware product, not
as source code a developer builds for themselves. The licenses actually
embedded in that image include Apache-2.0 (ESP-IDF core, esp-mqtt, the
Wi-Fi/Bluetooth/PHY binaries, NimBLE), MIT (FreeRTOS-Kernel, http_parser),
and BSD-2/3-Clause (esp-lwip, tinycrypt, micro-ecc, argtable3, linenoise)
licensed code, plus mbedtls under the elected Apache-2.0 option (Facts
§4). Apache-2.0, MIT, and BSD all require that copyright and license
notices be preserved and reproduced with the distributed work.

This means `collector`'s firmware distribution (whatever form that takes
— a notices file shipped with the device, a page in product
documentation, a firmware "about"/diagnostics endpoint, etc.) **needs a
`THIRD_PARTY_NOTICES` file** enumerating each bundled open-source
component, its license text (or a pointer to it), and its copyright
holders. This has **not** been implemented anywhere yet. It is recorded
here as an open item for whoever builds `collector`'s release/distribution
pipeline — it is not a Forage action and no such file was created by
this task.

## Notes

No ESP-IDF, esp-mqtt, FreeRTOS, mbedtls, lwIP, or esptool code or text is
copied into this decision record; all of Facts §1–§5 are summaries with
direct source links, not excerpts.
