# InstrumentFX agent instructions

## Repository and execution boundary

Work only in **kokizzu/instrumentfx**, default branch **main**. Verify the owner/repository before every write. Do not write instrument-effects research to kokizzu/edrums. Never reset history, force-push, or overwrite unrelated concurrent changes.

**Do not create, add, enable, dispatch, rerun, or otherwise use GitHub Actions workflows. Do not create .github/workflows/ files.** This is an explicit repeated user instruction, not a suggestion. Do not introduce CI, scheduled jobs, workflow badges, or Actions-based conversion/scraping. Check and transform files locally or with ordinary repository file/Git operations. A difficult merge or unavailable local network is not permission to use Actions.

## Required document layout

The user wants **brand/[BRAND].md**, **[CATEGORY].md**, and **all-[instrument].md** documents, not date/progress/batch Markdown files and not new documents under effects/. Use brand files as canonical technical records and category/instrument files as comparison views with links to the brand sections. README.md and this AGENTS.md are navigation/instructions, not progress reports. Save the machine-readable inventory, exact resume cursor, sources and unresolved tasks in **research-state.json**, not new RESUME/history/batch Markdown documents.

The original legacy effects/ sources have been consolidated and retired after complete source/history and navigation verification. Root documents and research-state.json retain the evidence; exact originals and retired redirects are available through registered Git pins. Do not recreate legacy documents or reopen historical queues merely because older snapshots mention unfinished consolidation. New work must preserve every source URL, field qualification, historical price date, model/revision distinction, correction and unresolved contradiction. Verify complete source content before any future move or retirement; merely renaming a file is not a merge. Do not create per-progress Markdown snapshots.

The current root files and root research-state.json are authoritative; preserved historical queues and counts are evidence, not current instructions. Use the registered original/redirect readers for retired paths. Verified content migration does not establish complete technical or market research. Do not claim a future migration complete while legacy files remain.

## Scope

The root `all-guitar.md`, `all-bass.md` and `all-vocal.md` must be actual comparisons, not model-name navigation indexes. Every eligible recorded model in an instrument membership list needs a row in each hardware, processing/memory, I/O-power-software and separate IDR-price table. Include effects-only multi-effects such as Line 6 HX Effects; amp modeling is not required. The bass comparison includes documented bass-capable shared processors, not only bass-branded units; uncertain suitability stays explicitly unclassified. Keep the evidence basis in root research-state.json and never infer bass support from a BASS EQ knob, a sibling model or a capture connector.

Dedicated single-function records belong in root `single-guitar.md`, `single-bass.md` and `single-vocal.md`, outside all active multi-effects rows/counts. Shared specialist records can cross-reference one canonical archive rather than duplicate their technical evidence. Preserve full original facts, dates, links and contradictions during moves, and leave redirects for existing legacy anchors. FV01 remains explicitly excluded irrespective of its supporting effects. Do not expand the active research into ordinary single-function pedal catalogues.

For guitars, include **multi-effects processors only**. Effects-only processors can qualify without amp modeling, an expression pedal, or a minimum number of switches. A dedicated pitch shifter, acoustic simulator, vocoder, drive, delay, reverb or synth pedal does not qualify merely because it offers modes or presets. Controllers, tuners, pickups, cases, power supplies and downloadable preset packs are not multi-effects hardware.

**Flamma FV01 is explicitly excluded.** BOSS SY-1, SY-200, AC-3, VO-1 and XS-100 are excluded archival specialist records, not active guitar multi-effects. Preserve genuine bass and vocal multi-effects as separate categories. A guitar-thru, chord-detection input or guitar-reverb side path alone does not qualify a vocal unit as guitar multi-effects. GM-800/GR-55 inclusion depends on their documented independent multi-effects architecture and retains their pickup limitations.

Include all eligible units the owner has ever owned, including former/donated units and handheld processors. Ownership is an attribute, not another technical record. Shopping plans and the rejected MG-400 order do not establish ownership. Do not publish private mailbox links, receipt/order identifiers, payment data, or message contents.

## Research priority and evidence

Start with remaining **Shopee Indonesia** hardware leads, verify each exact model's specifications using **official manufacturer product pages, manuals, firmware notes and software documentation**. Manufacturer-authored copies on mirrors can supplement inaccessible official files only after identity/revision checks; generated mirror FAQs are not evidence. Seller pages establish offers, not authoritative hardware specifications. If the saved queue is exhausted, search Shopee again by brand and series rather than claiming market coverage is complete.

Each model needs built-in/external/toe expression; separate rotary/footswitch/button counts; separate used/new **IDR** evidence; simultaneous blocks and per-category choices; complete ports; factory-filled/user/total memories; synth/acoustic distinctions; unit dimensions/weight; power/current/polarity/battery/USB operation; IR/native-versus-converted NAM/proprietary captures; editor platforms; and published display diagonal, monochrome/color and touchscreen. Preserve looper, drums, scenes, routing, headphones, phantom and firmware restrictions.

Unknown is not No. Do not estimate screen diagonals from photos, borrow sibling specifications, silently mix variants, or infer USB power/audio/MIDI from connector presence. Keep exact revisions and source conflicts visible. Do not call a first pass fully verified when fields remain unknown.

Prices must buy hardware, not an accessory or unresolved lowest-priced variation. Keep seller/item IDs, condition, variant, bundle, stock state, voucher, region, check date and direct/indexed access limitations. A cached or sold-out ask is not live stock or a completed sale. Do not invent used-price discounts or exchange rates.

## Synchronize every finding

For every new finding, correction, or change in support or availability, **update all affected files in the same commit**. This applies even when research starts in a category page or changes only one field.

1. Record the evidence, source URL, check date, exact model or revision and any limitations in the relevant `brand/[BRAND].md` record and `research-state.json`. Keep stock capabilities separate from features that require custom firmware.
2. Search the repository for the model, its aliases, related apps or firmware, and the old claim. Check where the finding belongs even if the model is missing from a view. Review the following groups and any future views. Respect each file’s scope and leave unaffected files unchanged.

   | Area | Files to check |
   |---|---|
   | Instrument comparisons and specialist archives | `all-guitar.md`, `all-bass.md`, `all-vocal.md`, `single-guitar.md`, `single-bass.md`, `single-vocal.md` |
   | Effects, controls and hardware | `MULTI-EFFECTS.md`, `CREATIVE-EFFECTS.md`, `PITCH-SHIFTING.md`, `EXPRESSION-VOLUME.md`, `FOOTSWITCH-DISPLAYS.md` |
   | Firmware and editors | `FIRMWARE-UPDATES.md`, `CUSTOM-FIRMWARE.md`, `WEB-EDITOR.md`, `EDITOR-APP.md` |
   | Coverage, photos and navigation | `RESEARCH-GAPS.md`, `PHOTOS.md`, `photos/*.md`, `README.md`, related brand records |

3. Update the inputs for generated views, regenerate the affected outputs, and review the diff. Update hand-maintained lists and tables directly. Reconcile counts, links, platform checkboxes, version requirements, discontinued status and unresolved entries with the evidence. Remove resolved gaps while retaining historical sources. Only advance check dates for facts actually rechecked.
4. Verify agreement across the saved records, rendered views and research state before committing. Check affected rows and links manually where automated checks do not cover them.

For example, a newly verified browser editor belongs in `EDITOR-APP.md`. Remove the model from the unconfirmed list if applicable. Include it in `WEB-EDITOR.md` only when the unit itself serves the editor. If it requires custom firmware, link the required build and update `CUSTOM-FIRMWARE.md`. Keep app releases separate from device updates in `FIRMWARE-UPDATES.md`.

## Immediate commits and resumability

Research one model at a time. Commit its findings and all synchronized changes **before starting the next model**. If interrupted, inspect the latest commits, working tree and research state for incomplete synchronization before resuming. Count each distinct active model once, exclude archives, and preserve unresolved fields. Never create a GitHub workflow to automate any of this.

## Brand navigation order

Keep brand document sections and the README brand/model navigation in A–Z order with natural numeric model ordering. Run `make brand-sort-plan`, review the preview, then `make brand-sort-apply` after additions. Keep source evidence and qualifications intact; do not turn partial leads into active models. Use `make brand-sort-test`, `make research-verify`, and the comparison checks before committing.
