# MOOER multi-effects

[Custom firmware](../CUSTOM-FIRMWARE.md) for GE150 original, GE200 original, Prime M2.

Root-level canonical brand records. New evidence checked **2026-10-15**. All nineteen recorded MOOER models have root records below; technical verification and market discovery remain incomplete. Original legacy sources are retained. They are not new models and are not deleted by this addition. Unknown is `?`, not No.

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [Black Truck](#black-truck)
- [GE100 original](#ge100-original)
- [GE100 Pro](#ge100-pro)
- [GE100 Pro Li](#ge100-pro-li)
- [GE150 Max](#ge150-max)
- [GE150 Max Li](#ge150-max-li)
- [GE150 original](#ge150-original)
- [GE150 Plus](#ge150-plus)
- [GE150 Plus Li](#ge150-plus-li)
- [GE150 Pro](#ge150-pro)
- [GE150 Pro Li](#ge150-pro-li)
- [GE200 original](#ge200-original)
- [GE200 Plus](#ge200-plus)
- [GE200 Plus Li](#ge200-plus-li)
- [GE200 Pro](#ge200-pro)
- [GE200 Pro Li](#ge200-pro-li)
- [GE250](#ge250)
- [GE300](#ge300)
- [GE300 Lite](#ge300-lite)
- [GE1000](#ge1000)
- [GE1000 Li](#ge1000-li)
- [GS1000](#gs1000)
- [GS1000 Li](#gs1000-li)
- [Ocean Machine II](#ocean-machine-ii)
- [Ocean Machine original](#ocean-machine-original)
- [PE100](#pe100)
- [Prime M1](#prime-m1)
- [Prime M2](#prime-m2)
- [Prime P1](#prime-p1)
- [Prime P2](#prime-p2)
- [Prime S1](#prime-s1)
- [Red Truck](#red-truck)
<!-- brand-index ends -->

## Black Truck

<!-- firmware-pitch:MOOER::Black Truck begins -->
### Firmware and pitch audit — MOOER Black Truck

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2018 (announcement year). Manufacturer official presentation dated August 1, 2018 establishes announcement year, not first shipping day. Earlier June 22 reporting is a lead; exact first announcement/shipment remains unresolved. [launch 1](https://www.youtube.com/watch?v=secgRm1zsCM) |
| Firmware / latest verification | Not verified — Unverified. Checked product offers an owner manual, with no dated firmware package or update procedure located. Manual inventory lists analog audio/loop and DC connectors, no USB/MIDI; this alone does not prove non-updatability. No verified firmware date, so elapsed update span is not calculable. [firmware 1](https://www.mooeraudio.com/products/15.html) [firmware 2](https://device.report/m/0e6f76f0dc49b81fcdd04dca9e8535b2a05d099c7d2a2cf48613b6a72c8a7db1) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | No pitch algorithm documented in checked sources. Checked full effect inventory has no pitch-shift, octave or harmony algorithm. MOD offers tremolo, phaser and flanger; SPACE is delay/reverb. Tuner and modulation do not establish transposition. [pitch 1](https://device.report/m/0e6f76f0dc49b81fcdd04dca9e8535b2a05d099c7d2a2cf48613b6a72c8a7db1) [pitch 2](https://www.mooeraudio.com/products/15.html) |
| Pitch / preset recall | Five switch presets recall module on/off combinations only; effect parameter values cannot be saved. No pitch preset is documented. |
| Pitch / DSP resources | Analog COMP/OD/HI-GAIN/EQ plus digital MOD and SPACE. Six sections are not a DSP percentage. No pitch algorithm cost or CPU meter documented. |
| Pitch / qualifications | An external pitch pedal could be inserted in the serial loop; that is not built-in pitch processing. No independent hardware test. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Black Truck manufacturer product](https://www.mooeraudio.com/products/15.html) — Six sections, digital MOD/SPACE, analog/DC connections; manual-only download shown. (Product, specifications and download text read).
- [Manufacturer Black Truck English manual V01 mirror](https://device.report/m/0e6f76f0dc49b81fcdd04dca9e8535b2a05d099c7d2a2cf48613b6a72c8a7db1) — Effect inventory; five on/off-only presets; serial loop; no pitch algorithm or update procedure. Mirror May 18, 2018 timestamp is not firmware release evidence. (Original manual transcription read; matching Black Truck layout and manufacturer imprint).
- [MOOER BLACK TRUCK official presentation](https://www.youtube.com/watch?v=secgRm1zsCM) — Official August 1, 2018 presentation establishes announcement year, not first shipment. (Manufacturer-channel dated video metadata and description read).
- [Contemporaneous June 22, 2018 announcement report](https://www.gearnews.com/mooers-new-black-truck-revamps-the-red-truck-multi-effects-pedal/) — Earlier Black Truck public reporting; not a firmware release or exact first shipping proof. (Secondary date lead; technical classification relies on manufacturer sources).

<!-- firmware-pitch:MOOER::Black Truck ends -->

<!-- model-images:MOOER::Black Truck begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Black Truck powered-on top view**

[![MOOER Black Truck powered-on top view](images/mooer-black-truck-top-d50524ba25bf.jpg)](images/mooer-black-truck-top-d50524ba25bf.jpg)

[Image source](https://mooer.jp/products/blacktruck). Visually inspected powered-on face view, with illuminated tuner, rotary indicators and six footswitch rings. Slightly oblique near-overhead photograph; a strictly perpendicular overhead view remains pending.

**MOOER Black Truck rear ports**

[![MOOER Black Truck rear ports](images/mooer-black-truck-rear-e844f71a3554.jpg)](images/mooer-black-truck-rear-e844f71a3554.jpg)

[Image source](https://mooer.jp/products/blacktruck). Visually inspected complete rear: INPUT, FX LOOP SEND/RETURN, OUTPUT L(MONO)/R, PHONE with independent MIN/MAX level, DC IN 9V 1A and cable restraint. The existing manufacturer PHONES diameter conflict remains unresolved; connector appearance is not a calibrated measurement.

</details>
<!-- model-images:MOOER::Black Truck ends -->


Checked 2026-10-17; partial. Guitar multi-effects;ownership,bass/vocal suitability unverified.

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Expression | No analog EXP input in complete own-manual connector inventory; direct analog path fails. Integrated treadle/toe not listed. [Manufacturer-authored manual][BT-M] |
| K/F/B | **6 footswitches**:TAP plus1–5;rotary/button totals pending. EQ sliders and selectors counted separately. [Manual layout][BT-M] |
| Display | Mode/tuner display;published diagonal,color/touch unverified. [Manual layout][BT-M] |
| Processing / categories | **6 sections**:COMP,OD,HI-GAIN,EQ,MOD,SPACE. Analog dynamics/drive/EQ plus digital MOD/SPACE. MOD selects tremolo/phaser/flanger. SPACE selects delay,reverb,or both. Full simultaneous accounting pending. [Manual][BT-M] |
| Controls / compressor and EQ | COMP has its own on/off toggle;VOL/EQ/COMP controls. Graphic EQ has **5 frequency sliders plus level**,±18dB;PRE/POST changes placement relative to HI-GAIN. These sliders/toggles are not extra rotary knobs or footswitches. [Manual effect modules][BT-M] |
| Controls / SPACE | MIX/DECAY adjust reverb;LEVEL/FEEDBACK/TIME adjust delay. DLY/REV/DLY+REV selector;numeric time/decay limits unverified. [Manual effect modules][BT-M] |
| Live / tap targets | Switches1+2 select delay-only tap/red;2+3 MOD-only/blue;3+4 both/purple,the default. TAP held enters muted tuner;one TAP exits. These are control combinations,not extra effect blocks. [Manual Tap Tempo][BT-M] |
| Preset memory | **5 recallable presets store module on/off only;effect parameters cannot be saved**. Factory-filled subset unresolved. [Manual operation][BT-M] |
| Synth / acoustic | Dedicated synth/acoustic simulation unverified. |
| I/O | Quarter-inch input,2quarter-inch outputs,serial SEND/RETURN,3.5mm speaker-simulated direct/headphone output with independent level,DC. Balancing unresolved. [Product][BT-P]; [Manual][BT-M] |
| I/O / PHONES conflict | Connection prose says mono/stereo **¼-inch** PHONES cable;manual specifications and own product say **⅛-inch stereo**. Preserve discrepancy;physical corroboration pending. English introduction supports simultaneous cab-simulated and main outputs with separate direct level; Chinese connection text conflicts, as detailed below. [Manual connections/specifications][BT-M]; [Product][BT-P] |
| Power / battery / USB | **9VDC1A supply**,negative-inside wording;actual draw,barrel size,battery/USB operation unresolved. [Product][BT-P] |
| Dimensions / mass | **370D×96W×51Hmm;1.23kg**,as officially labelled. Axis inconsistency not silently normalized;size bin unresolved. [Product][BT-P] |
| IR / NAM / capture | Own Chinese product describes IR-based headphone cabinet simulation;user IR/native/converted NAM/capture import unverified. [Chinese product][BT-CN] |
| Editor / platforms | Editor/updater OS and USB/audio unverified. A direct output for computer connection does not establish USB interface. |
| I/O / manual language conflicts | CN describes TWEAK as mid-frequency gain; EN describes bass response. CN connection text says PHONES mutes SPEAKER OUT, whereas EN introduction explicitly permits simultaneous direct/main outputs. Actual behavior and revision equivalence remain unresolved. [Manufacturer manual EN/CN][BT-M] |
| Live / loop and reset | CN: switches 4+5 toggle the buffered FX LOOP; hold 4+5 during power-on to restore factory settings. [Manual CN][BT-M] |
| Controls / MOD subdivision | CN lists whole, half, quarter, eighth, triplet, sixteenth and X/random: seven rotary-selector patterns. [Manual CN][BT-M] |
| Controls / EQ frequencies | CN specifies 100/250/630Hz, 1.4/4kHz plus LEVEL. [Manual CN][BT-M] |
| Live / tuner qualification | EN specifies TAP to exit; CN also describes any footswitch exit. Neither section explicitly settles COMP/FX-loop preset recall scope. [Manual EN/CN][BT-M] |
| Live / routing | Serial loop between EQ and MOD;four-cable setup supported. EQ positions before/after HI-GAIN. Tap controls delay,MOD,or both. Looper/drums/scenes unverified. [Manual][BT-M] |
| Controls / rotary inventory, 2026-10-17 | **20 rotary controls**, counted from manufacturer manual text: COMP3 + OD3 + HI-GAIN4 + MOD4 (including rhythm selector) + SPACE5 + PHONES level1. **6 footswitches**, **6 EQ sliders**, **6 toggle selectors** (COMP,GATE,MID,PRE/POST,MOD type,SPACE type). Separate push-button total remains unverified. Resolves earlier rotary-total gap; not a new visual count. [Manual effect modules/connections][BT-M] |
| I/O / impedances, 2026-10-17 | Manufacturer manual technical parameters: **input2 MΩ**, **main output100 Ω**, **headphones50 Ω**. SEND/RETURN impedances remain unknown. These ratings do not establish balanced outputs or settle the retained PHONES-size/language conflict. [Manual technical parameters][BT-M] |

### Separate IDR hardware offers

Used/new condition-confirmed offers not established. Checked2026-10-17:indexed historical asks,not live stock/checkout.

| Condition | Evidence | Source |
|---|---|---|
| Unverified | **Rp3.716.400**,crossedRp4.890.000,Melodia Musik Roland Store JKT,shop30194339/item44224053987,Kota Jakarta Selatan;three-month crawl,24%label. | [Item][BT-O1] |
| Unverified; newer indexed item-page observation | **Rp3.948.675**, crossed Rp4.890.000,19% label; same Melodia shop30194339/item44224053987,Kota Jakarta Selatan. Opened2026-10-17;reader reports last-week crawl,while search result retains older Rp3.716.400. No condition,selected variant,bundle or checkout stock confirmed; delivery text and late-delivery voucher are conditional claims,not extra discounts to subtract. | [Same item][BT-O1] |
| Unverified | **Rp3.850.000**,V Musik Central,shop29988284/item28824194734,Kota Depok;two-month crawl. | [Item][BT-O2] |
| Unverified | **Rp3.850.000**,Vin's Music Store,shop31173885/item27123480418,Kota Depok;four-month crawl,Jun4arrivaltext. | [Item][BT-O3] |


### Black Truck — manufacturer digital specification, 2026-10-18

| Field | Finding / qualification |
|---|---|
| Processing / published digital format | [MOOER Chinese product](https://cn.mooeraudio.com/product/11.html) specifies **44.1kHz sampling and24-bit precision**. It does not separately name ADC,DAC orinternal accumulator resolution. Analog COMP/OD/HI-GAIN/EQ remain distinct from digital MOD/SPACE;this is not a USB-audio specification. |
| Live / tuner specification | Same primary page advertises **±0.1cent tuner sensitivity**. Preserve as manufacturer specification,not measured accuracy under every condition. |
| Power / adapter qualification | Chinese specification says **9V DC adapter≥1000mA**;English page says9V1A. These are supply ratings,not measured current consumption. Existing polarity wording,barrel-size andbattery/USB gaps remain. |

Text inspection only. The newly retrieved page does not resolve retained EN/CN PHONES routing orsize conflicts. No downloads orinstallations.

### Black Truck — direct-expression screening (2026-10-28)

[Exact manufacturer-authored manual][BT-M], Connections and Operation Modes: input, FX loop, outputs, PHONES and DC inventory has no analog EXP socket. **Fails direct analog expression-volume path**. Independent PHONES level is hand-operated; it does not establish external volume assignment. Five direct switches recall bypass combinations only, not parameter values or sequential preset up/down. Existing370D×96Wmm labels remain;370mm exceeds preference whichever orientation. Preserve PHONES diameter and EN/CN routing conflicts. Pedal position/endpoints N/A; separate attenuation/bypass/tail/recorded-loop coverage unknown. No hardware test or sibling specification transfer.

<!-- comparison evidence ends -->

Variant,bundle/adapter/case inclusion,working state,authenticity,warranty,shipping/tax,voucher and current stock unresolved. No used/new status inferred from Mall badges or seller activity.

Own product popup names Black_Truck_Manual.pdf but browser Download click returned product page without PDF URL. Manufacturer-authored mirror has exact Black Truck identity and matching six-section/loop-switcher introduction;current official revision equivalence unverified. Generated FAQ/ASIN guide not used. No download or visual inspection.

[BT-P]: https://www.mooeraudio.com/products/15.html
[BT-CN]: https://cn.mooeraudio.com/product/11.html
[BT-M]: https://manualzz.com/doc/68316423/mooer-black-truck-combined-pedals-owner-s-manual
[BT-O1]: https://shopee.co.id/Mooer-Black-Truck-6-in-1-Compressor-Overdrive-Distortion-EQ-Modulation-Delay-Reverb-Guitar-Multi-Effect-Pedal-i.30194339.44224053987
[BT-O2]: https://shopee.co.id/mooer-black-truck-combined-compressor-overdrive-distortion-eq-modulation-delay-reverb-pedal-i.29988284.28824194734
[BT-O3]: https://shopee.co.id/mooer-black-truck-combined-compressor-overdrive-distortion-eq-modulation-delay-reverb-pedal-i.31173885.27123480418

## GE100 original

<!-- firmware-pitch:MOOER::GE100 original begins -->
### Firmware and pitch audit — MOOER GE100 original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2015 (manufacturer retrospective). Manufacturer’s newer Pro-family page explicitly dates the original GE100 release to 2015. Exact first announcement/shipment day unresolved; Pro-family launch is separate. [launch 1](https://www.mooeraudio.com/products/244.html) |
| Firmware / latest verification | Not verified — No public firmware located. No original-GE100 device firmware package/version history located in checked manufacturer pages. Current GE100 Pro software is for different hardware; manual revision/upload dates are not firmware releases. Updateability itself remains unverified. [firmware 1](https://www.mooeraudio.com/product/GE100-168.html) [firmware 2](https://www.mooeraudio.com/Downloads.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Manual documents OCTAVE UP and OCTAVE DOWN pitch pedal assignments. MOD includes a Pitch effect described as periodically changing pitch; do not assume it provides arbitrary fixed transposition or intelligent harmony. Input polyphony not specified. [pitch 1](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=13) [pitch 2](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=22) [pitch 3](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=25) [pitch 4](https://www.mooeraudio.com/product/GE100-168.html) |
| Pitch / preset recall | 80 factory and 80 user patches. Pedal settings can be stored in a user patch, including the octave pitch assignments. Physical pedal position and across-preset held-position behavior untested. |
| Pitch / DSP resources | Eight modules with one selected effect type per module. MOD Pitch replaces other MOD choices. Octave pedal assignments are documented separately; their exact internal DSP allocation and simultaneous combination with MOD Pitch are unresolved. No numerical pitch CPU percentage located. |
| Pitch / qualifications | Original GE100 only; no GE100 Pro or GE1000 pitch algorithms, USB updating or polyphonic claims transferred. No hardware measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE100 Pro family — original GE100 history](https://www.mooeraudio.com/products/244.html) — Explicitly states original GE100 was released in 2015; newer Pro hardware is separate. (Manufacturer retrospective paragraph read).
- [MOOER original GE100 product](https://www.mooeraudio.com/product/GE100-168.html) — Eight modules, 66 effect types and 80 factory/80 user presets; no original firmware package located. (Manufacturer exact-model page read).
- [MOOER download centre](https://www.mooeraudio.com/Downloads.html) — GE100 Pro listed as separate product; no original-GE100 firmware established by this page. (Manufacturer catalogue read; current first page).
- [GE100 Owner’s Manual — printed p12](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=13) — Octave Up/Down pitch assignment and user-patch storage; not a polyphony specification. (Manufacturer-authored mirrored manual text read).
- [GE100 Owner’s Manual — printed p21](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=22) — One effect type per module; eight simultaneous modules maximum. (Manufacturer-authored mirrored manual text read).
- [GE100 Owner’s Manual — printed p24](https://www.manualslib.com/manual/4146542/Mooer-Ge100.html?page=25) — MOD inventory includes Pitch with periodic pitch-change description; fixed harmony behavior not established. (Manufacturer-authored mirrored manual text read).

<!-- firmware-pitch:MOOER::GE100 original ends -->

<!-- model-images:MOOER::GE100 original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER original GE100 powered controls**

[![MOOER original GE100 powered controls](images/mooer-ge100-original-top-211ae38c92ec.jpg)](images/mooer-ge100-original-top-211ae38c92ec.jpg)

[Image source](https://karesusuki1991.seesaa.net/article/MOOER-GE200.html). Visually checked: original GE100, complete powered-on control surface with orange P80 ELE DIST display and illuminated indicators. Near-overhead view has slight perspective; exact orthographic top-down photograph remains pending. Source article discusses GE200 but this pictured unit is visibly GE100.

**MOOER original GE100 rear connections**

[![MOOER original GE100 rear connections](images/mooer-ge100-original-rear-00a87ee989e3.jpg)](images/mooer-ge100-original-rear-00a87ee989e3.jpg)

[Image source](https://www.gear4music.com/Guitar-and-Bass/Mooer-GE100-Multi-Effects-Processor/2A79). Visually checked: original GE100 complete rear connection panel, showing INPUT, shared OUTPUT/PHONES, AUX IN and DC9V 300mA inlet. Recessed dark labels have low contrast but are readable; no separate headphone socket shown.

</details>
<!-- model-images:MOOER::GE100 original ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE100-ORIGINAL source begins -->

Checked **2026-10-14**. **Partial new model**, not GE100 Pro/Pro Li. [Official product page][MOOER-GE100-ORIGINAL-P], [manufacturer-authored manual][MOOER-GE100-ORIGINAL-M], and the [official dimensions image][MOOER-GE100-ORIGINAL-I] establish the technical baseline. Manual printed pp.9–10 and 21–25 were visually inspected.

| Field | Established / unknown |
|---|---|
| Expression | Built-in; no external expression connector in the complete panel inventory; toe-switch details ? |
| Controls | **2 rotary /2 footswitches /6 buttons**; push-encoder counted once |
| Display | Graphical LCD; **diagonal, monochrome/color and explicit touch specification ?**. Black-and-white manual artwork alone does not prove monochrome hardware |
| Dimensions / weight | **230×140×60 mm; 730 g excluding batteries**; medium |
| Processing | **8 fixed-order simultaneous modules, 66 types**; see count reconciliation below |
| Presets | **80 factory +80 user** |
| Acoustic / synth | **2 acoustic simulators**, Acoustic A/B, within DS; synth ? |
| Ports | ¼-inch mono input; one ¼-inch stereo output/shared headphones; ⅛-inch aux; DC; **no USB** in panel inventory |
| Power | **9 V center-negative, 300 mA adapter**, or **4 AA**; no USB powering |
| IR / NAM | No digital file-import connection/loader established; no user-IR or NAM capability documented |
| Apps | No computer/mobile editor connection documented |
| Extras | **180 s looper; 40 drum rhythms +10 metronome patterns**; chord/scale dictionary |

### Category choices

| FX | DS | AMP | NS | EQ | MOD | DLY | REV |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 23 | 7 | 1 | 1 three-band EQ | 11 | 6 | 7 |

The eight counts sum to **66**. The three EQ frequency bands are parameters of one EQ, not three independent algorithms. DS includes two acoustic simulators; the manufacturer's “23 drive sounds” wording is broader than literal distortion-only effects. Manual baseline, not a claim of an independently tested sound library.

### Shopee Indonesia

**Rp1.399.000** retail indexed ask, [calimanz listing][MOOER-GE100-ORIGINAL-S1]; stock/condition details unconfirmed. Separate **Rp995.000 sold-out** retail ask, [MICKEY MOUSE SHOP][MOOER-GE100-ORIGINAL-S2]. These are not an active used-to-new range. An [explicit 2ND/TERJUAL listing][MOOER-GE100-ORIGINAL-S3] was found, but no supported amount was retrieved; **used IDR remains ?**. Delivery, accessories and authenticity are not independently verified.

[MOOER-GE100-ORIGINAL-P]: https://www.mooeraudio.com/product/GE100-168.html
[MOOER-GE100-ORIGINAL-M]: https://d1aeri3ty3izns.cloudfront.net/media/34/342336/download_342336.pdf
[MOOER-GE100-ORIGINAL-I]: https://omo-oss-image.thefastimg.com/portal-saas/new2022113010221252588/cms/image/46073859-6c79-415e-8ad7-83bab4104939.png
[MOOER-GE100-ORIGINAL-S1]: https://shopee.co.id/MOOER-GE100-Guitar-Pedal-Multi-effects-Processor-with-Loop-Recording-i.33671970.9916453442
[MOOER-GE100-ORIGINAL-S2]: https://shopee.co.id/Efek-Gitar-Multi-MOOER-GE100-Guitar-Multi-Effects-Pedal-i.19700013.20775795456
[MOOER-GE100-ORIGINAL-S3]: https://shopee.co.id/MOOER-GE100-GUITAR-MULTI-EFFECT-PROCESSOR-%282ND%29-i.82606334.52805359510

**Next:** primary display specifications and reliable live used/new prices. Do not import newer GE100 Pro-family screen, software or capture features into this original model.
<!-- MOOER-GE100-ORIGINAL source ends -->

### GE100 original — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **External expression / toe** (Built-in expression): No socket / toe ?
- **K/F/B** (Built-in expression): 2/2/6
- **Dimensions; weight** (Built-in expression): 230×140×60; 730 g excl. batteries
- **Size** (Built-in expression): Medium
- **Used IDR** (Built-in expression): ?
- **Retail IDR observation** (Built-in expression): Rp1.399.000; separate Rp995.000 **sold-out** ask
- **Display type** (2. Displays): Graphical LCD
- **Diagonal** (2. Displays): ?
- **Monochrome / color** (2. Displays): ?; monochrome manual artwork is insufficient
- **Touch** (2. Displays): ?
- **Simultaneous stages; categories / choices** (3. Processing, presets and loading): 8 fixed-order; **66 = FX10 +DS23 +AMP7 +NS1 +EQ1 +MOD11 +DLY6 +REV7**
- **Preset storage** (3. Processing, presets and loading): 80 factory +80 user
- **Acoustic simulation / synth** (3. Processing, presets and loading): **2 acoustic simulators in DS** / synth ?
- **IR / NAM** (3. Processing, presets and loading): No digital import connection/loader documented
- **Physical ports, excluding DC input** (4. Audio/control connections): ¼-inch mono input; one ¼-inch stereo output/shared phones; ⅛-inch aux; **no USB** in complete panel inventory
- **Power / batteries** (5. Power, software and practice/live features): **9V center-negative/300mA adapter or4AA**; no USB
- **Configuration apps** (5. Power, software and practice/live features): No editor connection documented
- **Other documented functions** (5. Power, software and practice/live features): 180 s looper;40 rhythms+10 metronomes; chord/scale dictionary

Sources: [effects/findings/2026-10-14-mooer-ge100.md](MOOER.md#ge100-original)<!-- historical-link:mooer-001 -->, [effects/shopee-multifx.md](../research-state.json)<!-- historical-link:mooer-002 -->. No legacy file was deleted.

### GE100 original — additional indexed IDR observations

Checked 2026-10-19; exact GE100 hardware titles, not Pro variants. Direct item opens returned cache misses; these are search-index observations, not live stock or completed sales. Historical asks above remain preserved.

| Field | Indexed evidence / qualification |
|---|---|
| IDR condition-unverified ask | **Rp1.225.000**, [Chemonk_Shop, shop75661562/item27964193642](https://shopee.co.id/Efek-Gitar-MOOER-GE-100-GE100-GE-100-Guitar-Pedal-Effects-Processor-i.75661562.27964193642), Jakarta Selatan; index crawled last month. New/used condition, actual stock, included accessories, warranty and voucher applicability unverified. |
| IDR sold-out ask | **Rp675.000**, [Pedal Monk, shop808382190/item41623693187](https://shopee.co.id/Mooer-GE-100-Efek-Gitar-i.808382190.41623693187), Surakarta; index crawled four months ago, explicitly Habis. Condition unverified; not an available offer or verified used price. |
| IDR rejected lead | [novvitastore, shop1648200260/item54959764886](https://shopee.co.id/Efek-Gitar-MOOER-GE-100-GE100-GE-100-Guitar-Pedal-Effects-Processor-i.1648200260.54959764886) shows Rp234.550 with voucher and unavailable service; unresolved variation/authenticity/condition. Excluded from qualified hardware pricing. |

Used and new channels remain unverified; no price range inferred from mixed-condition, sold-out or unresolved offers.

## GE100 Pro

<!-- firmware-pitch:MOOER::GE100 Pro begins -->
### Firmware and pitch audit — MOOER GE100 Pro

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2026-05-26 (manufacturer presentation index proxy). Official Legacy Meets Innovation presentation dated May 26, 2026; introduction proxy, not verified first shipment. Earlier May 7/18 teasers and later June 2 overview are separately indexed; September database page date is not launch. [launch 1](https://www.effectsdatabase.com/model/mooer/ge100/pro) [launch 2](https://www.youtube.com/watch?v=hrhdq3RxxAA) |
| Firmware / latest verification | 2.0.0 — Latest verified. The GE100 Pro firmware is explicitly 2.0.0. The English changelog dates the update December 18 and the Chinese one December 21, 2026. The exact day is unresolved. MOOER Cloud 2.0.0 is a separate app release. Back up presets using the previous desktop editor before updating. [firmware 1](https://www.mooeraudio.com/Downloads_xq/12.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/10.html) [firmware 3](https://www.mooeraudio.com/news/32.html) |
| Firmware / release date | 2026-12 (month precision) |
| Firmware / release-to-update duration | 0.52–0.60 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. V02 manual printed pp75–76 lists MODULATION 9 Pitch Shift, 10 Detune and 26 Octave. Descriptions do not specify polyphonic/monophonic handling, interval endpoints or fully wet transposition. User listening report retained separately below. Firmware 2.0.0 revises Pitch Shift in the Mod category. MOOER reports less distortion and fewer phase artifacts in Pitch Shift. The November 20 listening report predates this update. Sound at −6 and +6 semitones on 2.0.0 remains untested. [pitch 1](https://www.mooeraudio.com/news/32.html) [pitch 2](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_100_Pro___Pro_Li_Manual_EN.pdf) [pitch 3](https://www.mooeraudio.com/products/244.html) |
| Pitch / preset recall | 150 slots. Rendered SAVE instructions retain edited parameters to a chosen slot/name. Preset pitch use functionally confirmed by user; exact saved settings and held-pedal recall unverified. |
| Pitch / DSP resources | Rendered V02 printed p18 distinguishes nine effect module categories from ten available chain blocks. Modules can be placed in those blocks; exact repeat/overload limits and isolated Pitch Shift DSP percentage not established. Nine categories are not a measured CPU load or a nine-position ceiling. |
| Pitch / qualifications | User report 2026-11-20: transposition works, but sound at −6/+6 semitones is unacceptable compared with XS-100; firmware/settings/test method unspecified. Earlier +2-use-case confirmation remains history, not a new quality endorsement. No ownership inferred. Manufacturer V02 PDF SHA256 83e40742d0f19002b94c7bd9c676f707445270926faecf655af53672b1d5fb5d; rendered processing/SAVE/pitch pages inspected because extracted text is garbled. No independent hardware measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware and Pitch Shift release notes checked 2027-01-01. Preset and resource evidence retains its earlier scope. No new listening test or hardware measurement was performed.

Earlier firmware evidence as of 2026-11-22 · Current manufacturer package MS_For_GE100_Pro 1.3.3 has changelog date 2026-08-20. Device firmware payload/version not independently inspected, so that associated software date is not assigned as verified device-firmware release. English notes say disabling expression resets its assigned parameter to default; Chinese notes broadly describe sensitivity/smoothing. Both mention NAM A2, Chinese explicitly conversion. Cloud 1.7.0 Transpose & Speed is song-stem playback/export, not live-guitar pitch proof. Driver and September upload dates are separate.

Sources checked:

- [MOOER GE100 Pro firmware and editor downloads](https://www.mooeraudio.com/Downloads_xq/12.html) — The December 18 Studio entry explicitly identifies firmware 2.0.0. The Cloud entry is dated December 21. Windows 10 and macOS 13 are the listed minima. (checked 2027-01-01).
- [MOOER GE100 Pro Chinese firmware history](https://cn.mooeraudio.com/Downloads_xq/10.html) — The December 21 entry explicitly names device firmware 2.0.0 and the Studio package. The date differs from the English notes. (checked 2027-01-01).
- [MOOER GE100 Pro 2.0.0 feature guide](https://www.mooeraudio.com/news/32.html) — Pitch Shift processing, CTRL, EXP limits and direction, mobile NAM conversion, computer import levels and the backup procedure. No exact Pro Li version is specified. (checked 2027-01-01).
- [GE100 Pro official-video publication index](https://www.effectsdatabase.com/model/mooer/ge100/pro) — May 7/18 teasers, May 26 presentation and June 2 overview; page creation is later. (Exact-model official-channel rows read).
- [MOOER GE100 Pro Legacy Meets Innovation](https://www.youtube.com/watch?v=hrhdq3RxxAA) — May 26, 2026 presentation; first shipment unknown. (Official-channel indexed publication and description read).
- [GE100 Pro English support downloads](https://www.mooeraudio.com/Downloads_xq/12.html) — 1.3.3 bundle associated August 20; expression default-return; Cloud pitch is separate. (Manufacturer current package list and changelog read).
- [GE100 Pro Chinese support downloads](https://cn.mooeraudio.com/Downloads_xq/10.html) — 1.3.3 August 20 software entry, NAM A2 conversion and expression changes. (Manufacturer current package list and changelog read).
- [GE100 Pro/Pro Li Owner’s Manual V02 September 9, 2026](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_100_Pro___Pro_Li_Manual_EN.pdf) — Printed p18 ten chain blocks/nine categories; p22 SAVE; pp75–76 pitch inventory. (Original PDF fetched and selected pages rendered/visually read; text garbling noted).
- [GE100 Pro/Pro Li manufacturer product](https://www.mooeraudio.com/products/244.html) — 150 preset slots and separate hardware editions. (Manufacturer product/specification body read).

<!-- firmware-pitch:MOOER::GE100 Pro ends -->

<!-- model-images:MOOER::GE100 Pro begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE100 Pro powered-on top view**

[![MOOER GE100 Pro powered-on top view](images/mooer-ge100-pro-top-919e803ff307.jpg)](images/mooer-ge100-pro-top-919e803ff307.jpg)

[Image source](https://deathcloud.com/products/mooer-ge100-pro). Straight overhead white standard GE100 Pro, explicit non-Li branding, full expression pedal, three footswitches and illuminated 06B Tri rect Ambie screen/ambient strip. Retailer gallery serves the exact standard edition; Li images on the same page are separate.

**MOOER GE100 Pro rear ports**

[![MOOER GE100 Pro rear ports](images/mooer-ge100-pro-rear-1a478495f91c.jpg)](images/mooer-ge100-pro-rear-1a478495f91c.jpg)

[Image source](https://deathcloud.com/products/mooer-ge100-pro). Angled full rear view, all labels readable: INPUT, OUTPUT L/R, PHONES, USB-C data/audio marked USB, separate USB-C power marked 5V 2A, and ON/OFF slide switch. No DC barrel, analog AUX, XLR, FX loop, external EXP or dedicated physical MIDI shown. USB functions follow manufacturer documentation.

</details>
<!-- model-images:MOOER::GE100 Pro ends -->


<!-- comparison evidence begins -->

Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

### GE100 Pro — consolidated technical and market observations

Updated through2026-11-04. These tables retain the later field corrections; the separately preserved original below records the earlier unknowns and dated access limitations. Follow-up sections qualify exact revisions and current applicability.

| Required field | Evidence / unknown |
|---|---|
| Expression | [Firmware 2.0.0](https://www.mooeraudio.com/news/32.html) adds adjustable EXP minimum, maximum and direction. Built-in, assignable volume/effect control. External EXP socket absent from the complete documented connector list; toe activation confirmed in the [full-manual follow-up](#ge100-pro--full-manual-volume-and-output-routing-qualifications) [MOOER-GE100-PRO-Q] |
| Knobs / footswitches / buttons | **2 / 3 / 6**, counted from the manufacturer's enumerated panel description: SELECT/MASTER and CHAIN; A/B/C; SAVE, TAP, SYSTEM, RHYTHM, HOME, EXP. Encoder presses not counted again; rear power switch separate. A+B and B+C are combinations, not additional footswitches [MOOER-GE100-PRO-Q] |
| Screen | **3.5-inch color**. Explicit touchscreen specification **?**; knob navigation is not conclusive negative evidence [P,Q] |
| Dimensions / weight | Published **255.7 × 144 × 53.5 mm; 760 g**. Width/depth labels and maximum pedal-up height not established in retrieved text. Fails the200×140 compact test in either horizontal orientation; strict medium/large classification remains pending axis confirmation [MOOER-GE100-PRO-P] |
| Blocks / library | **9 modules**; flexible order and repeated module loading advertised. Page says **200+** in specifications and **240+** in introduction, not an exact counted library. April2026 appendix counts246 filled entries separately from40 empty sample positions; see [revision-qualified census](#ge100-pro--april-manual-library-and-import-capacity). Detailed simultaneous/DSP exceptions **?** [MOOER-GE100-PRO-P] |
| Categories / choices | Published material establishes drive, preamp, cabinet and a broader effects library; April2026 per-category counts documented in the [appendix census](#ge100-pro--april-manual-library-and-import-capacity); current installed library unverified. Manufacturer appendix takes precedence over retailer counts; earlier unread-list qualification is superseded by the dated census [P,Q] |
| Presets | **150 locations =50 banks×3**; saving supported. Factory-filled versus dedicated factory/user split **?**; not150+150 [P,Q] |
| Synth / acoustic sim | Pitch Shift, Detune, Octave and special processing documented in the [appendix census](#ge100-pro--april-manual-library-and-import-capacity); dedicated tracking synth/acoustic simulator remain unverified |
| Footswitches / CTRL | [GE100 Pro 2.0.0](https://www.mooeraudio.com/news/32.html) adds CTRL assignments for pitch shift, volume, wah and effect switching. Hold the active preset switch to configure module switching. Independent semitone values per switch and gapless changes remain unverified. |
| Pitch / preset transposition | **Transposition works, but the user rejects its sound at −6 and +6 semitones compared with XS-100, 2026-11-20.** This later listening report supersedes the earlier overall suitability claim while retaining the original +2-use-case confirmation. Manufacturer V02 independently documents MODULATION 9 Pitch Shift and preset saving. Other settings, firmware, complete interval endpoints and test method remain unspecified; no named polyphonic algorithm, purchase or ownership is inferred. [User reports and earlier documentation limits](#ge100-pro--saved-pitch-shift-verification) |
| Audio connections | 1×¼-inch unbalanced mono input; 2×¼-inch unbalanced mono L/R outputs; 1×3.5mm stereo headphones. No XLR/mic, analog aux, FX-loop or DIN/TRS MIDI socket in the complete quick-guide connector inventory [MOOER-GE100-PRO-Q] |
| USB | **Two USB-C ports**: audio/data/editing, and separate power input. Mobile recording/playback documented; exact audio channels, USB-MIDI and loopback details **?** [MOOER-GE100-PRO-Q] |
| Power / battery | **5V/2A USB-C power**, external power model; no internal Li battery. The Pro Li battery specification does not belong to this record.2A is the published supply requirement, not measured draw. Barrel-plug polarity N/A [P,Q] |
| IR | Third-party **WAV,44.1kHz,24-bit,512 samples**. April2026 manual:20 shared GIR/third-party IR positions (68–87); current capacity unverified [MOOER-GE100-PRO-P] |
| NAM / proprietary formats | [The 2.0.0 guide](https://www.mooeraudio.com/news/32.html) describes importing and converting .nam files in MOOER Cloud, then syncing to the device. Desktop imports gain level matching. **NAM A2 conversion**, explicitly in manufacturer's August2026 availability table; native A2 not claimed. MNRS2.0 support separate. Exact supported conversion architectures, minimum matching firmware and onboard capture ability **?** [N,P] |
| Editor platforms | MOOER Studio: **Windows10+ / macOS13+** [MOOER-GE100-PRO-D]. MOOER Cloud: **iOS**, developer lists GE100 Pro; current App Store requires **iOS15.6+** [MOOER-GE100-PRO-A]. Android app published by MOOER [MOOER-GE100-PRO-G]; current minimum Android version **?**. Linux editor not established |
| Practice / stage | **80-second stereo looper;40 drum grooves+10 metronome patterns**, tuner, Bluetooth backing audio [MOOER-GE100-PRO-Q]. Conditional copied-preset spillover documented in the [full-manual follow-up](#ge100-pro--full-manual-volume-and-output-routing-qualifications); scenes, preset gap and independent latency measurements **?** |

| Condition / market | Amount | Qualification |
|---|---:|---|
| Shopee retail listing, detailed condition unknown | **Rp2.103.300** | LOBAJET, shop70636842/item54064319398 [MOOER-GE100-PRO-S1], indexed page. Earlier repository evidence gave Rp3.019.000 and voucher wording; the current excerpt does not resolve base versus conditional price. **Not a verified active lower bound**. **2026-11-04:** direct two-month cache explicitly says **Dengan Voucher**;eligibility,base price,current condition/stock andcheckout remain unknown;see dated follow-up below |
| Shopee preorder, detailed condition unknown | **Rp5.729.000** | SakaSentosa_77, shop1807023911/item50560296600 [MOOER-GE100-PRO-S2], explicitly30-day preorder; selected variant/region, accessories and delivered cost unverified |
| Indonesian retailer, historical | **Rp1.750.000** | GP Music white model, explicitly sold out [MOOER-GE100-PRO-R] |
| Used | **?** | No condition-verified used quote obtained |




### GE100 Pro — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and display): **2/3/6**
- **External expression / toe switch** (Hardware, expression and display): No EXP socket in complete guide; toe ?
- **Published dimensions, mm; weight** (Hardware, expression and display): **255.7×144×53.5;760g**
- **Size classification** (Hardware, expression and display): Not compact; W/D labels pending for medium/large bin
- **Display** (Hardware, expression and display): **3.5-inch color; touch ?**
- **Blocks and category choices** (Processing, memory and loading): **9 modules**, reorder/repeat advertised; exact DSP exceptions ?. Manufacturer **200+/240+** wording not reconciled; category subtotals ?
- **Presets** (Processing, memory and loading): **150=50×3**; factory/user split ?
- **IR / NAM / proprietary models** (Processing, memory and loading): User WAV **44.1kHz/24-bit/512 samples**, capacity ?; **NAM A2 conversion**, MNRS2.0 separate
- **Synth / acoustic simulator** (Processing, memory and loading): Specific algorithms ?
- **Audio and control ports** (Ports, power and software): Mono1/4-inch input;2×1/4-inch unbalanced out;3.5mm stereo phones;**2 USB-C: data/audio and power**. No XLR/mic,analog aux,FX loop or DIN/TRS MIDI in complete guide
- **Power / battery** (Ports, power and software): **5V/2A USB-C**; no internal Li battery
- **Configuration and recording** (Ports, power and software): MOOER Studio **Win10+/macOS13+**; Cloud iOS/Android. USB recording/playback; channels ?
- **Practice/live** (Ports, power and software): **80s stereo looper;40 grooves+10 metronomes**, tuner,Bluetooth audio
- **Used IDR** (Separate IDR evidence): ?
- **Shopee retail/indexed evidence** (Separate IDR evidence): **Rp2.103.300**, LOBAJET; earlier snippet/voucher discrepancy unresolved. Separate **Rp5.729.000**,30-day preorder
- **Separate local retailer / qualification** (Separate IDR evidence): GP Music **Rp1.750.000 sold out**. Do not combine conditional,preorder and historical amounts

Sources: [effects/findings/2026-10-14-mooer-ge100-pro.md](MOOER.md#ge100-pro)<!-- historical-link:mooer-009 -->, [effects/shopee-multifx-4.md](../research-state.json)<!-- historical-link:mooer-010 -->. No legacy file was deleted.

### Preserved fourth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Findings commit** (Immediate model commits): `e048a3c9f0e4b1ff77023757ee3730604487e4d6`

[Original shared source](../research-state.json)<!-- historical-link:mooer-011 -->,retained pending complete navigation/provenance audits.

### GE100 Pro — versioned expression, practice and offer qualifications

Checked **2026-11-04**, [exact manufacturer download/release page](https://www.mooeraudio.com/Downloads_xq/12.html). Page creation2026-09-01 is distinct from its individual release dates;package labels do not establish installed firmware.

| Field | Evidence / qualification |
|---|---|
| Expression / release behavior | **MS_For_GE100_Pro1.3.3,2026-08-20:** disabling expression returns its assigned parameter to the default. The note doesnot define that default,zero-volume behavior,held-position recall orglobal assignment. |
| Loading / A2 release scope | Same1.3.3 notes add **NAM A2** support. Retain the separately documented **conversion** path;this doesnot establish native execution,all A2 architectures,onboard capture orPro Li equivalence. |
| Looper / drums and persistence | **1.3.0,2026-04-27:** first-recording count-in when drums are enabled;drum parameters persist after power-off andBPM no longer resets. This doesnot prove saved loops. Notes also fix volume-pedal/Bluetooth playback issues andCAB SIM THRU indication;exact failure conditions unspecified. |
| Editor / historical fixes | **1.3.2,2026-06-12:** improves editor-triggered preset switching andtuner detection atA4=440–450Hz;fixes Bluetooth noise. These are release claims,not measured gapless switching ortracking performance. |
| Price / conditional exact Shopee recheck | **Rp2.103.300,with voucher** explicitly shown by [LOBAJET70636842/54064319398](https://shopee.co.id/MOOER-GE100-Pro-AI-Powered-Multi-Effects-Processor-Amp-Modeler-i.70636842.54064319398),KotaJakartaBarat,two-month cache. Eligibility,base price,condition,stock,variant,regional hardware,bundle,warranty,shipping/tax andcheckout unknown. Same-day delivery andlate compensation are not stock proof oradditional discounts. EarlierRp3.019.000 observation remains unreconciled. |

No package downloaded ordevice operated. Older sources andunknown current category/IR/USB/display specifications remain;no Pro Li field oractive membership changed.


### GE100 Pro — full-manual volume and output-routing qualifications

Checked **2026-11-04** against the manufacturer-authored shared GE100 Pro/Pro Li [V01_2026.04.24 manual](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE100_Pro-_Pro_li_Manual_EN_V01_2026.04.24.pdf), printed pp28,36–38 (PDF30,38–40). Embedded-font text was statically decoded by adding31 to extracted character codes1–95; unresolved glyphs were preserved. No PDF images, package download or hardware test used.

| Field | Exact-model evidence / qualification |
|---|---|
| Expression / toe and volume | Toe switch activates assigned-effect expression. **EXP VOL ON** instead provides global output-volume control while expression mode is disengaged (EXP LED off), with MIN/MAX endpoints. This is the built-in treadle, not external EXP support. The paragraph also instructs saving preset settings; cross-preset persistence, bypass/headphone/tail/looper coverage and pedal-position recall remain unverified. |
| USB / routing | OTG supports stereo mobile recording/playback; full host-channel inventory, MIDI and loopback remain unverified. CAB SIM THRU independently bypasses left/right cabinet processing across line outputs, headphones and OTG. Unequal L/R settings force CAB to the chain end. |
| Practice / spillover | Delay/reverb tails require SYSTEM SPILL-OVER plus switching between a preset and its saved copy, allowing block toggles/parameter edits. This is conditional, not arbitrary-preset spillover or proof of gapless switching. |

Shared-manual battery instructions explicitly concern Pro Li and are not transferred here. At this checkpoint IR capacity and category census were unresolved; the April-manual census below now documents their historical values. Touchscreen and dimension-axis labels remain unresolved.

### GE100 Pro — April manual library and import capacity

Checked **2026-11-04** in the manufacturer-authored [V01_2026.04.24 manual](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE100_Pro-_Pro_li_Manual_EN_V01_2026.04.24.pdf), printed pp63–80 (PDF65–82). Static font decoding as documented above; this is a historical appendix census, not a current-firmware or installed-content certification.

| Field | Revision-qualified evidence |
|---|---|
| Categories / choices | PRE15; DRIVE35; AMP72 filled+20 empty (73–92); CAB67 filled+20 empty (68–87); EQ6; NOISE REDUCTION3; MODULATION27; DELAY12; REVERB9. Calculated sum: **246 filled category entries**, excluding40 empty import positions. Repeated algorithms across categories are not deduplicated; these are choices, not simultaneous blocks. Earlier200+/240+ marketing wording retained. |
| IR / sample capacity | CAB68–87 provides **20 shared GIR/third-party IR positions**, not20 of each. AMP73–92 provides20 GNR positions. Historical capacity; later NAM conversion support remains separately versioned. |
| Synth / pitch and special | MOD contains Pitch Shift, Detune, Octave, Ring Modulator, Slow Gear and Lo-Fi. Tracking polyphony/ranges unspecified. Slow-Gear Delay creates swelled repeats; Shimmer adds octave-up reverb. Neither proves a tracking synth. Dedicated acoustic simulation remains unverified; CAB names are not acoustic-instrument simulation. |
| Audio connections / specification conflict | Input2.2MΩ; line output100Ω; phones47Ω; A/D44.1kHz/24bit. The extracted dynamic-range rows repeat dBu level values; do not reinterpret them as valid dynamic-range specifications. Dimension axes and touchscreen remain unspecified. |

### GE100 Pro — editor imports, backup and mobile scope

Checked **2026-11-04**, [shared V01_2026.04.24 manufacturer manual](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE100_Pro-_Pro_li_Manual_EN_V01_2026.04.24.pdf), printed pp49–55,57–58. Static font decoding only; no installation or device operation.

| Field | Evidence / qualification |
|---|---|
| IR / proprietary loading workflow | Studio Manager→MNRS→DEVICE→CAB SAMPLE imports WAV. MNRS distinguishes DRIVE, PREAMP and ENTIRE GNR captures from CAB GIR captures. Import support does not establish onboard capture. The appendix does not separately enumerate DRIVE import capacity. |
| NAM / historical editor path | Install the built-in plugin in Manager, then choose NAM File in DRIVE SAMPLE or AMP SAMPLE. The April manual names neither A2 architecture nor unrestricted native execution. Preserve August1.3.3 A2 support and manufacturer conversion classification separately; AMP SAMPLE is not silently mapped to PREAMP/ENTIRE. |
| Editor / backup coverage | Studio backup/restore explicitly includes presets, loaded GNR/GIR/IR and global settings. Firmware, calibration and recorded-loop inclusion are not individually established. Cloud access requires account login. |
| Editor / mobile revision | Cloud edits parameters and exchanges presets/GNR/GIR over Bluetooth. April minimums:iOS11+/Android5+, historical; retain newer App Store iOS15.6+ requirement. Current Android minimum unverified. App touch gestures do not establish a touchscreen on the processor. |

<!-- comparison evidence ends -->

### GE100 Pro — preserved original source

Historical2026-10-14 body; later corrections are retained in the current tables and follow-ups above.

<!-- MOOER-GE100-PRO source begins -->

Reviewed **2026-10-14**. **Partial**, eligible guitar multi-effects; original GE100 and battery-equipped GE100 Pro Li are separate records. This note is committed before the next model is researched. Sources were retrieved through web search/open; indexed material is distinguished from a live checkout.

### Hardware and processing

| Required field | Evidence / unknown |
|---|---|
| Expression | Built-in, assignable volume/effect control. External EXP socket absent from the complete documented connector list; toe-switch details **?** [MOOER-GE100-PRO-Q] |
| Knobs / footswitches / buttons | **2 / 3 / 6**, counted from the manufacturer's enumerated panel description: SELECT/MASTER and CHAIN; A/B/C; SAVE, TAP, SYSTEM, RHYTHM, HOME, EXP. Encoder presses not counted again; rear power switch separate. A+B and B+C are combinations, not additional footswitches [MOOER-GE100-PRO-Q] |
| Screen | **3.5-inch color**. Explicit touchscreen specification **?**; knob navigation is not conclusive negative evidence [P,Q] |
| Dimensions / weight | Published **255.7 × 144 × 53.5 mm; 760 g**. Width/depth labels and maximum pedal-up height not established in retrieved text. Fails the200×140 compact test in either horizontal orientation; strict medium/large classification remains pending axis confirmation [MOOER-GE100-PRO-P] |
| Blocks / library | **9 modules**; flexible order and repeated module loading advertised. Page says **200+** in specifications and **240+** in introduction, not an exact counted library. Detailed simultaneous/DSP exceptions **?** [MOOER-GE100-PRO-P] |
| Categories / choices | Published material establishes drive, preamp, cabinet and a broader effects library; complete firmware-specific per-category counts **?**. Retailer lists are not substituted for the unread detailed effect list [P,Q] |
| Presets | **150 locations =50 banks×3**; saving supported. Factory-filled versus dedicated factory/user split **?**; not150+150 [P,Q] |
| Synth / acoustic sim | Specific algorithms **?**; IR support alone does not establish an acoustic simulator |
| Audio connections | 1×¼-inch unbalanced mono input; 2×¼-inch unbalanced mono L/R outputs; 1×3.5mm stereo headphones. No XLR/mic, analog aux, FX-loop or DIN/TRS MIDI socket in the complete quick-guide connector inventory [MOOER-GE100-PRO-Q] |
| USB | **Two USB-C ports**: audio/data/editing, and separate power input. Mobile recording/playback documented; exact audio channels, USB-MIDI and loopback details **?** [MOOER-GE100-PRO-Q] |
| Power / battery | **5V/2A USB-C power**, external power model; no internal Li battery. The Pro Li battery specification does not belong to this record.2A is the published supply requirement, not measured draw. Barrel-plug polarity N/A [P,Q] |
| IR | Third-party **WAV,44.1kHz,24-bit,512 samples**. User-slot capacity **?** [MOOER-GE100-PRO-P] |
| NAM / proprietary formats | **NAM A2 conversion**, explicitly in manufacturer's August2026 availability table; native A2 not claimed. MNRS2.0 support separate. Exact supported conversion architectures, minimum matching firmware and onboard capture ability **?** [N,P] |
| Editor platforms | MOOER Studio: **Windows10+ / macOS13+** [MOOER-GE100-PRO-D]. MOOER Cloud: **iOS**, developer lists GE100 Pro; current App Store requires **iOS15.6+** [MOOER-GE100-PRO-A]. Android app published by MOOER [MOOER-GE100-PRO-G]; current minimum Android version **?**. Linux editor not established |
| Practice / stage | **80-second stereo looper;40 drum grooves+10 metronome patterns**, tuner, Bluetooth backing audio [MOOER-GE100-PRO-Q]. Spillover, scenes, preset gap and independent latency measurements **?** |

[MOOER-GE100-PRO-P] manufacturer product page was available as indexed text; direct page opens returned403. [MOOER-GE100-PRO-Q] is the manufacturer quick-guide text mirrored by Manuals+, not its generated Q&A. Panel counts use the enumerated text; attempts to render the PDF pages returned403/cache errors, so **no visual verification is claimed**. The full September2026 manual/effect appendix was not successfully read.

### Separate IDR evidence

| Condition / market | Amount | Qualification |
|---|---:|---|
| Shopee retail listing, detailed condition unknown | **Rp2.103.300** | LOBAJET, shop70636842/item54064319398 [MOOER-GE100-PRO-S1], indexed page. Earlier repository evidence gave Rp3.019.000 and voucher wording; the current excerpt does not resolve base versus conditional price. **Not a verified active lower bound** |
| Shopee preorder, detailed condition unknown | **Rp5.729.000** | SakaSentosa_77, shop1807023911/item50560296600 [MOOER-GE100-PRO-S2], explicitly30-day preorder; selected variant/region, accessories and delivered cost unverified |
| Indonesian retailer, historical | **Rp1.750.000** | GP Music white model, explicitly sold out [MOOER-GE100-PRO-R] |
| Used | **?** | No condition-verified used quote obtained |

Do not combine these into a market range. No stock, warranty, seller authenticity or completed sale is verified. A mixed Pro/Pro Li Shopee listing is excluded from per-model prices. Another LOBAJET product page for **Pro Li**, not this exact item, explicitly sells a Mandarin version; this is a reason to verify this listing's region, **not proof this Pro item is Chinese-only**. Late-delivery compensation is not an applied discount.

### Sources

[MOOER-GE100-PRO-P]: https://www.mooeraudio.com/products/244.html
[MOOER-GE100-PRO-Q]: https://manuals.plus/mooer/ge100-pro-ge100-pro-li-electric-guitar-effects-pedal-manual
[MOOER-GE100-PRO-N]: https://www.mooeraudio.com/news/29.html
[MOOER-GE100-PRO-D]: https://www.mooeraudio.com/Downloads_xq/12.html
[MOOER-GE100-PRO-A]: https://apps.apple.com/id/app/mooer-cloud/id6471785934
[MOOER-GE100-PRO-G]: https://play.google.com/store/apps/developer?hl=en&id=MOOER
[MOOER-GE100-PRO-S1]: https://shopee.co.id/MOOER-GE100-Pro-AI-Powered-Multi-Effects-Processor-Amp-Modeler-i.70636842.54064319398
[MOOER-GE100-PRO-S2]: https://shopee.co.id/MOOER-GE100-Pro-Guitar-Multi-Effects-Pedal-AI-Tone-Amp-Modeling-IR-NAM-Bluetooth-Looper-Drum-Machine-i.1807023911.50560296600
[MOOER-GE100-PRO-R]: https://www.gpmusic.co.id/products/mooer-ge100-pro-white-multi-effects-guitar-pedal

Primary document identity: [manufacturer-submitted quick guide metadata](https://fccid.io/2ATQZ-GE100/User-Manual/User-manual-9251825). Retrieved PDF: https://manuals.plus/m/87754e4116d0318127b022cdb267533240f2b7cbad51f37663850ff763994840_optim.pdf . Text encoding was garbled and screenshots failed; use readable guide transcription above with that limitation. [Separate Pro Li seller regional warning](https://www.blibli.com/p/mooer-ge100-pro-li-with-ai-intelligent-multi-effects-technology/ps--LOT-60022-00989).

### Resume

Next: **GE100 Pro Li**, with its own battery/accessory/price evidence; shared quick guide explicitly covers both models. Resolve exact effect counts, IR slots, touchscreen, USB routing, dimension labels and firmware/region before full verification. Preserve the existing owner-history work and scope exclusions.
<!-- MOOER-GE100-PRO source ends -->

### GE100 Pro — saved pitch-shift verification

**[Firmware 2.0.0](https://www.mooeraudio.com/news/32.html), checked 2027-01-01.** MOOER reports less distortion and fewer phase artifacts in Pitch Shift. The November 20 listening report predates this update. Sound at −6 and +6 semitones on 2.0.0 remains untested. The guide describes Pitch Shift in Mod. The September V02 manual already listed it there. The documented change concerns processing quality.

**User quality follow-up, 2026-11-20:** the user reports that **GE100 Pro can transpose, but its sound at −6 and +6 semitones is unacceptable to them compared with XS-100**. These are the intervals the user subsequently specified; the original saved +2-semitone use case remains recorded below, without a new quality result being inferred for +2. This is the user's listening assessment; other settings, firmware and test method were not supplied, and no algorithm or ownership/purchase is inferred. The functional confirmation remains, but the earlier conclusion that it satisfies this user's complete requirement is superseded. The alternative search is reopened for acceptable sound quality.

**Earlier user confirmation, 2026-11-20 — retained as history:** the user subsequently confirmed that **GE100 Pro can meet the requested preset-based pitch-transposition use case** and ended the alternative-unit search. This is a user report, not a claim that an independent hardware test or a complete manufacturer parameter chart was obtained. Exact settings, firmware and verification method were not supplied. No purchase or current ownership is inferred. The earlier documentation-only findings below remain as source-specific limitations, not evidence that the unit lacks the function.

Checked **2026-11-20** against the manufacturer-authored **GE100 Pro & Pro Li Owner's Manual V02, 2026-09-09**, [distributed by RockBoard/Warwick](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_100_Pro___Pro_Li_Manual_EN.pdf). The MODULATION appendix, printed page 75, identifies **Pitch Shift** separately from Pitch Vibrato, Detune and Octave. The Saving Presets section confirms that edited parameters are stored by pressing SAVE, selecting the target/name, then pressing SAVE again. The [manufacturer product page](https://www.mooeraudio.com/products/244.html) confirms 150 preset locations.

This verifies a preset-saveable pitch effect. It does **not** verify the specific requirement of fully wet +2-semitone whole-chord transposition: interval endpoints, units, wet/dry controls and chord handling are not supplied in the checked effect description. Missing documentation is not evidence of absence. The [MOOER Cloud 1.7.0 release note](https://www.mooeraudio.com/Downloads_xq/12.html) for Transpose & Speed concerns song-stem playback/export; it must not be used as evidence for live guitar transposition. No new hardware-price or stock verification is claimed here.

## GE100 Pro Li

<!-- firmware-pitch:MOOER::GE100 Pro Li begins -->
### Firmware and pitch audit — MOOER GE100 Pro Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2026-05-26 (dated regional distributor availability-report proxy; first worldwide Li shipment unresolved). Adagio’s May26,2026 announcement explicitly names GE100 PRO Li and describes the range as available in standard and rechargeable versions. This is a regional distributor availability-report proxy, not exact first worldwide shipment. Warwick’s May13 news URL/index is an earlier Li lead but its opened page returned no readable body; it is not accepted as a verified first sale. Later June overview/reviews and standard GE100 Pro presentation dates are not transferred to Li. Latest exact Li firmware remains unresolved, so no duration calculated. [launch 1](https://www.mooeraudio.com/products/244.html) [launch 2](https://www.effectsdatabase.com/model/mooer/ge100/pro) [launch 3](https://www.adagiodistribucion.es/ge100pro/) [launch 4](https://www.w-distribution.de/en/news/2026-05-13/Mooer-GE100-Pro) |
| Firmware / latest verification | Not verified — Unverified. The current GE100 Pro package is 2.0.0. Its update guide mentions rechargeable units but does not name the GE100 Pro Li. The Li firmware version, date and compatibility with the Pro package remain unverified. The earlier shared manual documents the update process only. [firmware 1](https://www.mooeraudio.com/news/32.html) [firmware 2](https://www.mooeraudio.com/Downloads_xq/12.html) [firmware 3](https://cn.mooeraudio.com/Downloads_xq/10.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Shared manufacturer V02 manual printed pp75–76 lists MODULATION Pitch Shift, Detune and Octave. No explicit simultaneous-note/polyphonic classification, interval endpoints or fully wet control specification located. [pitch 1](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_100_Pro___Pro_Li_Manual_EN.pdf) [pitch 2](https://www.mooeraudio.com/products/244.html) |
| Pitch / preset recall | 150 editable slots; SAVE stores edited parameters to the chosen slot/name. Factory-filled subset and held-pedal recall unverified. Standard GE100 Pro user listening report is not an independent Li hardware test. |
| Pitch / DSP resources | Rendered V02 printed p18 distinguishes nine effect categories from ten available chain positions. Exact repeated-module/overload limits and isolated Pitch Shift DSP percentage remain unverified. Category count is not CPU usage. |
| Pitch / qualifications | Shared V02 PDF SHA256 83e40742d0f19002b94c7bd9c676f707445270926faecf655af53672b1d5fb5d; processing, SAVE and pitch pages visually inspected after garbled text extraction. No independent Li quality/latency/DSP measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-22 review date and original revision limits.

Earlier firmware evidence as of 2026-11-22 · Current support package MS_For_GE100_Pro 1.3.3 is associated with 2026-08-20, but current support page names GE100 Pro, not explicitly Li. Exact Li device payload/version/date remain unverified. Joint manual documents firmware updates, not current package interchangeability. English expression-off default-return differs in emphasis from Chinese sensitivity/smoothing note; Chinese specifies NAM A2 conversion. These are package/family leads. Cloud 1.7.0 stem transposition and September upload timestamps are separate; no first-release span calculated.

Sources checked:

- [MOOER GE100 Pro 2.0.0 installation guide](https://www.mooeraudio.com/news/32.html) — The rechargeable-unit battery instruction does not explicitly identify a Li build. (checked 2027-01-01).
- [MOOER GE100 Pro English package list](https://www.mooeraudio.com/Downloads_xq/12.html) — The December update lists the Pro without a separate Li designation. (checked 2027-01-01).
- [MOOER GE100 Pro Chinese package list](https://cn.mooeraudio.com/Downloads_xq/10.html) — The 2.0.0 heading names GE100 Pro. No explicit Li version was located. (checked 2027-01-01).
- [GE100 Pro/Pro Li manufacturer product](https://www.mooeraudio.com/products/244.html) — Explicit Li battery edition; 150 presets and separate power/mass. (Manufacturer joint product/specification body read).
- [GE100 Pro family video index](https://www.effectsdatabase.com/model/mooer/ge100/pro) — Earlier teasers and May/June Li reviews distinguished from September index publication; exact Li launch unresolved. (Dated official and Li review rows read).
- [GE100 Pro English support downloads](https://www.mooeraudio.com/Downloads_xq/12.html) — 1.3.3 package associated August 20; exact Li payload compatibility not explicit. (Manufacturer current package list and changelog read).
- [GE100 Pro Chinese support downloads](https://cn.mooeraudio.com/Downloads_xq/10.html) — 1.3.3 August 20 package entry, expression changes and A2 conversion. (Manufacturer current package list and changelog read).
- [GE100 Pro/Pro Li Owner’s Manual V02 September 9, 2026](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_100_Pro___Pro_Li_Manual_EN.pdf) — Nine categories, ten positions, SAVE and pitch inventory; text extraction garbled. (Original joint PDF retrieved; selected processing/SAVE/pitch pages rendered and visually read).
- [Adagio GE100 PRO y GE100 PRO Li announcement](https://www.adagiodistribucion.es/ge100pro/) — Explicit Li section and available-in-two-versions statement establish a regional availability-report proxy, not first worldwide shipment. (Distributor-authored dated May26,2026 article read2026-11-22).
- [Warwick GE100 Pro distributor news lead](https://www.w-distribution.de/en/news/2026-05-13/Mooer-GE100-Pro) — May13 date appears in news URL and index names Li. Earlier announcement lead only; full body and first-sale assertion unverified. (Indexed Li text found; opened page returned no readable lines2026-11-22).

<!-- firmware-pitch:MOOER::GE100 Pro Li ends -->

<!-- model-images:MOOER::GE100 Pro Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE100 Pro Li powered-on top view**

[![MOOER GE100 Pro Li powered-on top view](images/mooer-ge100-pro-li-top-2bef20c4114c.jpg)](images/mooer-ge100-pro-li-top-2bef20c4114c.jpg)

[Image source](https://deathcloud.com/products/mooer-ge100-pro). Visually inspected exact black GE100 Pro Li variant, straight overhead with illuminated preset screen and RGB strip. The displayed battery icon is illustrative, not a measured runtime claim.

**MOOER GE100 Pro Li rear ports**

[![MOOER GE100 Pro Li rear ports](images/mooer-ge100-pro-li-rear-badc7bc0321b.jpg)](images/mooer-ge100-pro-li-rear-badc7bc0321b.jpg)

[Image source](https://deathcloud.com/products/mooer-ge100-pro). Visually inspected angled rear view of the Li variant: INPUT, OUTPUT L/R, PHONES, USB data/audio, separate USB-C 5V 2A power and ON/OFF switch are readable. No dedicated physical MIDI, XLR or effects-loop connectors are shown.

</details>
<!-- model-images:MOOER::GE100 Pro Li ends -->


<!-- comparison evidence begins -->

Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

### GE100 Pro Li — consolidated technical and market observations

Updated through 2026-11-04. Later field corrections remain in these current tables and dated follow-ups; the original body below preserves its earlier unknowns and access qualifications. No fresh manufacturer, stock or device check is claimed.

| Field | Evidence / unknown |
|---|---|
| Expression / controls | Built-in expression; no external EXP connector in the guide's full list. **2 rotary /3 footswitches /6 buttons**, rear power switch separate. Toe activation documented in the [shared-manual follow-up](#ge100-pro-li--shared-manual-and-exact-offer-recheck) [MOOER-GE100-PRO-LI-Q] |
| Display | **3.5-inch color**; explicit touch status **?** [P,Q] |
| Physical | Published **255.7×144×53.5mm;856g**. W/D labels and raised-pedal height **?**. Not compact under either horizontal orientation; medium/large bin awaits axis verification [MOOER-GE100-PRO-LI-P] |
| Battery | **7.4V,2000mAh,14.8Wh rechargeable lithium**. Manufacturer approximately9h runtime, not independently tested [MOOER-GE100-PRO-LI-P] |
| USB power / accessories | **5V/2A** through dedicated USB-C power/charge socket. Second USB-C is audio/data. Current product page lists **USB cable+quick guide**, unlike non-Li's adapter bundle. Exact seller bundle must be checked [P,Q] |
| Processing | **9 modules**; flexible/repeated blocks advertised. **200+/240+** manufacturer wording, not an exact library count. April2026 category census below; current library and concurrent DSP exceptions **?** [MOOER-GE100-PRO-LI-P] |
| Presets | **150 total =50×3**; factory-filled/dedicated user split **?**, not150+150 [MOOER-GE100-PRO-LI-P] |
| Synth / acoustic simulation | Specific algorithms **?**; loading IRs does not prove electric-to-acoustic conversion |
| I/O | 1×¼-inch mono input;2×¼-inch unbalanced L/R output;3.5mm stereo phones;2×USB-C. No XLR/mic, analog aux, FX-loop or DIN/TRS MIDI socket in complete guide inventory [MOOER-GE100-PRO-LI-Q] |
| IR loading | Third-party **WAV44.1kHz/24-bit/512 samples**, April2026 shared appendix:20 GIR/IR positions, current capacity unverified [MOOER-GE100-PRO-LI-P] |
| NAM / captures | Manufacturer's **GE100 Pro-family NAM A2 conversion** announcement; do not call it native. Exact Li/region firmware matching and supported architectures need verification. MNRS2.0 support is distinct from NAM; onboard capture not established [N,P] |
| Configuration apps | MOOER Studio **Windows10+ / macOS13+**; MOOER Cloud **iOS/Android**. Current iOS app requires15.6+, superseding older minimum-version claims. Li app behavior is covered by the shared family documentation; no independent installation test or Linux editor claim [D,A,G,Q] |
| Extras | **80s stereo looper,40 drum grooves+10 metronomes**, tuner and Bluetooth audio. USB recording/playback documented; stereo mobile OTG and conditional copied-preset spillover confirmed below; full channel inventory, scenes and latency **?** [MOOER-GE100-PRO-LI-Q] |
| Used IDR | **?**; no condition-verified used offer obtained |

| Source | Observed amount | Status / qualification |
|---|---:|---|
| Shopee LOBAJET, shop70636842/item47314329999 [MOOER-GE100-PRO-LI-S1] | **Rp2.923.526** | Indexed **WITH VOUCHER**; eligibility/base price, exact region, condition and current stock unresolved. Earlier repository Rp3.529.000 sold-out snapshot is historical, not overwritten as a confirmed active offer |
| Shopee gpmusic.sby, shop1875151955/item45116479274 [MOOER-GE100-PRO-LI-S2] | **Rp1.734.000** | Explicit **SOLD OUT**, cached September delivery text. Historical price only; condition not established |
| Blibli LOBAJET, LOT-60022-00989 [MOOER-GE100-PRO-LI-B] | **Rp3.499.000** | Seller explicitly states **Chinese/Mandarin screen version**. Indexed page reports1 remaining; checkout unverified. Separate platform and region evidence, not an English/global Shopee quote |


### GE100 Pro Li comparison dimensions

| Field | Preserved qualification |
|---|---|
| Dimensions / weight | 255.7×144×53.5mm;856g. W/D labels and raised-pedal height unverified;medium/large bin awaits axis verification. |

### GE100 Pro Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and display): **2/3/6**
- **External expression / toe switch** (Hardware, expression and display): No EXP socket in complete guide; toe ?
- **Published dimensions, mm; weight** (Hardware, expression and display): **255.7×144×53.5;856g**
- **Size classification** (Hardware, expression and display): Not compact; W/D labels pending
- **Display** (Hardware, expression and display): **3.5-inch color; touch ?**
- **Blocks and category choices** (Processing, memory and loading): Same explicitly documented Pro-family architecture; not original GE100 specifications
- **Presets** (Processing, memory and loading): **150=50×3**; split ?
- **IR / NAM / proprietary models** (Processing, memory and loading): Same IR format; family A2 conversion, exact Li/region firmware restrictions ?
- **Synth / acoustic simulator** (Processing, memory and loading): Specific algorithms ?
- **Audio and control ports** (Ports, power and software): Same expressly shared connector set
- **Power / battery** (Ports, power and software): **7.4V2000mAh14.8Wh battery**;5V/2A charge/power;about9h rated. Current official bundle differs from non-Li; verify seller accessories
- **Configuration and recording** (Ports, power and software): Same Pro-family applications; current iOS app minimum15.6+,Android minimum ?; Linux editor not established
- **Practice/live** (Ports, power and software): Same documented looper/drums; measured runtime not established
- **Used IDR** (Separate IDR evidence): ?
- **Shopee retail/indexed evidence** (Separate IDR evidence): **Rp2.923.526 WITH VOUCHER**, LOBAJET; separate **Rp1.734.000 SOLD OUT**,gpmusic.sby
- **Separate local retailer / qualification** (Separate IDR evidence): Blibli LOBAJET **Rp3.499.000 explicitly Mandarin version**; not an English/global Shopee price

Sources: [effects/findings/2026-10-14-mooer-ge100-pro-li.md](MOOER.md#ge100-pro-li)<!-- historical-link:mooer-012 -->, [effects/shopee-multifx-4.md](../research-state.json)<!-- historical-link:mooer-013 -->. No legacy file was deleted.

### Preserved fourth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Findings commit** (Immediate model commits): `1a8da46cab3c6deb4c224e7a92664658491c827c`

[Original shared source](../research-state.json)<!-- historical-link:mooer-014 -->,retained pending complete navigation/provenance audits.

### GE100 Pro Li — shared manual and exact offer recheck

Checked **2026-11-04**. The [manufacturer product page](https://www.mooeraudio.com/products/244.html) explicitly covers Pro and Pro Li. The manufacturer-authored [shared manual V01_2026.04.24](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE100_Pro-_Pro_li_Manual_EN_V01_2026.04.24.pdf) scopes battery instructions specifically to Li. Static font decoding as documented in the Pro record; no image inspection or device test. The live manufacturer product page names a September V02 manual, but its body/link was not obtained; April findings remain revision-qualified.

| Field | Evidence / limitation |
|---|---|
| Battery / charge indications | Printed pp39–41:20% low-battery warning; depletion shuts down and requires external power before restart. Charging indicated with power on or off. Unsaved edits can be lost; no measured runtime, charging duration or cycle-life claim. |
| Expression / shared manual | Toe activation and EXP VOL alternate global-output role with MIN/MAX; save instruction leaves cross-preset persistence unclear. Built-in pedal, not external EXP. |
| Categories / historical appendix | PRE15,DRIVE35,AMP72,CAB67,EQ6,NR3,MOD27,DLY12,RVB9:246 filled category entries; no deduplication or simultaneous-block inference. AMP73–92:20 GNR positions; CAB68–87:20 shared GIR/IR positions. Current census and Li/region firmware matching remain unverified. |
| Synth / pitch and special | Pitch Shift, Detune, Octave; ring modulation, slow attack, Lo-Fi, reverse delay and Shimmer. Input-note polyphony/ranges and dedicated synth/acoustic simulation remain unverified. |
| IDR / exact Shopee cache | [LOBAJET70636842/47314329999](https://shopee.co.id/MOOER-GE100-Pro-Li-with-AI-Intelligent-Multi-Effects-Technology-i.70636842.47314329999): **Rp3.529.000,sold out**, one-month cache,KotaJakartaBarat. EarlierRp2.923.526 voucher quote remains separate; no reconciliation or live-stock claim. |
| IDR / separate exact Shopee cache | [gpmusic.sby1875151955/45116479274](https://shopee.co.id/MOOER-GE100-Pro-Li-Black-Multi-Effects-Guitar-Pedal-i.1875151955.45116479274): **Rp1.734.000,sold out**, two-month cache,KotaSurabaya;September delivery text stale. Black title, condition/bundle/region/warranty/delivered cost unverified. Neither delayed-delivery voucher establishes a hardware discount. |

Both offer caches leave hardware condition and current stock unverified; no qualified used quote. Non-Li August firmware labels are not transferred to Li.

### GE100 Pro Li — shared output routing and revision boundary

Checked **2026-11-04**, manufacturer-authored [shared April V01 manual](https://cdn.rockboard.de/nos/data/erp/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE100_Pro-_Pro_li_Manual_EN_V01_2026.04.24.pdf), printed pp34–38. Static font decoding, no package or device operation.

| Field | Documented scope / unresolved limit |
|---|---|
| USB / cabinet routing | Stereo OTG recording/playback requires compatible mobile OTG and cable. CAB SIM THRU independently bypasses left/right cabinet processing across line outputs, phones and OTG; unequal settings place CAB last. This does not prove USB-MIDI, loopback or a full host-channel count. |
| Practice / conditional trails | SYSTEM SPILL-OVER preserves delay/reverb trails between a preset and its saved copy, with parameter edits/block toggles permitted. Arbitrary-preset spillover and measured switching gaps remain unverified. |
| Looper / performance controls | At80seconds recording automatically starts playback. Footswitch C toggles drums in looper view; TAP follows drum tempo when drums run. These controls do not establish power-off loop storage. |

The [live manufacturer product page](https://www.mooeraudio.com/products/244.html) now directly confirms English/German **V02_2026.09.09** filenames. The reader exposes no corresponding PDF link; targeted searches did not recover the body. That filename does not update April algorithm counts, installed firmware or regional compatibility. Defer this source gap andcontinue other models rather than repeatedly treating the filename as new evidence.

<!-- comparison evidence ends -->

### GE100 Pro Li — preserved original source

Historical 2026-10-14 body; current corrections and their exact-model qualifications remain above.

<!-- MOOER-GE100-PRO-LI source begins -->

Reviewed **2026-10-14**. **Partial**, eligible guitar multi-effects. Distinct battery-equipped hardware, not original GE100 or the externally powered GE100 Pro. The manufacturer product page and quick guide explicitly cover both Pro variants; shared facts below are not borrowed from an unrelated chassis.

### Required fields

| Field | Evidence / unknown |
|---|---|
| Expression / controls | Built-in expression; no external EXP connector in the guide's full list. **2 rotary /3 footswitches /6 buttons**, rear power switch separate. Toe-switch details **?** [MOOER-GE100-PRO-LI-Q] |
| Display | **3.5-inch color**; explicit touch status **?** [P,Q] |
| Physical | Published **255.7×144×53.5mm;856g**. W/D labels and raised-pedal height **?**. Not compact under either horizontal orientation; medium/large bin awaits axis verification [MOOER-GE100-PRO-LI-P] |
| Battery | **7.4V,2000mAh,14.8Wh rechargeable lithium**. Manufacturer approximately9h runtime, not independently tested [MOOER-GE100-PRO-LI-P] |
| USB power / accessories | **5V/2A** through dedicated USB-C power/charge socket. Second USB-C is audio/data. Current product page lists **USB cable+quick guide**, unlike non-Li's adapter bundle. Exact seller bundle must be checked [P,Q] |
| Processing | **9 modules**; flexible/repeated blocks advertised. **200+/240+** manufacturer wording, not an exact library count. Complete category counts and concurrent DSP exceptions **?** [MOOER-GE100-PRO-LI-P] |
| Presets | **150 total =50×3**; factory-filled/dedicated user split **?**, not150+150 [MOOER-GE100-PRO-LI-P] |
| Synth / acoustic simulation | Specific algorithms **?**; loading IRs does not prove electric-to-acoustic conversion |
| I/O | 1×¼-inch mono input;2×¼-inch unbalanced L/R output;3.5mm stereo phones;2×USB-C. No XLR/mic, analog aux, FX-loop or DIN/TRS MIDI socket in complete guide inventory [MOOER-GE100-PRO-LI-Q] |
| IR loading | Third-party **WAV44.1kHz/24-bit/512 samples**, user capacity **?** [MOOER-GE100-PRO-LI-P] |
| NAM / captures | Manufacturer's **GE100 Pro-family NAM A2 conversion** announcement; do not call it native. Exact Li/region firmware matching and supported architectures need verification. MNRS2.0 support is distinct from NAM; onboard capture not established [N,P] |
| Configuration apps | MOOER Studio **Windows10+ / macOS13+**; MOOER Cloud **iOS/Android**. Current iOS app requires15.6+, superseding older minimum-version claims. Li app behavior is covered by the shared family documentation; no independent installation test or Linux editor claim [D,A,G,Q] |
| Extras | **80s stereo looper,40 drum grooves+10 metronomes**, tuner and Bluetooth audio. USB recording/playback documented; exact channel count, spillover, scenes and latency **?** [MOOER-GE100-PRO-LI-Q] |
| Used IDR | **?**; no condition-verified used offer obtained |

Full control enumeration, source-access limitations and shared hardware rationale: [GE100 Pro finding](MOOER.md#ge100-pro). Manufacturer quick-guide text was read through its mirror; PDF rendering failed. No visual validation or full algorithm-list transcription is claimed.

### IDR offers — do not combine as a market range

| Source | Observed amount | Status / qualification |
|---|---:|---|
| Shopee LOBAJET, shop70636842/item47314329999 [MOOER-GE100-PRO-LI-S1] | **Rp2.923.526** | Indexed **WITH VOUCHER**; eligibility/base price, exact region, condition and current stock unresolved. Earlier repository Rp3.529.000 sold-out snapshot is historical, not overwritten as a confirmed active offer |
| Shopee gpmusic.sby, shop1875151955/item45116479274 [MOOER-GE100-PRO-LI-S2] | **Rp1.734.000** | Explicit **SOLD OUT**, cached September delivery text. Historical price only; condition not established |
| Blibli LOBAJET, LOT-60022-00989 [MOOER-GE100-PRO-LI-B] | **Rp3.499.000** | Seller explicitly states **Chinese/Mandarin screen version**. Indexed page reports1 remaining; checkout unverified. Separate platform and region evidence, not an English/global Shopee quote |

All three were available as indexed text in this pass; direct opens returned cache errors. Preserve retrieval versus crawl-date distinctions. Seller names do not authenticate authorization. The Blibli region warning is not proof that either exact Shopee item has identical firmware. No shipping, duties, accessories or discounts are silently assumed.

### Source links

[MOOER-GE100-PRO-LI-P]: https://www.mooeraudio.com/products/244.html
[MOOER-GE100-PRO-LI-Q]: https://manuals.plus/mooer/ge100-pro-ge100-pro-li-electric-guitar-effects-pedal-manual
[MOOER-GE100-PRO-LI-N]: https://www.mooeraudio.com/news/29.html
[MOOER-GE100-PRO-LI-D]: https://www.mooeraudio.com/Downloads_xq/12.html
[MOOER-GE100-PRO-LI-A]: https://apps.apple.com/id/app/mooer-cloud/id6471785934
[MOOER-GE100-PRO-LI-G]: https://play.google.com/store/apps/developer?hl=en&id=MOOER
[MOOER-GE100-PRO-LI-S1]: https://shopee.co.id/MOOER-GE100-Pro-Li-with-AI-Intelligent-Multi-Effects-Technology-i.70636842.47314329999
[MOOER-GE100-PRO-LI-S2]: https://shopee.co.id/MOOER-GE100-Pro-Li-Black-Multi-Effects-Guitar-Pedal-i.1875151955.45116479274
[MOOER-GE100-PRO-LI-B]: https://www.blibli.com/p/mooer-ge100-pro-li-with-ai-intelligent-multi-effects-technology/ps--LOT-60022-00989

Next: **MOOER GE200 Pro**, then **GE200 Pro Li**. Keep each hardware variant and its battery, mass, software/region and condition-specific price evidence separate. Missing fields remain explicit rather than inherited from original GE200.
<!-- MOOER-GE100-PRO-LI source ends -->

## GE150 Max

<!-- firmware-pitch:MOOER::GE150 Max begins -->
### Firmware and pitch audit — MOOER GE150 Max

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-09-12 (manufacturer overview index proxy). Official MOOER Max overview indexed September 12, 2025; public-introduction proxy, not verified first retail shipment. Older shared GE150-family changelog dates do not by themselves establish Max hardware availability. [launch 1](https://www.effectsdatabase.com/model/mooer/ge150) [launch 2](https://www.youtube.com/watch?v=zDD6Gr-_b3g) |
| Firmware / latest verification | 2.1.6 — Located; latest status unverified. Both current manufacturer pages name Max 2.1.6 in August 2026, adding NAM A2 conversion and bug fixes; earlier Max 2.1.5 dated April 23, 2026. Installer payload not independently inspected. Uniform download timestamps are not firmware release days. Chinese native-A2-Lite supplement conflicts with the explicit conversion bullet and English notes; native loading not verified. Older shared January dates differ between regions. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) |
| Firmware / release date | 2026-08 (month precision) |
| Firmware / release-to-update duration | 0.88–0.97 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Manufacturer Max/Max Li manual appendix lists Pitch Shift, Detune and Octave in MOD. No explicit polyphonic or monophonic input-note handling located; octave generation is not proof of whole-chord transposition. [pitch 1](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li) [pitch 2](https://www.mooeraudio.com/products/235.html) |
| Pitch / preset recall | 200 factory-filled editable slots, 50 banks × 4. SAVE preserves edits; expression and volume settings are per preset. Held-pedal recall untested. |
| Pitch / DSP resources | Nine simultaneous modules, one selected algorithm per module. Pitch Shift occupies MOD and cannot simultaneously supply a second choice from that same module. No isolated pitch DSP percentage, current allocation table or hardware measurement located. |
| Pitch / qualifications | Only the manufacturer manual body after USER MANUAL was used; mirror summary/FAQ has incorrect specifications and is excluded. No Plus/Pro specifications substituted. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Official Max overview publication index](https://www.effectsdatabase.com/model/mooer/ge150) — MOOER overview publication 2025-09-12, separate from original GE150 page date. (Official-channel row read on video index).
- [MOOER GE150 Max Official Overview](https://www.youtube.com/watch?v=zDD6Gr-_b3g) — Exact Max/Max Li overview, 2025-09-12. (Official-channel indexed description and publication date read; direct video fetch failed).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — Max 2.1.6 August 2026; prior 2.1.5 April 23; A2 conversion. (Manufacturer downloads/changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Max 2.1.6 agrees; contradictory native-loading supplement retained. (Manufacturer downloads/changelog read).
- [GE150 Max/Max Li Owner’s Manual](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li) — MOD pitch list, nine modules, SAVE and per-preset expression. (Manufacturer-authored manual body read on mirror; summary/FAQ excluded).
- [GE150 Max/Max Li manufacturer product](https://www.mooeraudio.com/products/235.html) — Both editions, 200 factory presets and eight-foot-control layout. (Manufacturer exact-family product body read).

<!-- firmware-pitch:MOOER::GE150 Max ends -->

<!-- model-images:MOOER::GE150 Max begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Max powered-on top view**

[![MOOER GE150 Max powered-on top view](images/mooer-ge150-max-top-0b37485256fc.jpg)](images/mooer-ge150-max-top-0b37485256fc.jpg)

[Image source](https://mooer.jp/products/mooer-ge150max). Straight overhead white standard GE150 Max, all eight footswitches and full expression pedal visible; lit 02A US Blues Clean screen, control indicators and coloured rings. Exact Max branding, not Pro or Max Li.

**MOOER GE150 Max rear ports**

[![MOOER GE150 Max rear ports](images/mooer-ge150-max-rear-14465c97bfe6.jpg)](images/mooer-ge150-max-rear-14465c97bfe6.jpg)

[Image source](https://mooer.jp/products/mooer-ge150max). Full straight rear view: AUX IN, INPUT, quarter-inch OUTPUT L (MONO)/R, XLR OUT L/R, LIFT/GND toggle, PHONES, USB-C marked OTG, rocker power and DC 9V 300mA center-negative marking. XLR connectors are outputs, not mic inputs. No FX loop, external EXP or dedicated physical MIDI connector shown.

</details>
<!-- model-images:MOOER::GE150 Max ends -->


<!-- comparison evidence begins -->

Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-MAX source begins -->

**Checked 2026-10-15; partial, eligible guitar multi-effects.** This is GE150 Max, not a manufacturer model called Pro Max. Max Li is separate battery-equipped hardware. The original shared Max/Max Li manual was subsequently retrieved as text, resolving some first-pass gaps without borrowing from the Plus/Pro series.

| Required field | Finding |
|---|---|
| Expression | Built-in volume/expression with toe switch; no external EXP socket in the complete shared manual rear inventory [M,J] |
| Knobs / footswitches / buttons | **3 / 8 / 6**: MASTER, SELECT, MODE; A/B/C/D, bank up/down, TUNER, TAP; separate TAP, RHYTHM, SYSTEM, PLAY, SAVE, EXP buttons. Encoder pushes, rear power/ground and toe switches separate [M,J] |
| Screen | **3.5-inch color LCD**, explicit manufacturer feature. Touchscreen specification **unverified**; color is not proof of touch [M,G] |
| Dimensions / weight | Shared manual **326×204×63 mm L×W×H**, versus official regional page **326.5×204.2×55.7 mm**; unresolved discrepancy. **1.63 kg** agrees. Large under either horizontal orientation; cables/pedal-up clearance additional [M,J] |
| Power | **9 V DC center-negative, published 300 mA specification**. Standard external-power model, no internal Li battery. USB-powered operation not established [M,J,G] |
| Simultaneous effects | **9 modules**, one type per module. Not nine freely duplicable arbitrary engines [M] |
| Category choices | **FX12, drive28, amp55, cabinet26, noise suppression3, EQ4, modulation25, delay9, reverb8 = 170**, counted from the actual shared Max manual appendix. Includes amps/cabs, excludes empty sample slots [M] |
| Presets | **200 editable locations =50 banks×4**, factory content with save/overwrite to a chosen location. Not200 factory plus200 additional user memories [M,G] |
| Synth / acoustic | No dedicated synthesizer or electric-to-acoustic simulator identified in the inspected shared Max appendix. Three acoustic amps and one acoustic cabinet do not establish acoustic conversion [M] |
| IR / models | **20 user IRs**, 512-sample24-bit/44.1-kHz WAV or GIR;20 separate GNR/MNRS amp samples. MNRS/GNR/GIR is not native NAM [M,G,J] |
| NAM | **A2 conversion/import with Max V2.1.6**, August2026 global release notes. AMP-only import; preamp/pedal versus amp+cab import destinations distinguished. No native-loading claim [D] |
| Audio I/O | One6.35-mm unbalanced mono input; two6.35-mm unbalanced outputs; **two balanced XLR outputs**; separate3.5-mm stereo phones and aux. The actual shared manual specifies stereo aux; regional page says mono. Preserve this conflict [M,J] |
| Other ports | USB-C editing/update/audio/OTG and DC input. No microphone/phantom, external FX loop, external EXP or DIN/TRS MIDI in complete rear inventory. XLR outputs do not imply microphone input [M] |
| Applications | Windows/macOS MOOER Studio full editor/import/backup/update. Current global package minimum Win10+/macOS10.13+. Mobile OTG audio is not proof of a mobile editor; Linux editor unverified [M,J,D] |
| USB audio | Recording/playback/OTG documented; exact channels, USB-MIDI and bus-power capabilities unverified [M,G,J] |
| Practice/live | **80s stereo looper,40 rhythms+10 metronomes**, tuner, tap tempo, CTRL multi-module toggling, global EQ and conditional delay/reverb spillover [M,J] |
| Used/new IDR | **? / ? for an exact condition/variant-verified non-Li offer**. Related preorder observation below is not assigned unconditionally |

### Shopee price evidence

[Seven Stereo shop16879370/item29893478067](https://shopee.co.id/Mooer-GE150-Pro-Max-Multi-Effect-Efek-Gitar-Digital-i.16879370.29893478067) displays **Rp3.499.000**, **15-day preorder**, with old August delivery text. Search cache additionally said sold out; reopened text did not expose that label. Title says **GE150 Pro Max**, not an unambiguous manufacturer's exact variant. Until the image/selected variation is established, the amount is **condition/variant-unconfirmed historical or cached listing evidence**, not an active new/used range. The older mixed [item24292677095](https://shopee.co.id/Mooer-GE150-PRO-Li-GE-150-PRO-GE150PRO-GE150-MAX-GE150-MAX-Li-Guitar-Effect-Amp-Modelling-Multi-Effects-Pedal-i.3012339.24292677095) failed to reopen. Case-only results were excluded. No FX conversion or used-price percentage was invented.

### Sources and access limitations

[M] **Actual manufacturer-authored shared GE150 Max/Max Li Owner's Manual**, original text after USER MANUAL in [this mirror](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li). Read numbered controls/ports, saving, power/dimension table and complete algorithm appendix. Ignore the mirror's preceding autogenerated product summary/FAQ; they contain contradictory specifications. PDF download did not load and no panel-image inspection is claimed.

[J] [Official Japan GE150 Max page](https://mooer.jp/products/mooer-ge150max), including controls, dimensions, power and signal ports.
[G] [Manufacturer Max/Max Li page](https://www.mooeraudio.com/products/235.html), indexed full product text; direct access403.
[D] [Manufacturer GE150-family downloads](https://www.mooeraudio.com/Downloads_xq/6.html), indexed August2026 release notes. Regional installer/version differences remain separate.

The first pass used indexed [Max-only manual text](https://www.notice-facile.com/en/manual/1772133/mooer%2Bge150-max), whose direct reopening failed. The later shared manual supplies the fuller evidence above. Dynamic-range fields repeat maximum-level numbers in dBu; those apparent template errors are not copied as measurements.

**Correction 2026-10-15:** added the complete shared-manual category count, editable-memory behavior, connector inventory and dimensional conflict. Outstanding: explicit touch, aux/dimension disagreement, USB power/channels, current firmware compatibility, visual panel check and unambiguous new/used Indonesian offers. This is not a new model or a full verification claim.
<!-- MOOER-GE150-MAX source ends -->

### GE150 Max — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **Simultaneous processing / factory choices** (Processing, memory, IR and NAM): 9 modules; **170 choices including amps/cabs** from Max-specific shared appendix
- **Presets** (Processing, memory, IR and NAM): **200 factory-filled editable,50×4**, not200+200
- **IR / captures / NAM** (Processing, memory, IR and NAM): 20 user IRs,512 samples,WAV/GIR;20 GNR amp slots; **A2 conversion in Max2.1.6**, not native NAM
- **Audio/control ports** (Connections, power and applications): Mono6.35mm in;2×unbalanced6.35mm out;**2×balanced XLR out**;3.5mm stereo phones;aux;USB-C;DC
- **Power and battery** (Connections, power and applications): **9V center-negative,300mA specification;no internal Li battery**
- **Software / recording / practice** (Connections, power and applications): Windows/macOS Studio;USB/OTG channels unverified;80s stereo looper,40+10 patterns,CTRL switching and trails
- **Used IDR** (Separate IDR evidence): ?
- **Model-specific retail evidence** (Separate IDR evidence): ?
- **Unresolved marketplace evidence** (Separate IDR evidence): Related **Rp3.499.000,15-day preorder** says Pro Max; exact variant/condition unresolved and older delivery text retained

Sources: [effects/findings/2026-10-15-mooer-ge150-max.md](MOOER.md#ge150-max)<!-- historical-link:mooer-030 -->, [effects/shopee-multifx-6.md](../research-state.json)<!-- historical-link:mooer-031 -->. No legacy file was deleted.

### Preserved sixth Shopee expansion shared comparison

Historical2026-10-15 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **K/F/B** (Hardware, expression and screen): 3/8/6
- **Published dimensions and weight** (Hardware, expression and screen): Manual L326×W204×H63 mm versus regional326.5×204.2×55.7;1.63kg
- **Screen** (Hardware, expression and screen): **3.5-inch color LCD**, touch unverified
- **Initial findings commit** (Individual commits): `305fe3aa99fe2abc2fba91364040f019eeef74ed`
- **Follow-up correction** (Individual commits): `90961e0a6c48c6ee95cc439c996a38559417d6d1`,shared-manual category/memory/port/dimension evidence

[Original shared source](../research-state.json)<!-- historical-link:mooer-032 -->,retained pending complete navigation/provenance audits.

### GE150 Max — cabinet routing, loop operation and exact White offer

Checked **2026-11-03**. [Manufacturer-authored shared Max/Max Li manual, Polish reproduction](https://manuals.plus/m/c735a7e12c232a86a0feaf653c6ce0e607926ccd67e022f38488eff377953007.pdf),36PDF pages,printed9,18–21;undated revision,not a current-firmware certification. Exact cover,controls,200-memory/170-model architecture match the retained shared manual. The mirror’s English HTML is a translation;original PDF text was checked. Importer English endpoint failed. No local download or device operation.

| Field | Finding / qualification |
|---|---|
| I/O / CAB SIM THRU | Per-channel **ON retains CAB;THRU bypasses CAB**,covering main outputs,phones andOTG. Different L/R states place CAB at chain end by default. These are channel rules,not independently selectable cabinet treatment for phones versus main. Mixed-connection prose is less clear;use the explicit ON/THRU definitions,not the setting name alone. |
| Looper / controls and preset changes | Hold TUNER about1s to enter;D exits while playback continues. Preset selection is unavailable **inside** Looper mode;exit first. Stopping then requires re-entry. B stops;holdB over1s clears all tracks. Power-cycle retention,undo andall-output expression attenuation remain unverified. |
| Live / spillover scope | Enable SPILL-OVER,copy a preset to the destination,then alter block states/parameters as documented. This is conditional delay/reverb continuity between prepared presets,not unconditional trails between unrelated sounds. |
| IDR / exact White hardware lead | [Shopee shop1875151955/item55066460778](https://shopee.co.id/MOOER-GE150-MAX-White-Multi-Effects-Guitar-Pedal-i.1875151955.55066460778),title **MOOER GE150 MAX White Multi-Effects Guitar Pedal**. [Opened brand-list snapshot](https://shopee.co.id/list/Mooer?page=0),two-month cache,links this item at **Rp3.264.000**;yesterday-indexed search instead shows **Rp3.000.000**. Separate cached observations,not a verified current range. Direct item opening fails. Seller name/location,condition,selected variant,bundle/adapter,warranty,stock,vouchers andcheckout total unknown. Title is more specific than the older Pro Max lead,but no Li specifications orprices transferred. |

<!-- comparison evidence ends -->

### GE150 Max — first-pass source and later manual boundary

Preserved2026-11-04 from historical Git blob `5759923034e10262f1990c55cfde25dbff19a5d3`. The complete earlier2026-10-15 source below records indexed-manual access limits andthen-unresolved category,memory andconnector questions. It predates the retained complete shared-manual correction above. Its narrower evidence is historical,not a reversal ofthat correction orfresh stock/firmware verification. Earlier next-model instructions are provenance;the active queue remains in research-state.json.

<!-- MOOER-GE150MAX-EARLY source begins -->

**Checked 2026-10-15; partial, eligible guitar multi-effects.** This is GE150 Max, not a new manufacturer model called Pro Max. Max Li is a separate battery-equipped record. Sources below are manufacturer/official regional documentation and seller evidence.

| Required field | Finding |
|---|---|
| Expression | Built-in volume/expression with toe switch; external-expression socket not established [J] |
| Knobs / footswitches / buttons | **3 / 8 / 6** from official named controls: MASTER, SELECT, MODE; A/B/C/D, bank up/down, TUNER, TAP; separate TAP, RHYTHM, SYSTEM, PLAY, SAVE, EXP buttons. Encoder pushes, rear power/ground and toe switches separate [J] |
| Screen | **3.5-inch color LCD**, explicit global manufacturer feature. Touchscreen specification **unverified**; color is not proof of touch [G] |
| Dimensions / weight | **326.5×204.2×55.7 mm L×W×H; 1.63 kg**. Large under either horizontal orientation; cables/pedal-up clearance additional [J] |
| Power | **9 V DC center-negative, published 300 mA specification**. Standard external-power model, no internal Li battery. USB-powered operation not established [J,G] |
| Simultaneous effects | **9 modules**, one type per module. **170 total including amps/cabs**, 55 amps,26 cabinets. Remaining exact per-category subtotals not independently transcribed from a Max-specific appendix in this pass [J,G] |
| Presets | **200 locations,50 banks×4**; manufacturer says factory presets, save/edit supported. Exact dedicated factory versus overwriteable-user allocation not independently verified; not200+200 [J,G] |
| Synth / acoustic | Specific synth/electric-to-acoustic algorithms unverified; do not transfer Plus/Pro appendix entries solely because the advertised total matches |
| IR / models | **20 user IRs**, 512-sample24-bit/44.1-kHz WAV;20 separate MNRS amp samples. MNRS/GNR/GIR is not native NAM [G,J] |
| NAM | **A2 conversion/import with Max V2.1.6**, August2026 global release notes. AMP-only import; preamp/pedal versus amp+cab import destinations distinguished. No native-loading claim [D] |
| Audio I/O | One6.35-mm unbalanced mono input; two6.35-mm unbalanced outputs; **two balanced XLR outputs**; separate3.5-mm phones and aux. Official regional specification calls aux mono; indexed manufacturer manual calls it stereo, so preserve this conflict [J,M] |
| Other ports | USB-C for editing/update/audio/OTG; DC input. Physical MIDI, external FX loop and mic/phantom input not established. XLR outputs do not imply microphone input [J,G] |
| Applications | Windows/macOS MOOER Studio full editor/import/backup/update. Current global package minimum Win10+/macOS10.13+. Mobile OTG audio is not proof of a mobile editor; Linux editor unverified [J,D] |
| USB audio | Recording/playback/OTG documented; exact channels, USB-MIDI and bus-power capabilities unverified [G,J] |
| Practice/live | **80s stereo looper,40 rhythms+10 metronomes**, tuner, tap tempo, CTRL multi-module toggling and conditional delay/reverb spillover [J] |
| Used/new IDR | **? / ? for an exact authenticated non-Li variant**. A related preorder observation is preserved below, not assigned unconditionally |

### Shopee price evidence

[Seven Stereo shop16879370/item29893478067](https://shopee.co.id/Mooer-GE150-Pro-Max-Multi-Effect-Efek-Gitar-Digital-i.16879370.29893478067) displays **Rp3.499.000**, **15-day preorder**, with old August delivery text. Search cache additionally said sold out; reopened text did not expose that label. Title says **GE150 Pro Max**, not an unambiguous manufacturer's exact variant. Until the image/selected variation is established, the amount is **condition/variant-unconfirmed historical or cached listing evidence**, not an active new/used range. The older mixed [item24292677095](https://shopee.co.id/Mooer-GE150-PRO-Li-GE-150-PRO-GE150PRO-GE150-MAX-GE150-MAX-Li-Guitar-Effect-Amp-Modelling-Multi-Effects-Pedal-i.3012339.24292677095) failed to reopen. Case-only results were excluded. No FX conversion or used-price percentage was invented.

### Sources and access limitations

[J] [Official Japan GE150 Max page](https://mooer.jp/products/mooer-ge150max), including control inventory, dimensions, power and signal ports.
[G] [Manufacturer Max/Max Li page](https://www.mooeraudio.com/products/235.html), indexed full product text; direct access403.
[D] [Manufacturer GE150-family downloads](https://www.mooeraudio.com/Downloads_xq/6.html), indexed August2026 release notes. Regional installer/version differences remain separate.
[M] [Manufacturer-authored English Max manual mirrored here](https://www.notice-facile.com/en/manual/1772133/mooer%2Bge150-max), indexed specification text only; full reopening failed. No complete manual or diagram inspection is claimed, and no mirror-generated answer is used. Its stereo-aux statement is kept as a conflict, not a fully resolved panel specification.

Do not copy erroneous maximum-level values into a dynamic-range field; the regional page contains that apparent template error. **Next model: GE150 Max Li.** Outstanding: exact factory/user memory split, per-category subtotals, touch, aux conflict, USB power/channels, full control/port visual verification and unambiguous new/used Indonesian offers.
<!-- MOOER-GE150MAX-EARLY source ends -->

## GE150 Max Li

<!-- firmware-pitch:MOOER::GE150 Max Li begins -->
### Firmware and pitch audit — MOOER GE150 Max Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-09-12 (manufacturer overview index proxy). Official-channel overview published September 12, 2025 explicitly includes black battery-powered Max Li. Introduction proxy, not verified first shipment. Japan regional sales began October 23, 2025; not substituted for worldwide introduction. [launch 1](https://www.youtube.com/watch?v=zDD6Gr-_b3g) [launch 2](https://mooer.jp/pages/news) |
| Firmware / latest verification | Not verified — Unverified. Joint manufacturer manual describes editor-based updates. Current family changelog lists Max 2.1.6 in August 2026 and prior Max 2.1.5 April 23, but does not explicitly name Max Li for these builds. Exact Li payload/version/date not confirmed; later-family firmware is a lead, not proof of compatibility. English A2 conversion conflicts with Chinese native-A2-Lite supplement. Uniform upload dates and editor/driver versions do not establish Li device release; no span calculated. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) [firmware 3](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Shared manufacturer Max/Max Li manual lists Pitch Shift, Detune and Octave in MOD. Explicit polyphonic/monophonic note handling not located; octave generation does not establish whole-chord shifting. [pitch 1](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li) [pitch 2](https://www.mooeraudio.com/products/235.html) |
| Pitch / preset recall | 200 factory-filled editable slots, 50 banks × 4. SAVE retains edits; expression mappings and volume settings are per preset. Held-pedal recall untested. |
| Pitch / DSP resources | Nine simultaneous modules with one algorithm per module. Pitch Shift occupies MOD alongside alternative modulation algorithms. No isolated pitch DSP percentage or current-firmware allocation table located. |
| Pitch / qualifications | Manufacturer manual body after USER MANUAL used; autogenerated mirror summary/FAQ excluded. No standard-Max firmware compatibility or power rating transferred. No hardware measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE150 Max Official Overview](https://www.youtube.com/watch?v=zDD6Gr-_b3g) — 2025-09-12 overview explicitly names both standard and Max Li editions. (Official-channel indexed description and publication date read).
- [MOOER Japan release news](https://mooer.jp/pages/news) — Max/Max Li Japanese sales began 2025-10-23. (Manufacturer dated regional entry read).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — Max 2.1.6 August 2026; no explicit Li build identification. (Current manufacturer download/changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Max 2.1.6 matching lead; conversion/native contradiction preserved. (Current manufacturer download/changelog read).
- [GE150 Max/Max Li Owner’s Manual](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li) — MOD pitch list, nine modules, 200 slots, SAVE, expression and firmware update workflow. (Manufacturer-authored joint manual body read on mirror; summary/FAQ excluded).
- [GE150 Max/Max Li manufacturer product](https://www.mooeraudio.com/products/235.html) — Explicit two editions and 200 factory presets. (Manufacturer joint product body read).

<!-- firmware-pitch:MOOER::GE150 Max Li ends -->

<!-- model-images:MOOER::GE150 Max Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Max Li powered-on top view**

[![MOOER GE150 Max Li powered-on top view](images/mooer-ge150-max-li-top-8d4f550f2892.jpg)](images/mooer-ge150-max-li-top-8d4f550f2892.jpg)

[Image source](https://mooer.jp/products/mooer-ge150max-li). Straight overhead black GE150 Max Li, explicit Li badge, colourful expression tread, all eight footswitches, lit 02A US Blues Clean screen and illuminated controls/rings. Battery icon is illustrative, not a runtime measurement.

**MOOER GE150 Max Li rear ports**

[![MOOER GE150 Max Li rear ports](images/mooer-ge150-max-li-rear-2009ae840b82.jpg)](images/mooer-ge150-max-li-rear-2009ae840b82.jpg)

[Image source](https://mooer.jp/products/mooer-ge150max-li). Full straight rear: AUX IN, INPUT, quarter-inch OUTPUT L (MONO)/R, XLR OUT L/R, LIFT/GND switch, PHONES, USB-C marked OTG, rocker power and DC 9V 1.5A center-negative marking. Standard Max 300mA marking does not apply. XLRs are outputs, not mic inputs; no FX loop, external EXP or dedicated physical MIDI shown.

</details>
<!-- model-images:MOOER::GE150 Max Li ends -->


Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-MAX-LI source begins -->

**Checked 2026-10-15. Partial, eligible guitar multi-effects.** Battery-equipped Max Li, not non-Li Max and not a manufacturer model named Pro Max. Sources distinguish the actual manufacturer manual from a mirror site's autogenerated introductory specifications.

### Required comparison

| Field | Evidence-backed finding / unresolved limitation |
|---|---|
| Expression | Built-in volume/expression pedal with toe switch. No external EXP socket in the complete manual rear-panel inventory [M] |
| Knobs / footswitches / buttons | **3 / 8 / 6**: MASTER, SELECT, MODE; A/B/C/D, bank up/down, TUNER, TAP; six small function buttons. Rear power/ground switches and toe switch are separate; encoder pushes are not counted twice [M,J] |
| Screen | **3.5-inch color LCD**. Explicit touchscreen hardware specification remains unverified [G,M] |
| Dimensions | Manual **326×204×63 mm L×W×H** versus official regional page **326.5×204.2×55.7 mm**; unresolved discrepancy, not averaged. **Large** under either horizontal orientation [M,J] |
| Weight | **1.73 kg**, consistent between manual and regional page; non-Li weight must not be copied [M,J] |
| Power | **9 V DC, 1.5 A specified supply, center-negative**. This is not the non-Li 300-mA specification and not a measured consumption test [M,J] |
| Battery | **7.4 V, 2000 mAh, 14.8 Wh lithium-ion**, approximately **9 hours manufacturer-rated**. USB-powered operation or charging is not established merely by USB-C presence [M,J] |
| Simultaneous processing | **9 modules**, one selected effect in each. Number of categories is not a license to duplicate arbitrary algorithms [M] |
| Category choices | **FX12, drive28, amp55, cabinet26, noise suppression3, EQ4, modulation25, delay9, reverb8 = 170**. Counted from this model's actual manual appendix; includes amps/cabs and excludes empty import slots [M] |
| Presets | **200 locations = 50 banks×4**, factory content with save/overwrite to user-selected destinations. These are editable locations, not 200 factory plus another 200 user slots [M,G] |
| Synth / acoustic simulator | No dedicated synthesizer or electric-to-acoustic simulator identified in the inspected appendix. Three acoustic amp models and an acoustic cabinet do not establish electric-to-acoustic conversion [M] |
| IR / proprietary models | **20 cabinet import slots**, WAV24-bit/44.1kHz/512 samples or GIR; **20 separate GNR amp slots**, MNRS workflow. No onboard capture creation established [M,G] |
| NAM | Max-family **A2 conversion/import in V2.1.6**, August2026 global release notes; not native loading. Match firmware and importer region; AMP import distinguishes PREAMP SAMPLE and ENTIRE SAMPLE [D] |
| Audio input | One6.35-mm unbalanced mono instrument input; **3.5-mm stereo aux according to the actual manual**. Official regional page labels aux mono, retained as a source conflict [M,J] |
| Audio outputs | Two6.35-mm unbalanced mono outs, two balanced XLR outs, dedicated3.5-mm stereo headphones [M] |
| Other connections | USB-C and DC. No microphone/phantom input, external loop, external EXP or DIN/TRS MIDI in complete rear inventory. XLR outputs are not mic inputs [M] |
| Configuration | Windows/macOS Studio full editor, preset backups, import and update. Global current package lists Win10+/macOS10.13+; older manuals/other regions differ. Mobile OTG audio is not a mobile editor; Linux editor unverified [D,M] |
| USB audio | Computer/OTG recording and playback documented. Exact channels, USB-MIDI and bus-power details remain unverified [M] |
| Practice/live | **80-second stereo looper**,40 rhythms+10 metronomes, tuner, tap tempo, CTRL multi-module switching, globalEQ and conditional delay/reverb spillover [M,J] |
| Used IDR | **?**, no condition-verified current offer obtained |
| New IDR | **? for an exact dated item offer**; collection-index discovery below is not promoted to a checkout-verifiable price |

### Shopee evidence

An indexed [Shopee MOOER collection](https://shopee.co.id/list/Mooer) exposed the title **MOOER GE150 MAX Li Black Multi-Effects Guitar Pedal** at **Rp3.500.000**. Direct collection retrieval returned a different older assortment without that item; no exact shop/item identifier or selected variation was established. Preserve the amount as **collection-index-only discovery**, not a verified current new-price range.

The [mixed GE150 family listing, shop3012339/item24292677095](https://shopee.co.id/Mooer-GE150-PRO-Li-GE-150-PRO-GE150PRO-GE150-MAX-GE150-MAX-Li-Guitar-Effect-Amp-Modelling-Multi-Effects-Pedal-i.3012339.24292677095) failed to reopen. A separate seller's **Pro Max** preorder title is not automatically Max Li. Case-only hits were excluded. None of these limitations proves Indonesian unavailability; no used-price percentage or guessed exchange conversion is used.

### Sources and inspection limits

[M] MOOER-authored shared **GE150 Max/Max Li Owner's Manual**, actual manual text beginning at the **USER MANUAL** section in [this mirror](https://www.notice-facile.com/en/manual/1631674/mooer%2Bge150-max-li). Controls, ports, saving, full specifications and all algorithm categories were read. Ignore the site's preceding autogenerated specification table/FAQ: its dimensions, power, drum count and sample-rate claims disagree with the actual manual. The PDF download did not open; no PDF or panel-image visual inspection is claimed.

[J] [Official Japan Max Li page](https://mooer.jp/products/mooer-ge150max-li), used for Li-specific battery/power/weight and as the second dimensional source.

[G] [Global Max/Max Li product page](https://www.mooeraudio.com/products/235.html), indexed manufacturer text; direct403.

[D] [Manufacturer GE150-family downloads/release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed August2026 conversion update. China/global version numbering and minimum OS requirements are not assumed interchangeable.

The manual's dynamic-range fields contain values in dBu copied from maximum levels; these are not published here as valid dynamic-range measurements. Outstanding: dimension conflict, explicit touch, exact USB functions, model-specific current used/new pricing and physical-unit firmware/region confirmation. **Next queued hardware: GE1000 Li, followed by missing ever-owned processors.**
<!-- MOOER-GE150-MAX-LI source ends -->

### GE150 Max Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and screen): 3/8/6
- **Published dimensions and weight** (Hardware, expression and screen): Same dimensional disagreement as Max;1.73kg
- **Screen** (Hardware, expression and screen): **3.5-inch color LCD**, touch unverified
- **Size classification** (Hardware, expression and screen): Large
- **Simultaneous processing / factory choices** (Processing, memory, IR and NAM): Same expressly shared Max-family architecture
- **Presets** (Processing, memory, IR and NAM): **200 editable**
- **IR / captures / NAM** (Processing, memory, IR and NAM): Same documented capacities; battery does not change the import format
- **Audio/control ports** (Connections, power and applications): Same Max-family ports; manual stereo aux conflicts with regional mono-aux line
- **Power and battery** (Connections, power and applications): **9V/1.5A center-negative supply;7.4V2000mAh14.8Wh**,about9h rated
- **Software / recording / practice** (Connections, power and applications): Same functions; eight switches are not eight simultaneous processing modules
- **Used IDR** (Separate IDR evidence): ?
- **Model-specific retail evidence** (Separate IDR evidence): ?
- **Unresolved marketplace evidence** (Separate IDR evidence): Collection-index-only **Rp3.500.000** without exact item ID; not promoted to a verified current offer

Sources: [effects/findings/2026-10-15-mooer-ge150-max-li.md](MOOER.md#ge150-max-li)<!-- historical-link:mooer-033 -->, [effects/shopee-multifx-6.md](../research-state.json)<!-- historical-link:mooer-034 -->. No legacy file was deleted.

### Preserved sixth Shopee expansion shared comparison

Historical2026-10-15 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Initial findings commit** (Individual commits): `4c517769bf6ebe3343491669c0b8dbfa2876639d`
- **Follow-up correction** (Individual commits): All remaining source conflicts retained

[Original shared source](../research-state.json)<!-- historical-link:mooer-035 -->,retained pending complete navigation/provenance audits.

## GE150 original

<!-- firmware-pitch:MOOER::GE150 original begins -->
### Firmware and pitch audit — MOOER GE150 original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2019-09-17 (manufacturer public introduction). Official MOOER Audio demonstration publication; public-introduction proxy, not verified first retail shipment. Original two-switch GE150, not Pro/Plus/Max or Li. [launch 1](https://www.youtube.com/watch?v=Cq4mUCPSCeU) |
| Firmware / latest verification | 1.3.8 (listed update bundle) — Located; latest status unverified. Current original-model page lists 1.3.8 Windows/Mac above 1.3.7 and supplies firmware-update instructions. Version of internal payload not independently extracted. All listed packages/manuals share 2024-06-26 upload timestamp, so firmware release date and elapsed support span remain unverified. Notes stop at 1.3.7; no 1.3.8-specific change log located. [firmware 1](https://www.mooeraudio.com/companyfile/GE150-Downloads-146.html) [firmware 2](https://www.mooeraudio.com/product/GE150-228.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Original manual MOD inventory lists PITCH SHIFT (whammy-style pitch shifting) and DETUNE (fine pitch adjustment). Explicit polyphonic input tracking, measured latency and numeric pitch range not established by checked pages. [pitch 1](https://manualmachine.com/mooer/ge150/2523710-user-manual/) [pitch 2](https://www.mooeraudio.com/product/GE150-228.html) [pitch 3](https://www.mooeraudio.com/companyfile/GE150-Downloads-146.html) |
| Pitch / preset recall | 200 preset locations per manufacturer. Manual SAVE chooses destination slot and edits preset name. Pitch configurations can be stored as presets; physical expression-position recall and exact saved controller scope remain unresolved. |
| Pitch / DSP resources | Pitch Shift and Detune are alternative selections in the MOD category; simultaneous use of both is not established. Manufacturer advertises up to nine effect stages. No per-pitch numerical DSP percentage located; 1.3.7 boot DSP-error fix is not a processing-cost measurement. |
| Pitch / qualifications | Manual printed pp10 and25 visually inspected from original-English page images; machine-translated Scribd text was not used. No Pro/Plus/Max algorithm or firmware compatibility transferred. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Audio — original GE150 demonstration](https://www.youtube.com/watch?v=Cq4mUCPSCeU) — Published 2019-09-17; introduction proxy. (Official-channel indexed publication and description read).
- [Original GE150 downloads](https://www.mooeraudio.com/companyfile/GE150-Downloads-146.html) — Lists 1.3.8 Win/Mac and 1.3.7; identical 2024-06-26 timestamps across files; 1.3.7 fixes boot DSP error. (Manufacturer exact-model download list and update instructions read).
- [Original GE150 product](https://www.mooeraudio.com/product/GE150-228.html) — 200 presets, up to nine effect types and USB firmware updates; old 1.1.x downloads remain separate from current support list. (Manufacturer product page read).
- [Original GE150 English manual — page images](https://manualmachine.com/mooer/ge150/2523710-user-manual/) — SAVE destination/name and MOD Pitch Shift/Detune inventory. Page-image SHA256: 1118c9a0ef3b02cf32e5eceae973358b37e3a2f602689124c9f8f712a134baf2; 7fc1a02f294c871df91d35f0db9929877f4dc953ba279419e0f580ea576a228b. (Manufacturer-authored mirrored page images 12 and27 visually inspected (printed pp10,25)).

<!-- firmware-pitch:MOOER::GE150 original ends -->

<!-- model-images:MOOER::GE150 original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER original GE150 powered controls**

[![MOOER original GE150 powered controls](images/mooer-ge150-original-top-cdc063e3256d.jpg)](images/mooer-ge150-original-top-cdc063e3256d.jpg)

[Image source](https://www.musicradar.com/reviews/ge150-amp-modeller-and-multi-fx). Visually checked: original two-switch GE150, complete illuminated control surface with P013 PowerBell Dist display and active indicators. Near-overhead view has slight perspective; exact orthographic top-down view remains pending.

**MOOER original GE150 rear ports**

[![MOOER original GE150 rear ports](images/mooer-ge150-original-rear-f3bfe5c66ef8.jpg)](images/mooer-ge150-original-rear-f3bfe5c66ef8.jpg)

[Image source](https://www.gear4music.com/Guitar-and-Bass/Mooer-GE150-Multi-Effects-Pedal/34P9). Visually checked: complete original GE150 rear connector row: AUX IN, INPUT, LEFT/MONO and RIGHT outputs, PHONES, square USB Type-B, separate micro-USB OTG and DC inlet. Labels have low contrast but remain readable.

</details>
<!-- model-images:MOOER::GE150 original ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-ORIGINAL source begins -->

Checked **2026-10-14**. **Partial new record**, separate from GE150 Plus, Pro, Max and their Li versions. [Manufacturer product specifications][MOOER-GE150-ORIGINAL-P] and [editor downloads][MOOER-GE150-ORIGINAL-D] support this baseline.

| Field | Established / unresolved |
|---|---|
| Expression | Built-in; external support and toe-switch details ? |
| Controls | Rotary/buttons ?; **2 footswitches**, also distinguished from Pro's four in the manufacturer's [Pro introduction][MOOER-GE150-ORIGINAL-PRO] |
| Display | Screen present; diagonal, color mode and explicit touch specification remain ? in this pass |
| Size / weight | **230×155.99×32.8 mm; 1 kg**; medium |
| Processing | **Up to 9 stages, 151 effects/models**; 55 amps; remaining per-category counts ? |
| Presets | **200 locations**; factory-filled/editable split ? |
| Synth / acoustic simulator | ? / ?; not copied from a sibling model |
| Ports | ¼-inch mono input; 2×¼-inch mono outputs; ⅛-inch aux/phones; **micro-USB OTG**; separate computer USB connection, connector type not established here |
| Power | **9 V center-negative, 300 mA**; battery and USB-powered operation ? |
| IR | Manufacturer advertises **26 user slots**; WAV, **24-bit/44.1 kHz, 512 points** |
| NAM | **Unverified for original GE150**. New Plus/Pro/Max conversion support is not transferred to this hardware |
| Apps | **Windows/macOS editor**; listed older OS versions do not certify current OS compatibility |
| Extras | **80 s looper; 40 rhythms +10 metronomes**; mobile OTG recording |

The product specification table transposes the headings for 9 and 151. The same page's feature text clearly distinguishes nine simultaneous effect types from 151 library choices; it does not establish 151 simultaneous blocks.

### Shopee Indonesia

Retail indexed ask **Rp2.744.000**, [Vin's Music Store][MOOER-GE150-ORIGINAL-S1]. Separate retail asks **Rp1.995.000** [Mickey Mouse][MOOER-GE150-ORIGINAL-S2] and **Rp1.950.000** [Adventure][MOOER-GE150-ORIGINAL-S3] are explicitly **sold out** in indexed evidence. Keep availability separate rather than present an active market range. Explicitly used-condition quote: **?**. A Fullset/box title alone does not establish used condition. Checkout stock, authenticity, warranty and shipping remain unverified.

[MOOER-GE150-ORIGINAL-P]: https://www.mooeraudio.com/product/GE150-228.html
[MOOER-GE150-ORIGINAL-D]: https://www.mooeraudio.com/companyfile/GE150-Downloads-146.html
[MOOER-GE150-ORIGINAL-PRO]: https://www.mooeraudio.com/products/207.html
[MOOER-GE150-ORIGINAL-S1]: https://shopee.co.id/MOOER-GE150-Amp-Modelling-Multy-Effectd-Pedal-i.31173885.27012912747
[MOOER-GE150-ORIGINAL-S2]: https://shopee.co.id/Efek-Gitar-MOOER-GE150-AMP-Modelling-Multi-Effects-Pedal-Guitar-GE-150-i.19700013.17490614613
[MOOER-GE150-ORIGINAL-S3]: https://shopee.co.id/MOOER-GE150-Guitar-Multi-Effects-Processor-Pedal-Efek-Gitar-Digital-MOOER-GE-150-i.154467850.29914613151

**Next:** retrieve a complete original manual/panel for controls, screen and preset rules; confirm current original-model firmware and active used/new offers. New-family presets cannot automatically be imported back into original GE150.
<!-- MOOER-GE150-ORIGINAL source ends -->

### GE150 original — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **External expression / toe** (Built-in expression): ? / ?
- **K/F/B** (Built-in expression): ?/2/?
- **Dimensions; weight** (Built-in expression): 230×155.99×32.8; 1 kg
- **Size** (Built-in expression): Medium
- **Used IDR** (Built-in expression): ?
- **Retail IDR observation** (Built-in expression): Rp2.744.000; separate Rp1.950.000 and Rp1.995.000 **sold-out** asks
- **Display type** (2. Displays): Screen present
- **Diagonal** (2. Displays): ?
- **Monochrome / color** (2. Displays): ?
- **Touch** (2. Displays): ?
- **Simultaneous stages; categories / choices** (3. Processing, presets and loading): Up to 9 stages, 151 models, 55 amps; per-category counts ?
- **Preset storage** (3. Processing, presets and loading): 200 locations; factory/editable split ?
- **Acoustic simulation / synth** (3. Processing, presets and loading): ? / ?
- **IR / NAM** (3. Processing, presets and loading): **26 user IR slots** in official page; 24-bit/44.1 kHz/512; NAM unverified on original
- **Physical ports, excluding DC input** (4. Audio/control connections): ¼-inch mono input; 2×¼-inch outputs; ⅛-inch aux/phones; micro-USB OTG and separate computer USB connection, type ?
- **Power / batteries** (5. Power, software and practice/live features): **9V center-negative/300mA**; battery/USB power ?
- **Configuration apps** (5. Power, software and practice/live features): Windows/macOS editor; current OS compatibility ?
- **Other documented functions** (5. Power, software and practice/live features): 80 s looper;40 rhythms+10 metronomes; mobile OTG recording

Sources: [effects/findings/2026-10-14-mooer-ge150.md](MOOER.md#ge150-original)<!-- historical-link:mooer-003 -->, [effects/shopee-multifx.md](../research-state.json)<!-- historical-link:mooer-004 -->. No legacy file was deleted.

## GE150 Plus

<!-- firmware-pitch:MOOER::GE150 Plus begins -->
### Firmware and pitch audit — MOOER GE150 Plus

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-09-10 (verified Japanese sales-start proxy; first worldwide shipment unresolved). MOOER Japan explicitly dates standard GE150 Plus sales start September10,2025; its Plus Li October1 entry is separate. Warwick’s exact Plus/Plus Li announcement dated September10 independently describes both editions as available. These are regional sales/announcement evidence, not authentication of first worldwide shipment. The recap span uses this qualified Japanese date; the GE150 Max worldwide date and May2025 manual filename are not transferred to Plus. [launch 1](https://mooer.jp/pages/news) [launch 2](https://www.mooeraudio.com/products/236.html) [launch 3](https://shop.warwick.de/en/Blog/Mooer-GE150-Plus-GE150-Plus-Li) |
| Firmware / latest verification | 2.1.3 (August 2026 entry) — Located; latest status unverified. Current English/Chinese firmware notes identify Plus 2.1.3 in August 2026 with NAM A2 conversion and bug fixes. Same version label also appears in older January notes (English January 16, Chinese January 15), before April 2.1.2; exact build lineage unresolved. Installer payload not inspected. Uniform upload dates are not device-release days. Chinese native-A2-Lite supplemental claim conflicts with its conversion bullet and the English notes/official NAM roadmap; native support not verified. Release-to-update interval uses the explicitly qualified Japanese sales-start proxy, not a verified first worldwide shipment. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) [firmware 3](https://www.mooeraudio.com/news/29.html) |
| Firmware / release date | 2026-08 (month precision) |
| Firmware / release-to-update duration | 0.89–0.97 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Exact shared Plus/Plus Li manufacturer manual lists Pitch Shift, Detune and Octave in MOD. It does not explicitly classify simultaneous-note handling as polyphonic or monophonic; octave presence does not prove chord transposition. [pitch 1](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416) |
| Pitch / preset recall | 198 editable slots, 66 banks × 3; factory-filled subset unresolved. SAVE stores edits; expression mappings and volume settings are per preset. Held-pedal recall behavior untested. |
| Pitch / DSP resources | Nine simultaneous modules, one chosen algorithm per module. Pitch Shift shares MOD with other modulation choices; no separate additional pitch block. No isolated pitch DSP percentage, processor-load allocation table or hardware measurement located. |
| Pitch / qualifications | Manual names both Plus editions; no Pro preset count or GS1000 Poly Shift classification transferred. Current firmware library not independently enumerated. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Japan release news](https://mooer.jp/pages/news) — Plus Japanese sales 2025-09-10, separate from Plus Li October entry; worldwide first unresolved. (Manufacturer regional dated entry read).
- [GE150 Plus/Plus Li manufacturer product](https://www.mooeraudio.com/products/236.html) — Exact two editions, 198 slots; manual filename date not hardware launch. (Manufacturer joint product read).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — Plus 2.1.3 August 2026; conversion; same version label reused in January history. (Manufacturer downloads and changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Plus 2.1.3 August 2026; earlier chronology and native-versus-converted contradiction. (Manufacturer downloads and changelog read).
- [MOOER NAM A2 roadmap](https://www.mooeraudio.com/news/29.html) — GE150 Plus/Pro/Max A2 conversion, separate from native A2 Lite models. (Manufacturer support table read).
- [GE150 Plus/Plus Li Owner’s Manual](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416) — Pitch Shift/Detune/Octave; nine modules; 198 slots; SAVE and expression mapping. (Manufacturer-authored manual body read on mirror; generated diagram descriptions excluded).
- [Warwick Mooer GE150 Plus & GE150 Plus Li announcement](https://shop.warwick.de/en/Blog/Mooer-GE150-Plus-GE150-Plus-Li) — September10,2025 article names standard and Li editions and describes both as available; corroborates regional introduction period, not exact global first shipment. (Dated distributor announcement read2026-11-22).

<!-- firmware-pitch:MOOER::GE150 Plus ends -->

<!-- model-images:MOOER::GE150 Plus begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Plus powered-on top view**

[![MOOER GE150 Plus powered-on top view](images/mooer-ge150-plus-top-42a4c45d1522.jpg)](images/mooer-ge150-plus-top-42a4c45d1522.jpg)

[Image source](https://mooer.jp/products/mooer-ge150plus). Straight overhead white standard GE150 Plus, three footswitches, full built-in expression pedal and illuminated 02A US Blues Clean screen, module/button indicators and A ring. Exact Plus branding; not Pro or Plus Li.

**MOOER GE150 Plus rear ports**

[![MOOER GE150 Plus rear ports](images/mooer-ge150-plus-rear-2f9dd851f96c.jpg)](images/mooer-ge150-plus-rear-2f9dd851f96c.jpg)

[Image source](https://mooer.jp/products/mooer-ge150plus). Full straight rear panel: AUX IN, INPUT, OUTPUT L (MONO)/R, PHONES, USB-C labeled OTG, rocker power and DC 9V 300mA center-negative marking. No FX loop, XLR, dedicated physical MIDI or external EXP in this panel; USB functions follow the manual.

</details>
<!-- model-images:MOOER::GE150 Plus ends -->


<!-- comparison evidence begins -->

Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-PLUS source begins -->

**Checked 2026-10-15. Partial, eligible guitar multi-effects.** Not original GE150, GE150 Pro or Plus Li. Unresolved fields remain explicit. The companion Li specification is used only where the manufacturer expressly identifies shared hardware/functions.

### Hardware and display

| Field | Finding / source |
|---|---|
| Expression | Built-in volume/expression with toe switch; no external EXP socket in the complete connector inventory [M,J] |
| Knobs / footswitches / buttons | **3 / 3 / 6**: MASTER, SELECT, MODE; A/B/C; PLAY, SAVE, EXP, TAP, RHYTHM, SYSTEM. Encoder presses count once; rear power and toe switches separate [M] |
| Screen | **2.8-inch color LCD**. The actual manual's parameter-editing instructions explicitly describe green selection backgrounds and the looper describes red onscreen progress bars. This is screen-color evidence, not inferred from status LEDs. **Touchscreen specification remains unverified**; retailer touch wording is not promoted to primary verification [M] |
| Dimensions / mass | Manual: **256×145×54 mm L×W×H, 860 g**. Japanese official product page: **255.7×142.4×34.4 mm, 926 g**. Conflict unresolved; do not average or mix these values [M,J] |
| Size bin | Definitely not compact. Normal playing-width/depth mapping needs authoritative confirmation for a strict medium classification; keep axis caveat rather than rotate to force a fit |

### Effects, storage and loading

| Field | Finding / source |
|---|---|
| Simultaneous processing | **9 modules**, one chosen effect per module; no evidence of freely duplicating arbitrary blocks [J,M] |
| Category counts | **FX12, drive28, amp55, cabinet26, noise suppression3, EQ4, modulation25, delay9, reverb8 = 170**. Calculated from the actual manual appendix; includes amps/cabs, excludes empty import slots [M] |
| Presets | **198 editable locations, 66 banks×3**. Factory-filled count not independently established; not 198 factory plus 198 extra user slots [M] |
| Synth / acoustic | No dedicated synthesizer or electric-to-acoustic simulator identified in the inspected appendix. Three acoustic **amp** models and an acoustic cabinet are present; these are not acoustic conversion [M] |
| IR | **20 user cabinet slots**, 512-sample, 24-bit/44.1-kHz WAV. Twenty separate GNR amp slots; GIR/MNRS and WAV imports are distinguished [M,D] |
| NAM | **A2 conversion/import with Plus V2.1.3**, according to the August 2026 global release notes. Not native loading. AMP module only; preamp/pedal versus entire-amp captures have separate import destinations [D,N] |
| Proprietary captures | MNRS GNR/GIR playback; no onboard capture-creation claim established [M,J] |

### Ports, power, software and live use

| Field | Finding / source |
|---|---|
| Audio | 1×6.35-mm mono input; 2×6.35-mm unbalanced mono outputs; separate 3.5-mm stereo headphones and aux [M] |
| Data/control | USB-C editing/update/audio/OTG and DC input. No XLR, microphone/phantom, external FX loop, external EXP or physical DIN/TRS MIDI in complete panel inventory [M] |
| Power | **9 V DC center-negative, published 300 mA specification**. Standard model has no internal Li battery. USB-powered operation not established; USB audio is not proof of bus power [M,J] |
| Apps | Full **Windows/macOS MOOER Studio** editing, backup and import. Global update page lists Win10+/macOS10.13+; older manual lists macOS10.11+. Preserve installer/revision differences. No verified mobile/Linux full editor [M,D] |
| Audio interface | USB/OTG recording and playback documented; exact channel count and computer-driver details remain unverified [M] |
| Practice/live | **80-second stereo looper**, 40 rhythms +10 metronomes, tuner, global EQ, output-selective cab bypass and conditional delay/reverb spillover between compatible patches [M,J] |

### IDR price and Shopee evidence

**Verified current used IDR: ?; verified model-specific new IDR: ?.** The saved [Shopee mixed Plus/Plus Li preorder item 57810886739, shop1696008947](https://shopee.co.id/Mooer-GE150-Plus-GE150-Plus-Li-Compact-Guitar-Pedal-Multi-Effects-Processor-Preamp-Cab-Sim-Reverb-i.1696008947.57810886739) could not be reopened. Its earlier mixed-variant amount is not assigned to this non-Li model. New targeted searches did not yield a dependable exact current offer. This is an access/evidence limitation, not proof of Indonesian unavailability. No guessed secondhand discount or FX conversion is used.

### Sources and inspection limits

[M] MOOER-authored Plus/Plus Li Owner's Manual, [actual PDF](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416.pdf), [HTML transcription](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416). Read numbered controls, connector definitions, save operations, specifications and the complete effect appendix. Color confirmed from original Parameter editing and Looper instructions, not the mirror's generated diagram descriptions. PDF screenshots failed with cache-miss errors; no visual inspection is claimed.

[J] [Official Japanese Plus page](https://mooer.jp/products/mooer-ge150plus). Its erroneous dynamic-range lines repeat maximum-level values; those are not copied as measured dynamic range.

[D] [Global GE150 Plus/Pro/Max downloads and release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed primary text; global and China installers have different version/minimum-OS listings and are not assumed interchangeable.

[N] [Manufacturer August 2026 NAM roadmap](https://www.mooeraudio.com/news/29.html).

[G] [Global Plus/Plus Li product page](https://www.mooeraudio.com/products/236.html), indexed manufacturer description; direct fetch returned403.

**Correction 2026-10-15:** color display is now established from the manual, replacing the earlier unknown. Keep physical-specification conflict, touch, USB power/channels and current used/new prices open. Other queued GE150 variants have their own findings; do not repeat or count this correction as a new model.
<!-- MOOER-GE150-PLUS source ends -->

### GE150 Plus — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **Simultaneous processing / factory choices** (Processing, memory, IR and NAM): 9 modules; **170 choices including amps/cabs**, category table below
- **Presets** (Processing, memory, IR and NAM): **198 editable,66×3**; factory-filled subset unverified
- **IR / captures / NAM** (Processing, memory, IR and NAM): 20 user cab IRs,512 samples,24-bit44.1kHz WAV;20 separate GNR amp slots; **A2 conversion in Plus2.1.3**, not native NAM
- **Audio/control ports** (Connections, power and applications): Mono6.35mm input;2×unbalanced6.35mm out;separate3.5mm stereo aux/phones;USB-C;DC
- **Power and battery** (Connections, power and applications): **9V center-negative,300mA published specification;no internal Li battery**. USB powering unverified
- **Software / recording / practice** (Connections, power and applications): Windows/macOS Studio editor;USB/OTG recording/playback,channels unverified;80s stereo looper,40 rhythms+10 metronomes,tuner,globalEQ,trails
- **Used IDR** (Separate IDR evidence): ?
- **Model-specific retail evidence** (Separate IDR evidence): ?
- **Unresolved marketplace evidence** (Separate IDR evidence): Saved mixed Plus/Plus Li preorder could not reopen; no per-variant price assigned

Sources: [effects/findings/2026-10-15-mooer-ge150-plus.md](MOOER.md#ge150-plus)<!-- historical-link:mooer-024 -->, [effects/shopee-multifx-6.md](../research-state.json)<!-- historical-link:mooer-025 -->. No legacy file was deleted.

### Preserved sixth Shopee expansion shared comparison

Historical2026-10-15 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **K/F/B** (Hardware, expression and screen): 3/3/6
- **Published dimensions and weight** (Hardware, expression and screen): Manual L256×W145×H54 mm,860g; regional page255.7×142.4×34.4 mm,926g — **conflict**
- **Screen** (Hardware, expression and screen): **2.8-inch color LCD**, touch unverified
- **Size classification** (Hardware, expression and screen): Not compact; W/D mapping and source discrepancy retained
- **Initial findings commit** (Individual commits): `4edfd824196dc1ba049de16a31db6eb720e638a1`
- **Follow-up correction** (Individual commits): `de6c0daae4b79f22a3dea837ae9c24e9def11f81`,screen color

[Original shared source](../research-state.json)<!-- historical-link:mooer-026 -->,retained pending complete navigation/provenance audits.

| Field | Finding / qualification |
|---|---|
| Ports / physical inventory | Mono6.35mm instrument input; two unbalanced6.35mm L/R outputs; separate3.5mm stereo AUX IN and PHONES; USB-C OTG/data and9VDC input. No XLR, FX loop, external EXP or physical MIDI connector in the documented panel inventory. This exposes existing evidence in the comparison without changing hardware claims. |
| I/O / cabinet-channel coverage | CAB SIM THRU selects L/R treatment across main outputs, headphones and OTG audio. **ON applies CAB; THRU bypasses it.** With differing L/R states, CAB is placed last by default. These are channel settings, not independently selectable settings for every socket or global-volume assignment. [Source scope](#ge150-plus--io-comparison-and-output-channel-scope). |
| USB / OTG level scope | Mobile playback input level is adjusted on the mobile device; SYSTEM OTG LEVEL adjusts USB OTG output volume. Numeric range, audio channels, driver requirements and USB power remain unverified. |

<!-- comparison evidence ends -->

### GE150 Plus — I/O comparison and output-channel scope

Checked **2026-11-06** against the retained manufacturer-authored [Plus/Plus Li manual transcription](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416), Connections, OTG Function and System Settings. Exact-model title, numbered ports and architecture match the preserved original. Original text only; generated diagram descriptions excluded. No revision date or current-firmware equivalence established; PDF retrieval failed.

This fixes comparison coverage, not the preserved physical-size/mass conflict or mixed-variant market gap. No local download, visual inspection or device operation.



### GE150 Plus — first-pass display uncertainty and later correction

Preserved 2026-11-04 from historical Git blob `1460b41fbfc5652d07b0fbf351de3fb2af603d35`. This complete earlier 2026-10-15 source predates the retained screen-color correction. Its color unknown and screenshot-access limitations describe that first pass; the later original-manual text evidence above remains current. Touchscreen, physical-specification conflicts and other unresolved fields retain their existing qualifications. Earlier continuation notes are historical.

<!-- MOOER-GE150PLUS-EARLY source begins -->

**Checked 2026-10-15. Partial, eligible guitar multi-effects.** Not original GE150, GE150 Pro or Plus Li. First-pass research is complete to the evidence available below; unresolved fields remain explicit. The companion Li specification is used only where the manufacturer expressly identifies shared hardware/functions.

### Hardware and display

| Field | Finding / source |
|---|---|
| Expression | Built-in volume/expression with toe switch; no external EXP socket in the complete connector inventory [M,J] |
| Knobs / footswitches / buttons | **3 / 3 / 6**: MASTER, SELECT, MODE; A/B/C; PLAY, SAVE, EXP, TAP, RHYTHM, SYSTEM. Encoder presses count once; rear power and toe switches separate [M] |
| Screen | **2.8-inch LCD**. Color mode and explicit touchscreen specification remain unverified from the successfully inspected primary material. Retailer touchscreen wording is not promoted to primary verification [M] |
| Dimensions / mass | Manual: **256×145×54 mm L×W×H, 860 g**. Japanese official product page: **255.7×142.4×34.4 mm, 926 g**. Conflict unresolved; do not average or mix these values [M,J] |
| Size bin | Definitely not compact. Normal playing-width/depth mapping needs authoritative confirmation for a strict medium classification; keep axis caveat rather than rotate to force a fit |

### Effects, storage and loading

| Field | Finding / source |
|---|---|
| Simultaneous processing | **9 modules**, one chosen effect per module; no evidence of freely duplicating arbitrary blocks [J,M] |
| Category counts | **FX12, drive28, amp55, cabinet26, noise suppression3, EQ4, modulation25, delay9, reverb8 = 170**. Calculated from the actual manual appendix; includes amps/cabs, excludes empty import slots [M] |
| Presets | **198 editable locations, 66 banks×3**. Factory-filled count not independently established; not 198 factory plus 198 extra user slots [M] |
| Synth / acoustic | No dedicated synthesizer or electric-to-acoustic simulator identified in the inspected appendix. Three acoustic **amp** models and an acoustic cabinet are present; these are not acoustic conversion [M] |
| IR | **20 user cabinet slots**, 512-sample, 24-bit/44.1-kHz WAV. Twenty separate GNR amp slots; GIR/MNRS and WAV imports are distinguished [M,D] |
| NAM | **A2 conversion/import with Plus V2.1.3**, according to the August 2026 global release notes. Not native loading. AMP module only; preamp/pedal versus entire-amp captures have separate import destinations [D,N] |
| Proprietary captures | MNRS GNR/GIR playback; no onboard capture-creation claim established [M,J] |

### Ports, power, software and live use

| Field | Finding / source |
|---|---|
| Audio | 1×6.35-mm mono input; 2×6.35-mm unbalanced mono outputs; separate 3.5-mm stereo headphones and aux [M] |
| Data/control | USB-C editing/update/audio/OTG and DC input. No XLR, microphone/phantom, external FX loop, external EXP or physical DIN/TRS MIDI in complete panel inventory [M] |
| Power | **9 V DC center-negative, published 300 mA specification**. Standard model has no internal Li battery. USB-powered operation not established; USB audio is not proof of bus power [M,J] |
| Apps | Full **Windows/macOS MOOER Studio** editing, backup and import. Global update page lists Win10+/macOS10.13+; older manual lists macOS10.11+. Preserve installer/revision differences. No verified mobile/Linux full editor [M,D] |
| Audio interface | USB/OTG recording and playback documented; exact channel count and computer-driver details remain unverified [M] |
| Practice/live | **80-second stereo looper**, 40 rhythms +10 metronomes, tuner, global EQ, output-selective cab bypass and conditional delay/reverb spillover between compatible patches [M,J] |

### IDR price and Shopee evidence

**Verified current used IDR: ?; verified model-specific new IDR: ?.** The saved [Shopee mixed Plus/Plus Li preorder item 57810886739, shop1696008947](https://shopee.co.id/Mooer-GE150-Plus-GE150-Plus-Li-Compact-Guitar-Pedal-Multi-Effects-Processor-Preamp-Cab-Sim-Reverb-i.1696008947.57810886739) could not be reopened. Its earlier mixed-variant amount is not assigned to this non-Li model. New targeted searches did not yield a dependable exact current offer. This is an access/evidence limitation, not proof of Indonesian unavailability. No guessed secondhand discount or FX conversion is used.

### Sources and inspection limits

[M] MOOER-authored Plus/Plus Li Owner's Manual, [actual PDF](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416.pdf), [HTML transcription](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416). Read numbered controls, connector definitions, save operations, specifications and the complete effect appendix. PDF screenshots of controls, ports and specifications failed with cache-miss errors; no visual inspection is claimed. Do not rely on generated diagram descriptions or the mirror's Q&A.

[J] [Official Japanese Plus page](https://mooer.jp/products/mooer-ge150plus). Its erroneous dynamic-range lines repeat maximum-level values; those are not copied as measured dynamic range.

[D] [Global GE150 Plus/Pro/Max downloads and release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed primary text; global and China installers have different version/minimum-OS listings and are not assumed interchangeable.

[N] [Manufacturer August 2026 NAM roadmap](https://www.mooeraudio.com/news/29.html).

[G] [Global Plus/Plus Li product page](https://www.mooeraudio.com/products/236.html), indexed manufacturer description; direct fetch returned403.

**Resume after this commit:** GE150 Plus Li. Keep this model's physical-specification conflict, display color/touch, USB power/channels and current used/new prices open; do not label it fully verified.
<!-- MOOER-GE150PLUS-EARLY source ends -->

## GE150 Plus Li

<!-- firmware-pitch:MOOER::GE150 Plus Li begins -->
### Firmware and pitch audit — MOOER GE150 Plus Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-09-10 (dated distributor availability-report proxy; first worldwide Li shipment unresolved). Warwick’s September10,2025 announcement explicitly names GE150 Plus Li and describes both standard and lithium editions as available. This is a distributor availability-report proxy, not authenticated first worldwide shipment. MOOER Japan separately gives October1,2025 for local Plus Li sales, later than the distributor report; standard Plus September10 Japanese date is not transferred to Li. Exact latest Li firmware still unverified, so no duration calculated. [launch 1](https://mooer.jp/pages/news) [launch 2](https://shop.warwick.de/en/Blog/Mooer-GE150-Plus-GE150-Plus-Li) |
| Firmware / latest verification | Not verified — Unverified. Shared Plus/Plus Li manual documents editor-based firmware updating. Current family notes name Plus 2.1.3 in August 2026 but do not explicitly name Li for that build; exact Li latest payload/version/date remain unverified. Older January notes reuse 2.1.3 before April 2.1.2, with English January 16 versus Chinese January 15. English A2 conversion also conflicts with Chinese native-A2-Lite supplement. These are family leads, not confirmed current Li support; no span calculated. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) [firmware 3](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Shared manufacturer Plus/Plus Li manual lists Pitch Shift, Detune and Octave in MOD. No explicit polyphonic or monophonic input-note specification located; not classified from the algorithm name alone. [pitch 1](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416) |
| Pitch / preset recall | 198 editable slots, 66 banks × 3; factory-filled subset unresolved. SAVE stores edits; expression and volume settings are per preset. Held-pedal recall untested. |
| Pitch / DSP resources | Nine simultaneous modules with one algorithm per module. Pitch Shift occupies MOD, sharing it with modulation choices. No isolated pitch DSP percentage or current-firmware resource-allocation table located. |
| Pitch / qualifications | Manual explicitly covers Li. No original GE150/Pro slot count, standard Plus firmware compatibility or GS1000 polyphony transferred. No hardware measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Japan release news](https://mooer.jp/pages/news) — Plus Li sales 2025-10-01 versus standard Plus 2025-09-10; worldwide first unresolved. (Manufacturer regional dated entries read).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — Plus 2.1.3 August 2026; Li not explicitly named for latest build; reused historical label. (Manufacturer current download/changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Matching Plus 2.1.3 lead; older date inconsistency and conversion/native contradiction. (Manufacturer current download/changelog read).
- [GE150 Plus/Plus Li Owner’s Manual](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416) — Both editions; firmware updater; MOD pitch effects; nine modules; 198 slots and per-preset expression. (Manufacturer-authored joint manual body read on mirror, generated diagram descriptions excluded).
- [Warwick Mooer GE150 Plus & GE150 Plus Li announcement](https://shop.warwick.de/en/Blog/Mooer-GE150-Plus-GE150-Plus-Li) — September10,2025 article explicitly describes both mains-powered Plus and rechargeable Plus Li as available. Availability-report proxy; Japanese Li release remains separately October1. (Dated distributor article read2026-11-22).

<!-- firmware-pitch:MOOER::GE150 Plus Li ends -->

<!-- model-images:MOOER::GE150 Plus Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Plus Li powered-on top view**

[![MOOER GE150 Plus Li powered-on top view](images/mooer-ge150-plus-li-top-0267d37b10af.jpg)](images/mooer-ge150-plus-li-top-0267d37b10af.jpg)

[Image source](https://mooer.jp/products/mooer-ge150plus-li). Straight overhead black GE150 Plus Li with explicit Li badge, multicolour expression tread, lit 02A US Blues Clean display, module/button indicators and blue A ring. Exact battery edition, three footswitches.

**MOOER GE150 Plus Li rear ports**

[![MOOER GE150 Plus Li rear ports](images/mooer-ge150-plus-li-rear-d57a736d6f42.png)](images/mooer-ge150-plus-li-rear-d57a736d6f42.png)

[Image source](https://mooer.jp/products/mooer-ge150plus-li). Full straight rear panel: AUX IN, INPUT, OUTPUT L (MONO)/R, PHONES, USB-C marked OTG, rocker power and DC 9V 1.5A center-negative marking. Standard Plus 300mA marking does not apply. No FX loop, XLR, dedicated physical MIDI or external EXP jack shown.

</details>
<!-- model-images:MOOER::GE150 Plus Li ends -->


<!-- comparison evidence begins -->

Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-PLUS-LI source begins -->

**Checked 2026-10-15. Partial guitar multi-effects record.** Separate rechargeable hardware, not a second name for non-Li Plus. Manufacturer's shared Plus/Plus Li manual explicitly covers both; no original-GE150 or Pro specifications are substituted.

| Required field | Evidence-backed value / limitation |
|---|---|
| Expression | Built-in volume/expression and toe switch; no external EXP input in complete connector inventory [M,J] |
| Knobs / footswitches / buttons | **3 / 3 / 6**; MASTER, SELECT, MODE; A/B/C; PLAY, SAVE, EXP, TAP, RHYTHM, SYSTEM. Rear power and toe switches separate [M] |
| Display | **2.8-inch color LCD**. Original parameter-editing instructions specify green selection backgrounds, and the looper instructions specify red onscreen progress bars. These are display-color evidence, not status-LED inference. **Explicit touchscreen specification remains unverified** [M] |
| Dimensions / weight | **256×145×54 mm L×W×H; 1.02 kg**, agreeing between manual and official Li page. Exact W/D relabelling not silently assumed; not compact [M,J] |
| Power | **9 V DC, 1.5 A specified supply, center-negative**. Not the non-Li 300-mA requirement. USB operation/charging not established; the USB-C audio connection alone proves neither [M] |
| Battery | **7.4 V, 2000 mAh, 14.8 Wh rechargeable lithium-ion; approximately 9-hour manufacturer rating**, not measured runtime [M,J] |
| Processing | **9 simultaneous modules**, one selected type per category [M,J] |
| Choices per category | FX12, drive28, amp55, cabinet26, NS3, EQ4, MOD25, delay9, reverb8 = **170** including amps/cabs, excluding empty import slots. Actual shared manual appendix counted [M] |
| Presets | **198 editable locations = 66×3**. Factory-filled subset unverified; do not add a second 198-user bank [M] |
| Synth / acoustic | No dedicated synth or electric-to-acoustic conversion algorithm identified in inspected appendix; three acoustic amps and an acoustic cabinet do not establish an acoustic simulator [M] |
| IR / models | **20 user cab slots**, WAV24-bit/44.1kHz/512 samples; **20 separate GNR amp slots**, GIR/MNRS supported [M,D] |
| NAM | GE150 Plus-family **A2 conversion** added in **V2.1.3**, August2026; not native NAM. Use matching regional firmware and importer; no blanket architecture/interchangeability claim [D] |
| Input/output | 6.35-mm mono input; two6.35-mm unbalanced mono outputs; separate3.5-mm stereo aux and headphones; USB-C; DC input [M] |
| Absent physical ports | No XLR mic/phantom, FX loop, external EXP or DIN/TRS MIDI in the full panel inventory [M] |
| Configuration | Windows/macOS Studio full editing, backups, import/update. Current global package minimums Win10+/macOS10.13+; older manual says10.11+. Mobile OTG audio is not a mobile editor [M,D] |
| Recording / practice | USB/OTG audio recording/playback; channel count unverified. **80s stereo looper,40 drum patterns+10 metronomes**, tuner, globalEQ, conditional delay/reverb spillover [M,J] |
| Used IDR / new IDR | **? / ?**, no dependable exact current Indonesian quote retrieved. Do not replace with a guessed exchange conversion or a mixed-variant minimum |

### Marketplace evidence

The [saved mixed Plus/Plus Li Shopee preorder, shop1696008947/item57810886739](https://shopee.co.id/Mooer-GE150-Plus-GE150-Plus-Li-Compact-Guitar-Pedal-Multi-Effects-Processor-Preamp-Cab-Sim-Reverb-i.1696008947.57810886739) could not be reopened. Its historical price is not mapped to Plus Li without a selected variant. Targeted current searches did not establish another exact Indonesian offer. This does not mean the product is unavailable in Indonesia.

### Sources and limitations

[M] MOOER-authored shared [Owner's Manual PDF](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416.pdf), [text](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416). Numbered controls, full connectors and appendix read; color confirmed from original Parameter editing and Looper text. PDF screenshot attempts failed with cache misses; no visual-inspection claim. Exclude generated mirror descriptions/FAQ from evidence.

[J] [Official Japanese Plus Li page](https://mooer.jp/products/mooer-ge150plus-li), Li-specific battery/dimensions/mass and feature description. Its generic battery-drive dash contradicts its explicit battery section; the explicit Li specification is retained, not the template dash.

[D] [Manufacturer family release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed primary text; version/date/region distinctions retained.

**Correction 2026-10-15:** screen color now established, replacing the first-pass unknown. Outstanding: touch, USB power/channels, precise factory-filled count, firmware/region import constraints, current used/new prices. The Max/Max Li records are separately committed; this correction is not a new model.
<!-- MOOER-GE150-PLUS-LI source ends -->

### GE150 Plus Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and screen): 3/3/6
- **Published dimensions and weight** (Hardware, expression and screen): L256×W145×H54 mm;1.02kg
- **Screen** (Hardware, expression and screen): **2.8-inch color LCD**, touch unverified
- **Size classification** (Hardware, expression and screen): Not compact; normal W/D mapping not silently assumed
- **Simultaneous processing / factory choices** (Processing, memory, IR and NAM): Same expressly shared Plus-family architecture and appendix
- **Presets** (Processing, memory, IR and NAM): **198 editable**, not198+198
- **IR / captures / NAM** (Processing, memory, IR and NAM): Same documented import capacities; matching regional importer/firmware required
- **Audio/control ports** (Connections, power and applications): Same expressly documented port inventory
- **Power and battery** (Connections, power and applications): **9V/1.5A center-negative supply;7.4V2000mAh14.8Wh battery**,about9h rated. USB powering/charging not established
- **Software / recording / practice** (Connections, power and applications): Same documented editing/audio/practice functions; mobile OTG is not a mobile editor
- **Used IDR** (Separate IDR evidence): ?
- **Model-specific retail evidence** (Separate IDR evidence): ?
- **Unresolved marketplace evidence** (Separate IDR evidence): Same mixed listing; no assumed lower-price variation

Sources: [effects/findings/2026-10-15-mooer-ge150-plus-li.md](MOOER.md#ge150-plus-li)<!-- historical-link:mooer-027 -->, [effects/shopee-multifx-6.md](../research-state.json)<!-- historical-link:mooer-028 -->. No legacy file was deleted.

### Preserved sixth Shopee expansion shared comparison

Historical2026-10-15 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Initial findings commit** (Individual commits): `a8bc38fa84b877defe8be8c5a252510d4bed2eb1`
- **Follow-up correction** (Individual commits): `d33231eb018b7ba8277a794bc1f069c9128b0363`,screen color

[Original shared source](../research-state.json)<!-- historical-link:mooer-029 -->,retained pending complete navigation/provenance audits.

<!-- comparison evidence ends -->

### GE150 Plus Li — first-pass display uncertainty and later correction

Preserved2026-11-04 from historical Git blob `75e70f7b69b0dd3932721a41411aab9c255a7a37`. This complete earlier2026-10-15 source predates the retained screen-color correction. Its color unknown andimage-access limits describe that first pass;they do not override the later original-manual text evidence above. Touchscreen,stock andother unresolved fields retain their existing qualifications. Earlier next-model notes are historical,not the active queue.

<!-- MOOER-GE150PLUSLI-EARLY source begins -->

**Checked 2026-10-15. Partial guitar multi-effects record.** Separate rechargeable hardware, not a second name for non-Li Plus. Manufacturer's shared Plus/Plus Li manual explicitly covers both; no original-GE150 or Pro specifications are substituted.

| Required field | Evidence-backed value / limitation |
|---|---|
| Expression | Built-in volume/expression and toe switch; no external EXP input in complete connector inventory [M,J] |
| Knobs / footswitches / buttons | **3 / 3 / 6**; MASTER, SELECT, MODE; A/B/C; PLAY, SAVE, EXP, TAP, RHYTHM, SYSTEM. Rear power and toe switches separate [M] |
| Display | **2.8-inch LCD**. Color mode and explicit touchscreen hardware specification remain unverified in successfully inspected primary material. Do not inherit retailer touch claims [M] |
| Dimensions / weight | **256×145×54 mm L×W×H; 1.02 kg**, agreeing between manual and official Li page. Exact W/D relabelling not silently assumed; not compact [M,J] |
| Power | **9 V DC, 1.5 A specified supply, center-negative**. Not the non-Li 300-mA requirement. USB operation/charging not established; the USB-C audio connection alone proves neither [M] |
| Battery | **7.4 V, 2000 mAh, 14.8 Wh rechargeable lithium-ion; approximately 9-hour manufacturer rating**, not measured runtime [M,J] |
| Processing | **9 simultaneous modules**, one selected type per category [M,J] |
| Choices per category | FX12, drive28, amp55, cabinet26, NS3, EQ4, MOD25, delay9, reverb8 = **170** including amps/cabs, excluding empty import slots. Actual shared manual appendix counted [M] |
| Presets | **198 editable locations = 66×3**. Factory-filled subset unverified; do not add a second 198-user bank [M] |
| Synth / acoustic | No dedicated synth or electric-to-acoustic conversion algorithm identified in inspected appendix; three acoustic amps and an acoustic cabinet do not establish an acoustic simulator [M] |
| IR / models | **20 user cab slots**, WAV24-bit/44.1kHz/512 samples; **20 separate GNR amp slots**, GIR/MNRS supported [M,D] |
| NAM | GE150 Plus-family **A2 conversion** added in **V2.1.3**, August2026; not native NAM. Use matching regional firmware and importer; no blanket architecture/interchangeability claim [D] |
| Input/output | 6.35-mm mono input; two6.35-mm unbalanced mono outputs; separate3.5-mm stereo aux and headphones; USB-C; DC input [M] |
| Absent physical ports | No XLR mic/phantom, FX loop, external EXP or DIN/TRS MIDI in the full panel inventory [M] |
| Configuration | Windows/macOS Studio full editing, backups, import/update. Current global package minimums Win10+/macOS10.13+; older manual says10.11+. Mobile OTG audio is not a mobile editor [M,D] |
| Recording / practice | USB/OTG audio recording/playback; channel count unverified. **80s stereo looper,40 drum patterns+10 metronomes**, tuner, globalEQ, conditional delay/reverb spillover [M,J] |
| Used IDR / new IDR | **? / ?**, no dependable exact current Indonesian quote retrieved. Do not replace with a guessed exchange conversion or a mixed-variant minimum |

### Marketplace evidence

The [saved mixed Plus/Plus Li Shopee preorder, shop1696008947/item57810886739](https://shopee.co.id/Mooer-GE150-Plus-GE150-Plus-Li-Compact-Guitar-Pedal-Multi-Effects-Processor-Preamp-Cab-Sim-Reverb-i.1696008947.57810886739) could not be reopened. Its historical price is not mapped to Plus Li without a selected variant. Targeted current searches did not establish another exact Indonesian offer. This does not mean the product is unavailable in Indonesia.

### Sources and limitations

[M] MOOER-authored shared [Owner's Manual PDF](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416.pdf), [text](https://manuals.plus/m/eee8845427551778f36a23471879fe2fbed7e904e105d05610102b8416c39416). Numbered controls, full connectors and appendix read; PDF screenshot attempts failed with cache misses, so no visual-inspection claim. Exclude generated mirror descriptions/FAQ from evidence.

[J] [Official Japanese Plus Li page](https://mooer.jp/products/mooer-ge150plus-li), Li-specific battery/dimensions/mass and feature description. Its generic battery-drive dash contradicts its explicit battery section; the explicit Li specification is retained, not the template dash.

[D] [Manufacturer family release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed primary text; version/date/region distinctions retained.

Next: **GE150 Max non-Li**, then Max Li. Outstanding for this model: screen color/touch, USB power/channels, precise factory-filled count, firmware/region import constraints, current used/new prices. A first pass is not full verification.
<!-- MOOER-GE150PLUSLI-EARLY source ends -->

## GE150 Pro

<!-- firmware-pitch:MOOER::GE150 Pro begins -->
### Firmware and pitch audit — MOOER GE150 Pro

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-09-11 (manufacturer series announcement index proxy). Manufacturer Chinese news index dates the GE150 Pro series announcement to 2024-09-11. Announcement proxy, not verified first shipment. Japanese sales began 2024-10-15 and are not the worldwide first date. [launch 1](https://cn.mooeraudio.com/bews/p-36-12.html) [launch 2](https://mooer.jp/pages/news) |
| Firmware / latest verification | 2.1.4 — Located; latest status unverified. Current English and Chinese device-firmware notes identify Pro 2.1.4 in August 2026, distinct from Plus 2.1.3 and Max 2.1.6. Uniform August upload timestamps are not release days. Payload not independently inspected. English notes and official NAM roadmap specify A2 conversion; a Chinese supplemental paragraph instead claims native A2 Lite, an unresolved source contradiction. Earlier 2.1.3 dates conflict between January English/general notes and Chinese Pro May 14; not substituted for latest date. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) [firmware 3](https://www.mooeraudio.com/news/29.html) |
| Firmware / release date | 2026-08 (month precision) |
| Firmware / release-to-update duration | 1.89–1.97 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Pitch Shift and Detune in the manual MOD inventory; firmware-1.5 regional list also includes Octave. No explicit simultaneous-note/polyphonic classification located for Pitch Shift; not assumed equivalent to GS1000 Poly Shift. [pitch 1](https://www.manualslib.com/guide/3646063/mooer-ge150-pro-ge150-pro-li-manual.html) [pitch 2](https://mooer.jp/pages/ge150pro1-5-0) |
| Pitch / preset recall | 200 factory-filled editable slots, 50 banks × 4. SAVE preserves edits; expression mappings and volume settings are per preset. Exact held-pedal recall behavior untested. |
| Pitch / DSP resources | Nine simultaneous modules with one selected algorithm per module. Pitch Shift shares MOD with other modulation algorithms, rather than an extra freely assignable block. No isolated pitch CPU percentage, current-firmware allocation table or measured overload limit located. |
| Pitch / qualifications | Manual library predates the expanded 1.5 effect list; current 2.1.4 library not independently enumerated. No pitch quality/latency or DSP hardware test. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Japan release news](https://mooer.jp/pages/news) — GE150 Pro regional sale date 2024-10-15; worldwide first day unresolved. (Manufacturer dated regional entry read).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — Pro 2.1.4 August 2026; A2 conversion; separate Plus/Max versions. (Current manufacturer downloads and changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Pro 2.1.4 August 2026; conversion bullet conflicts with native-loading supplement; older dates differ. (Current manufacturer downloads and changelog read).
- [MOOER NAM A2 support roadmap](https://www.mooeraudio.com/news/29.html) — Explicit GE150 Plus/Pro/Max A2 conversion, separate from native GS1000/GE1000. (Manufacturer article table and body read).
- [GE150 Pro/GE150 Pro Li Owner’s Manual](https://www.manualslib.com/guide/3646063/mooer-ge150-pro-ge150-pro-li-manual.html) — Pitch Shift/Detune MOD; nine modules; 200 slots, SAVE and per-preset expression. (Manufacturer-authored manual body read on mirror).
- [GE150 Pro firmware 1.5 effect list](https://mooer.jp/pages/ge150pro1-5-0) — MOD list adds Octave; pitch polyphony not specified. (Manufacturer regional effect inventory read).
- [MOOER Chinese news archive](https://cn.mooeraudio.com/bews/p-36-12.html) — GE150 Pro series announcement indexed 2024-09-11; separate from later Japan sales. (Manufacturer dated archive entry read).

<!-- firmware-pitch:MOOER::GE150 Pro ends -->

<!-- model-images:MOOER::GE150 Pro begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Pro powered-on top view**

[![MOOER GE150 Pro powered-on top view](images/mooer-ge150-pro-top-ffad16af944b.png)](images/mooer-ge150-pro-top-ffad16af944b.png)

[Image source](https://mooer.jp/products/mooer-ge150pro). Straight overhead white standard GE150 Pro, built-in pedal, 2A British 800 display and illuminated controls/footswitch rings. Manufacturer screen artwork includes a 100% battery icon despite the standard model being externally powered; this is not evidence of an internal battery.

**MOOER GE150 Pro rear connections**

[![MOOER GE150 Pro rear connections](images/mooer-ge150-pro-rear-5c09b531c0c3.png)](images/mooer-ge150-pro-rear-5c09b531c0c3.png)

[Image source](https://mooer.jp/products/mooer-ge150pro). Full straight rear: AUX IN, INPUT, OUTPUT L (MONO)/R, PHONES, USB-C marked OTG, rocker power and DC 9V 300mA center-negative marking. No FX loop, XLR, dedicated MIDI or external EXP socket in this panel.

</details>
<!-- model-images:MOOER::GE150 Pro ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-PRO source begins -->

Reviewed2026-10-14. **Large guitar multi-effects, built-in expression**. Separate from the already-researched GE150 Pro Li and original GE150. All required fields below are sourced or explicitly unresolved.

| Field | Finding |
|---|---|
| Expression | Built-in volume/expression with **toe switch**; no external EXP socket in complete manual connector list [M] |
| Rotary/footswitch/buttons | **3/4/6**: MASTER,SELECT,MODE rotary controls;A/B/C/D footswitches;TAP,RHYTHM,SYSTEM,PLAY,SAVE,EXP buttons. MODE is an encoder, not a seventh button; power switch separate [M] |
| Dimensions/weight | **310×153×55mm L×W×H;1.1kg**. Large under either horizontal orientation; maximum pedal height/cable clearance additional [P] |
| Display | **2.8-inch color LCD**; explicit touch hardware specification **?**. Numeric diagonal from manual, color from manufacturer family comparison [M,C] |
| Blocks | **9 simultaneous modules**; one selected type per module, not nine arbitrary duplicate engines [M,P] |
| Presets | **200 factory-filled, editable locations =50 banks×4**; not200 factory plus200 additional user [M] |
| Synth/acoustic | No dedicated synth or electric-to-acoustic simulator in the inspected1.5.0 list. Three acoustic **amp** models are present and must not be called electric-to-acoustic simulation [E] |
| IR | **20 user cabinet slots from1.5.0**,24-bit/44.1kHz WAV,512samples;20 separate GNR/MNRS amp slots. Earlier10-slot figures are superseded by explicit release notes [D,P] |
| NAM/captures | **NAM A2 conversion**, not native loading, documented for the GE150 Plus/Pro/Max family in August2026. MNRS GNR/GIR files separate. Exact architecture/region/updater restrictions remain to be checked for the physical unit [N,D] |
| I/O | ¼-inch mono input;2×¼-inch unbalanced outputs;3.5mm stereo aux and separate stereo headphones;USB-C;DC. No XLR,phantom,FX-loop,external EXP or DIN/TRS MIDI in complete manual panel [M] |
| Power/battery | **9V center-negative,300mA published specification; no internal Li battery**. The Pro Li's charging supply is not substituted. USB-powered operation is not established [P,M] |
| Apps | Desktop editor **Windows/macOS** for parameters,backups,IR/MNRS and firmware. Full mobile editor not established; phone/tablet OTG audio is a different function [D,M] |
| Audio/practice | USB/OTG record/playback,exact channel count unverified;**80s stereo looper,40 rhythms+10 metronomes**,tuner. Firmware1.5 adds globalEQ and conditional delay/reverb spillover between matching effect models [D] |
| Used IDR | **?**; no verified used offer obtained |
| Retail IDR | **Rp2.750.000,SOLD OUT**, [Seven Stereo Shopee shop16879370/item45400597501](https://shopee.co.id/Mooer-GE150-Pro-Multi-Effect-Efek-Gitar-Digital-i.16879370.45400597501). Indexed cached July delivery text; historical ask,not live stock or completed sale |

### Complete category breakdown at firmware1.5.0

| Module | Factory choices |
|---|---:|
| FX / wah / dynamics |12|
| DS / drive |28|
| AMP |55|
| CAB |26|
| Noise suppression |3|
| EQ |4|
| Modulation/pitch/filter |25|
| Delay |9|
| Reverb |8|
| **Sum** |**170**|

This arithmetic includes amps and cabinets. Empty user-loader slots are not factory algorithms. The product's151 launch figure plus19 additions agrees with170. The1.5.0 explanation's old cabinet appendix still labels only10 empty slots, but its explicit release note and the global update page say20; retain that provenance rather than use the outdated slot list. Current NAM-enabled firmware may have changes beyond the1.5 list.

### Sources and remaining limits

[P] [MOOER Japan GE150 Pro specifications](https://mooer.jp/products/mooer-ge150pro).
[M] [Manufacturer-authored Pro/ProLi manual on ManualsLib](https://www.manualslib.com/guide/3646063/mooer-ge150-pro-ge150-pro-li-manual.html), numbered controls,connections,save operation and power variants. Actual manual text used,not generated summaries.
[E] [Manufacturer1.5.0 effect list](https://mooer.jp/pages/ge150pro1-5-0).
[C] [MOOER Japan family comparison](https://mooer.jp/pages/mooer-ge); its older IR-capacity summary is superseded by1.5 release notes.
[D] [Manufacturer GE150-family downloads/release notes](https://www.mooeraudio.com/Downloads_xq/6.html), indexed content:1.5changes,2025cross-compatibility and2026NAM import. Its version/date ordering is inconsistent,so no unsupported latest-build assertion.
[N] [Manufacturer August2026 NAM announcement](https://www.mooeraudio.com/news/29.html), indexed full primary text; direct open failed.

The Japanese PDF and product-image fetches failed; no PDF/image inspection is claimed. Unresolved:explicit touchscreen and USB-power specifications,exact current USB channels/firmware architecture restrictions,current stock and used pricing. Seller variant,accessories,region,warranty and delivery cost require verification; no mixed-listing price or foreign conversion used. Next:GE150 Plus,then Plus Li and Max variants.
<!-- MOOER-GE150-PRO source ends -->

### GE150 Pro comparison category counts

| Field | Preserved firmware qualification |
|---|---|
| Category choices | Firmware1.5.0:FX12,drive28,AMP55,CAB26,NS3,EQ4,MOD25,delay9,reverb8=170 including amps/cabs. Current NAM-enabled firmware not recounted;empty user slots are not algorithms. |

### GE150 Pro — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **Processing and memory** (Processing, storage and loading): 9 modules; 200 factory-filled editable locations. Firmware 1.5 list: FX12, drive28, amp55, cab26, NS3, EQ4, MOD25, delay9, reverb8 = 170, including amps/cabs
- **IR / NAM / captures** (Processing, storage and loading): 20 user cab IRs at 512 samples after 1.5; 20 separate amp slots; documented NAM A2 **conversion**, not native loading
- **Connection / software highlights** (Connections, power and apps): Mono input, stereo outs, separate phones/aux, USB-C; Windows/macOS editor; USB audio is not mobile editing
- **Documented power** (Connections, power and apps): Non-Li 9 V center-negative, published 300 mA; no internal Li battery; USB powering unverified
- **Used IDR** (IDR observations and original commits): ?
- **Retail observation** (IDR observations and original commits): Rp2.750.000, **sold out**, historical ask only
- **Original model commit** (IDR observations and original commits): `be016fb50f1df0642ef1c06890a19a3ba3574fb7`

Sources: [effects/findings/2026-10-14-mooer-ge150-pro.md](MOOER.md#ge150-pro)<!-- historical-link:mooer-021 -->, [effects/shopee-multifx-5.md](../research-state.json)<!-- historical-link:mooer-022 -->. No legacy file was deleted.

### Preserved fifth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Built-in / external expression** (Hardware and displays): Yes + toe / no dedicated EXP socket in checked inventory
- **Published dimensions, mm; weight** (Hardware and displays): L310×W153×H55; 1.1 kg
- **Main display** (Hardware and displays): 2.8-inch color LCD; explicit touch specification unverified

[Original shared source](../research-state.json)<!-- historical-link:mooer-023 -->,retained pending complete navigation/provenance audits.

## GE150 Pro Li

<!-- firmware-pitch:MOOER::GE150 Pro Li begins -->
### Firmware and pitch audit — MOOER GE150 Pro Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-09-11 (manufacturer series announcement index proxy). Manufacturer Chinese archive dates GE150 Pro series announcement to September 11, 2024; joint product identifies both Pro and Pro Li. Series announcement proxy, not verified Li first shipment. Product prose says August 9 without a year, so an earlier exact Li launch remains unresolved. [launch 1](https://cn.mooeraudio.com/bews/p-36-12.html) [launch 2](https://www.mooeraudio.com/products/207.html) |
| Firmware / latest verification | 2.0.0 (explicit Li historical fix) — Located; latest status unverified. May 2025 2.0.0 explicitly fixes GE150 PRO LI occasionally restoring defaults. This is a dated Li-specific historical anchor, not the current latest claim. Later family page lists Pro 2.1.4 in August 2026, but does not explicitly name Li compatibility there; exact current Li payload/version remains unverified. The span below ends at that historical fix, not at the latest family release. English A2 conversion conflicts with a Chinese native-A2-Lite supplement; no unrestricted native or latest NAM support inferred for Li. Upload timestamps are separate. [firmware 1](https://www.mooeraudio.com/Downloads_xq/6.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/4.html) |
| Firmware / release date | 2025-05 (month precision) |
| Firmware / release-to-update duration | 0.64–0.72 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Shared manufacturer Pro/Pro Li manual lists Pitch Shift and Detune in MOD. The regional Pro 1.5 inventory additionally lists Octave; exact current Li library not independently enumerated. Polyphonic/monophonic note handling is not specified in inspected pitch descriptions. [pitch 1](https://www.manualslib.com/guide/3646063/mooer-ge150-pro-ge150-pro-li-manual.html) [pitch 2](https://mooer.jp/pages/ge150pro1-5-0) |
| Pitch / preset recall | 200 factory-filled editable slots, 50 banks × 4. SAVE retains module edits; expression mappings and volume settings must be saved per preset. Held-pedal recall untested. |
| Pitch / DSP resources | Nine simultaneous modules with one algorithm per module. Pitch Shift occupies MOD, competing with its modulation choices. No isolated pitch DSP percentage, processing-load meter specification or current-firmware allocation table located. |
| Pitch / qualifications | Shared manual explicitly names Li; standard model current firmware compatibility not automatically transferred. No hardware pitch-quality, latency or DSP measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Chinese news archive](https://cn.mooeraudio.com/bews/p-36-12.html) — GE150 Pro series announcement 2024-09-11; Li shipment date unresolved. (Manufacturer dated series entry read; linked article inaccessible).
- [GE150 Pro/GE150 Pro Li joint product](https://www.mooeraudio.com/products/207.html) — Two editions explicitly named; August 9 introduction has no year. (Manufacturer joint product body read).
- [GE150 family English firmware notes](https://www.mooeraudio.com/Downloads_xq/6.html) — 2.0.0 May 2025 explicitly fixes Pro Li reset issue; later Pro 2.1.4 August 2026 lacks explicit Li identification. (Manufacturer changelog read).
- [GE150 family Chinese firmware notes](https://cn.mooeraudio.com/Downloads_xq/4.html) — Matching family 2.1.4; conversion versus native-loading contradiction and older date conflicts retained. (Manufacturer changelog read).
- [GE150 Pro/GE150 Pro Li Owner’s Manual](https://www.manualslib.com/guide/3646063/mooer-ge150-pro-ge150-pro-li-manual.html) — Pitch Shift/Detune; nine modules; 200 slots; SAVE and per-preset expression. (Manufacturer-authored shared manual body read on mirror).
- [GE150 Pro 1.5 effect inventory](https://mooer.jp/pages/ge150pro1-5-0) — Additional Octave in MOD; not an independent current Li inventory. (Manufacturer regional effect list read).

<!-- firmware-pitch:MOOER::GE150 Pro Li ends -->

<!-- model-images:MOOER::GE150 Pro Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE150 Pro Li powered-on top view**

[![MOOER GE150 Pro Li powered-on top view](images/mooer-ge150-pro-li-top-ea941f0f47d4.png)](images/mooer-ge150-pro-li-top-ea941f0f47d4.png)

[Image source](https://mooer.jp/products/mooer-ge150pro-li). Straight overhead red GE150 Pro Li with explicit Li badge, illuminated 2A British 800 screen, controls and footswitch rings; built-in expression pedal fully visible. Pictured battery percentage is illustrative, not a runtime measurement.

**MOOER GE150 Pro Li rear ports**

[![MOOER GE150 Pro Li rear ports](images/mooer-ge150-pro-li-rear-627630bef300.jpg)](images/mooer-ge150-pro-li-rear-627630bef300.jpg)

[Image source](https://mooer.jp/products/mooer-ge150pro-li). Full straight rear panel: AUX IN, INPUT, OUTPUT L (MONO)/R, PHONES, USB-C labeled OTG, rocker power and DC 9V 1.5A center-negative marking. Do not substitute standard Pro 300mA marking. No FX loop, XLR, dedicated MIDI or external EXP jack in this panel.

</details>
<!-- model-images:MOOER::GE150 Pro Li ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE150-PRO-LI source begins -->

Checked **2026-10-14**. **Partial new record**: battery-equipped Pro Li, not original GE150, mains-only Pro, Plus or Max. [Manufacturer page][MOOER-GE150-PRO-LI-P], [manufacturer-authored manual hosted by Rockboard][MOOER-GE150-PRO-LI-M] and [current firmware release notes][MOOER-GE150-PRO-LI-F]. Manual panel and specification pages were visually checked. The PDF metadata says P2, but its cover/content explicitly identify GE150 Pro / Pro Li.

| Field | Established / unresolved |
|---|---|
| Expression | Built-in with toe switch; no external-expression jack in complete rear inventory |
| Controls | **3 rotary /4 footswitches /6 buttons**; toe and rear power switch separate |
| Display | **2.8-inch color LCD**; touch specification ? |
| Size / weight | **310×153×55 mm; 1.2 kg**; large. Manufacturer L×W×H normalized with the long horizontal side as width |
| Processing | **9 simultaneous modules**; manual baseline **151 models**, 55 amps/26 cabs; later firmware adds choices, so 151 is not asserted as the complete current library |
| Presets | **200 editable, 200 factory-filled**, not 400 |
| Synth / acoustic | Synth ?; three acoustic entries are described as **acoustic guitar amp simulations**, not proof of electric-to-acoustic conversion |
| Ports | ¼-inch mono input; 2×¼-inch unbalanced outputs; ⅛-inch aux/phones; USB-C; no XLR or FX-loop jacks in panel inventory |
| Power | **9 V center-negative, 1.5 A adapter**; rechargeable **2000 mAh, 7.4 V, 14.8 Wh**; manufacturer-rated about 9 h. USB operation/charging not established; do not copy mains-only Pro's 300 mA rating |
| IR / sample storage | WAV **24-bit/44.1 kHz, 512 points**; launch page says 10 user IRs, but firmware V1.5 expands CAB sample slots to **20**, with **20 AMP sample slots** |
| NAM | **Converted NAM A2**, not unrestricted native loading; see firmware details below |
| Apps | Current editor/update package: **Windows 10+ /macOS 10.13+**; mobile OTG audio is not a mobile editor |
| Extras | **80 s stereo looper; 40 drum rhythms +10 metronomes**; firmware adds global EQ and conditional delay/reverb spillover |

### Current loading support — firmware-dependent

MOOER's **August 2026 GE150 Pro V2.1.4** release notes document **NAM A2 conversion/import through the built-in converter**, into the AMP module only. Pedal/amp-head captures use PREAMP SAMPLE; amp-plus-cab captures use ENTIRE SAMPLE. April 2026 introduced the earlier NAM import workflow; the August update explicitly adds A2. This is not evidence that arbitrary NAM architectures run natively.

V1.5 notes also document proprietary **MNRS GNR/GIR** support, sample-slot expansion and additional algorithms. Current per-category totals have not been fully recounted. Firmware notes for the **Plus/Pro/Max family do not establish support on original GE150**.

### Shopee Indonesia

| Condition / status | IDR ask | Exact evidence |
|---|---:|---|
| Explicit **Second like new**, stock unconfirmed | **Rp2.400.000** | [Deny Shop9805 exact item][MOOER-GE150-PRO-LI-S1], reached from its storefront |
| Retail, **sold out** | **Rp2.695.000** | [One Two Three listing][MOOER-GE150-PRO-LI-S2] |
| Retail, **sold out** | **Rp3.160.000** | [Wiras listing][MOOER-GE150-PRO-LI-S3] |

These are asking/listed amounts, not completed sales or an active used-to-new market range. Condition is the seller's claim; accessories, selected variant, authenticity, warranty and delivery need confirmation. Mixed Pro/Pro Li/Max listings are excluded from model-specific prices unless the selected variation is established.

[MOOER-GE150-PRO-LI-P]: https://www.mooeraudio.com/products/207.html
[MOOER-GE150-PRO-LI-M]: https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE150_Pro_Manual_EN.pdf
[MOOER-GE150-PRO-LI-F]: https://www.mooeraudio.com/Downloads_xq/6.html
[MOOER-GE150-PRO-LI-S1]: https://shopee.co.id/Mooer-GE150-Pro-Li-Second-like-new-i.1314213207.53654639500
[MOOER-GE150-PRO-LI-S2]: https://shopee.co.id/Efek-Gitar-MOOER-GE150-PRO-Li-Rechargeable-Internal-Battery-Li-ion-AMP-Modelling-Multi-Effects-Pedal-Guitar-GE-150-PRO-Li-150-Effects-Impulse-Response-Stompbox-i.1505062399.29040470326
[MOOER-GE150-PRO-LI-S3]: https://shopee.co.id/MOOER-GE150-Pro-Li-MULTI-EFFECTS-i.399870342.27980677757

**Next:** complete current category counts and converter restrictions; verify explicit touch, USB-power behavior and live listing conditions. Back up presets and match exact hardware/editor before any update.
<!-- MOOER-GE150-PRO-LI source ends -->

### GE150 Pro Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **External expression / toe** (Built-in expression): No socket / toe yes
- **K/F/B** (Built-in expression): 3/4/6
- **Dimensions; weight** (Built-in expression): 310×153×55; 1.2 kg
- **Size** (Built-in expression): Large
- **Used IDR** (Built-in expression): **Rp2.400.000, Second like new**, stock unconfirmed
- **Retail IDR observation** (Built-in expression): **Rp2.695.000 / Rp3.160.000, separate sold-out asks**
- **Display type** (2. Displays): LCD
- **Diagonal** (2. Displays): 2.8
- **Monochrome / color** (2. Displays): Color
- **Touch** (2. Displays): ?
- **Simultaneous stages; categories / choices** (3. Processing, presets and loading): 9 simultaneous; **151 manual baseline**, later firmware adds models; current full count pending
- **Preset storage** (3. Processing, presets and loading): 200 editable /200 factory-filled
- **Acoustic simulation / synth** (3. Processing, presets and loading): 3 acoustic **amp** simulations, converter sim ? / synth ?
- **IR / NAM** (3. Processing, presets and loading): CAB sample slots expanded to **20**, AMP samples20; **NAM A2 conversion** via Pro V2.1.4, not unrestricted native NAM
- **Physical ports, excluding DC input** (4. Audio/control connections): ¼-inch mono input; 2×¼-inch unbalanced outputs; ⅛-inch aux/phones; USB-C; no XLR/FX-loop/EXP jacks in panel inventory
- **Power / batteries** (5. Power, software and practice/live features): **9V center-negative/1.5A adapter**;2000mAh/7.4V battery; rated~9h; USB power/charge ?
- **Configuration apps** (5. Power, software and practice/live features): Current Windows10+/macOS10.13+ editor
- **Other documented functions** (5. Power, software and practice/live features): 80 s stereo looper;40 rhythms+10 metronomes; conditional spillover/global EQ with firmware

Sources: [effects/findings/2026-10-14-mooer-ge150-pro-li.md](MOOER.md#ge150-pro-li)<!-- historical-link:mooer-007 -->, [effects/shopee-multifx.md](../research-state.json)<!-- historical-link:mooer-008 -->. No legacy file was deleted.

## GE200 original

<!-- firmware-pitch:MOOER::GE200 original begins -->
### Firmware and pitch audit — MOOER GE200 original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2017-10-10 (manufacturer press release proxy). Reproduced MOOER press release dated October 10; host page says October 9, so use the release dateline, not host metadata. First shipment day unverified. [launch 1](https://www.effectsdatabase.com/model/mooer/ge200) |
| Firmware / latest verification | 2.0.3 — Latest verified. Current manufacturer page explicitly pairs App 2.1.0 (2026-11-06) with firmware 2.0.3. Neither editor date nor uniform 2026-11-10 file-upload timestamps date firmware. Official April 28, 2020 tutorial already covers 2.0.3; exact release day unresolved. Retained restore notes call it Beta, while current heading omits Beta; designation conflict disclosed. PC NAM import is an editor addition, not proof of native NAM execution. [firmware 1](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html) [firmware 2](https://www.youtube.com/watch?v=WFdqUMcpS90) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Original manual MOD includes Pitch Shift and Detune. Firmware 2.0.0 adds an effect named Mono Pitch Shift. The word Mono alone does not establish whether input-note handling or output channel count is meant; explicit chord-tracking guarantee not located. [pitch 1](https://www.zikinf.com/manuels/mooer-ge200-manuel-utilisateur-en-65892.pdf) [pitch 2](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html) |
| Pitch / preset recall | 200 editable preset locations. SAVE stores current configuration to a selected slot; expression/EXP2 parameter control and MERGE heel/toe endpoints are documented. Exact held-position recall untested. |
| Pitch / DSP resources | Nine reorderable category blocks. Pitch models use MOD instead of another MOD selection; independent concurrent pitch models are not established. No numerical algorithm DSP percentage located. |
| Pitch / qualifications | No Pro/Plus Poly Shift capability transferred. No tracking, latency or CPU measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE200 press release reproduction](https://www.effectsdatabase.com/model/mooer/ge200) — October10,2017 dateline differs from host October9 publication metadata. (Manufacturer-attributed release text on archive read).
- [Original GE200 downloads and firmware notes](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html) — App2.1.0 dated2026-11-06 retains firmware2.0.3; Mono Pitch Shift added in2.0.0; older2.0.3 restore wording says Beta. (Manufacturer exact-model release notes read).
- [MOOER Audio — Loading GNR/GIR files on GE200 2.0.3](https://www.youtube.com/watch?v=WFdqUMcpS90) — April28,2020 tutorial establishes 2.0.3 existed then, not exact release date. (Official-channel indexed publication/description read).
- [Original GE200 Owner’s Manual](https://www.zikinf.com/manuels/mooer-ge200-manuel-utilisateur-en-65892.pdf) — MOD pitch/detune inventory, nine category blocks, preset saving and MERGE expression endpoints. (Manufacturer-authored PDF text read on mirror).

<!-- firmware-pitch:MOOER::GE200 original ends -->

<!-- model-images:MOOER::GE200 original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER original GE200 illuminated top controls**

[![MOOER original GE200 illuminated top controls](images/mooer-ge200-original-top-d9b1c4c9d461.jpg)](images/mooer-ge200-original-top-d9b1c4c9d461.jpg)

[Image source](https://en.audiofanzine.com/electric-guitar-multi-effects/mooer/ge200/). Visually checked: original GE200 powered on, complete controls and expression pedal, illuminated P194 display and all three footswitch rings. Near-overhead view has slight perspective; exact orthographic top-down view remains pending.

**MOOER original GE200 rear ports**

[![MOOER original GE200 rear ports](images/mooer-ge200-original-rear-fc68658aceb8.jpg)](images/mooer-ge200-original-rear-fc68658aceb8.jpg)

[Image source](https://fr.audiofanzine.com/multieffet-guitare-electrique/mooer/ge200/). Visually checked: complete original GE200 rear panel with AUX IN, EXP2, IN, L(MONO)/R outputs, headphone socket, USB Type-B and DC9V 600mA inlet. Labels are clearly readable.

</details>
<!-- model-images:MOOER::GE200 original ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE200-ORIGINAL source begins -->

Checked **2026-10-14**. **Partial new record**, distinct from GE200 Pro/Pro Li/Plus. [Official product page][MOOER-GE200-ORIGINAL-P]; [manufacturer-authored manual mirror][MOOER-GE200-ORIGINAL-M], printed pp.3–4, 24–29, visually checked; [official editor downloads][MOOER-GE200-ORIGINAL-D].

| Field | Established / unknown |
|---|---|
| Expression | Built-in plus external EXP2; toe-switch detail ? |
| Controls | **2 rotary /3 footswitch /16 buttons** |
| Screen | **3.5-inch full-color display**; touchscreen ? |
| Size / weight | **297×145.5×45.5 mm; 1.4 kg**; medium |
| Processing | **9 reorderable modules**, **151** listed models total; not 151 simultaneous blocks |
| Memory | **200 editable user locations**; factory-filled subset ? |
| Acoustic / synth | **3 acoustic simulators** in AMP category; synth ? |
| Ports | ¼-inch mono input; 2×¼-inch outputs; ⅛-inch aux/phones; ¼-inch EXP2; USB-B |
| Power | **9 V center-negative, 600 mA**; battery/USB bus operation unverified |
| IR / NAM | User IR loading; WAV **24-bit/44.1 kHz, 512 samples**; import capacity ?; NAM ? |
| Editor | **Windows/macOS**, documented older OS ranges; current OS compatibility requires checking |
| Extras | USB audio; **52 s looper**, 40 rhythms+10 metronome patterns; Merge parameter morphing |

### Choices per category — manual baseline

| FX/COMP | DS/OD | AMP | CAB | NS | EQ | MOD | DELAY | REVERB |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 20 | 55 | 26 | 3 | 4 | 19 | 9 | 7 |

Sum **151**, including amps and cabinets; non-amp/cab choices total **70**. This arithmetic reconciles the manufacturer's totals. These are the manual's baseline categories, not a claim that every later firmware/download has been recounted. Acoustic AMP entries explicitly say simulator, unlike a mere acoustic-amplifier model.

### Shopee Indonesia

Retail indexed ask **Rp4.612.000**, [Vin's Music Store, item 24324745464][MOOER-GE200-ORIGINAL-S1]. Separate **sold-out** retail ask **Rp4.799.000**, [Seven Stereo, item 1101890381][MOOER-GE200-ORIGINAL-S2]. Live checkout stock, condition details and accessories are unconfirmed; explicit used-condition quote **?**. Do not incorporate downloadable GE200 presets or carrying cases as hardware prices.

[MOOER-GE200-ORIGINAL-P]: https://www.mooeraudio.com/product/GE200--48.html
[MOOER-GE200-ORIGINAL-M]: https://www.zikinf.com/manuels/mooer-ge200-manuel-utilisateur-en-65892.pdf
[MOOER-GE200-ORIGINAL-D]: https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html
[MOOER-GE200-ORIGINAL-S1]: https://shopee.co.id/Mooer-GE-200-multy-effect-processor-and-amp-original-ge200-ge-200-i.31173885.24324745464
[MOOER-GE200-ORIGINAL-S2]: https://shopee.co.id/Mooer-GE-200-Multi-Effects-And-Amp-Modelling-i.16879370.1101890381

**Next:** explicit touch specification, current firmware/OS support, user IR capacity and verifiable secondhand quotes. Do not transfer newer GE200 Pro NAM/MNRS features to original GE200.
<!-- MOOER-GE200-ORIGINAL source ends -->

### GE200 original — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **External expression / toe** (Built-in expression): EXP2 / toe ?
- **K/F/B** (Built-in expression): 2/3/16
- **Dimensions; weight** (Built-in expression): 297×145.5×45.5; 1.4 kg
- **Size** (Built-in expression): Medium
- **Used IDR** (Built-in expression): ?
- **Retail IDR observation** (Built-in expression): Rp4.612.000; separate Rp4.799.000 **sold-out** ask
- **Display type** (2. Displays): Graphical screen
- **Diagonal** (2. Displays): 3.5
- **Monochrome / color** (2. Displays): Full color
- **Touch** (2. Displays): ?
- **Simultaneous stages; categories / choices** (3. Processing, presets and loading): 9 reorderable; **151 = FX8 +DS20 +AMP55 +CAB26 +NS3 +EQ4 +MOD19 +DLY9 +REV7**
- **Preset storage** (3. Processing, presets and loading): 200 editable; factory subset ?
- **Acoustic simulation / synth** (3. Processing, presets and loading): **3 acoustic simulators** / synth ?
- **IR / NAM** (3. Processing, presets and loading): User IR 24-bit/44.1 kHz/512; capacity ?, NAM ?
- **Physical ports, excluding DC input** (4. Audio/control connections): ¼-inch mono input; 2×¼-inch outputs; ⅛-inch aux/phones; EXP2; USB-B
- **Power / batteries** (5. Power, software and practice/live features): **9V center-negative/600mA**; battery/USB power ?
- **Configuration apps** (5. Power, software and practice/live features): Windows/macOS editor; current OS compatibility ?
- **Other documented functions** (5. Power, software and practice/live features): USB audio;52 s looper;40 rhythms+10 metronomes; Merge morphing

Sources: [effects/findings/2026-10-14-mooer-ge200.md](MOOER.md#ge200-original)<!-- historical-link:mooer-005 -->, [effects/shopee-multifx.md](../research-state.json)<!-- historical-link:mooer-006 -->. No legacy file was deleted.

### GE200 original — firmware formats and software revisions

Checked 2026-10-18 against the exact original GE200 support pages; separate from Pro/Plus.

| Field | Evidence / qualification |
|---|---|
| IR / proprietary loading | **V2.0.3** adds **.gnr amp simulations** and **.gir cabinet profiles**, retaining **.amp/.wav** compatibility. These proprietary formats do not establish native/converted NAM support. Original GE200 is not explicitly included in the newer variant NAM claims. [Global support](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html) |
| Editor / versions and OS | Support page lists **V2.0.3 Windows/Mac** packages and a separate ASIO driver. Global requirements name **Windows7/8/10;macOS10.10–10.15**; a2019 V2.0.1 note addresses Catalina compatibility. Chinese exact-model support instead says Windows7+/macOS10.10+, without the global upper bound. Preserve regional wording; neither establishes Windows11/current macOS support. [Global](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html);[China](https://cn.mooeraudio.com/companyfile/GE200%E4%B8%8B%E8%BD%BD%E4%B8%AD%E5%BF%83-23.html) |
| Memory / update retention | V2.0.3 update deletes presets and third-party IRs; manufacturer specifies backup with V2.0.0 software before updating and restore afterward. Chinese notes say versions before2.0.0 cannot provide that third-party IR backup capability. This is documented version behavior, not a performed update or tested recovery. [Global](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html);[China](https://cn.mooeraudio.com/companyfile/GE200%E4%B8%8B%E8%BD%BD%E4%B8%AD%E5%BF%83-23.html) |
| Live / V2.0 additions | Release notes add delay/reverb Trail On, Mono Pitch Shift, PRE/POST looper position and tuner reference430–450Hz. These are firmware-qualified changes beyond the original manual baseline; installed firmware and full revised category census remain unverified. [Global support](https://www.mooeraudio.com/companyfile/GE200-Downloads-138.html) |

### GE200 original — regional hardware clarification

Checked 2026-10-18 against the [Chinese original GE200 product page](https://cn.mooeraudio.com/product/50.html), not Pro/Plus.

| Field | Evidence / qualification |
|---|---|
| Expression | Manufacturer explicitly supports simultaneous external expression use and multiple-parameter assignment. EXP2 is a ¼-inch stereo socket requiring a stereo cable. Toe-switch behavior remains unverified. |
| Screen | **3.5-inch TFT color**; touchscreen support remains unverified. TFT identifies the display technology, not touch capability. |
| Memory | Chinese page says 200 preset tones. Retain alongside the manual’s 200 editable locations; this does not establish separate extra factory storage or the factory-filled state of a used unit. |
| USB audio / driver distinction | Product page names Windows ASIO4ALL; the support page separately offers an ASIO driver package. Neither is a patch editor, and no driver was downloaded or tested. |


### GE200 original — manual expression and revision evidence

Checked 2026-10-18 in manufacturer-authored manual text on mirrors: original GE200 cover, matching controls, dimensions and printed pagination; separate from Pro/Plus. No generated mirror FAQ used and no PDF downloaded.

| Field | Evidence / qualification |
|---|---|
| Expression / toe | **Built-in toe-down activation switch confirmed.** Printed p.14 calibrates heel, toe, then forward pressure while confirming with VALUE; the final step sets activation sensitivity. Pages12–13 allow either expression pedal to target any parameter in nine blocks; marked parameters can also switch their block when expression is activated. EXP VOL PEDAL can provide master-volume behavior while the assigned function is inactive, saved per preset. [Original manual text](https://manualzz.com/doc/45462598/mooer-ge-200-owner-s-manual) |
| Processing / revision conflict | V2.0-aware manual pp.2,25 says **152 effects**, versus older151/product baseline. Its notice adds Mono Pitch, but printed p.29 still lists19 MOD choices. Preserve that internal revision mismatch; do not silently change MOD to20 or claim the later category census reconciles. Both counts describe the library, not simultaneous blocks. [Revised manual text](https://manualsnet.com/mooer/ge200) |


### GE200 original — live routing and loop operation

Checked 2026-10-18 in the [manufacturer-authored V2.0-aware manual body](https://manualsnet.com/mooer/ge200), printed pp.17–22; original GE200 identity verified above.

| Field | Evidence / qualification |
|---|---|
| Footswitch preset modes | Mode1 changes presets directly and supports hold-to-scroll. Mode2 selects a pending preset, then requires CTRL/TAP confirmation before changing. |
| Output routing | CAB SIM THRU independently bypasses cabinet simulation for left/right outputs; the example feeds a stage amp without cabinet simulation and PA with it. |
| Trails / firmware | V2.0-aware manual describes delay/reverb trails lasting a few seconds after CTRL bypass **and between presets**. This is a documented conditional function, not a measured seamless-switching guarantee. |
| Looper | PRE records dry guitar before processing, permitting effects changes on playback; POST records the processed tone. CTRL/TAP cycles record/play/overdub, double-press stops, hold clears. Reverse and half-speed are available; obscured switch icons in the text were not reconstructed. |

IR import capacity remains unverified: the checked original product/support/manual text did not establish a user-slot count. Pro/Plus slot counts are separate model evidence.

## GE200 Plus

<!-- firmware-pitch:MOOER::GE200 Plus begins -->
### Firmware and pitch audit — MOOER GE200 Plus

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-07-30 (manufacturer overview publication proxy). Official overview publication only; earliest shipment unresolved. Manufacturer firmware 1.0.4 is dated June 16, before this video, so the video is not proof of first availability. [launch 1](https://www.youtube.com/watch?v=dPhwf74YoCA) |
| Firmware / latest verification | 1.5.0 (Studio/update bundle; device payload unverified) — Located; latest status unverified. Current exact-model page lists Studio 1.5.0 dated 2026-10-29, with CTRL modes, separate outputs, linked amp/cab, bass models and fixes. Device payload not inspected; firmware date and span withheld. Older 1.0.5 is downloadable without release date; 1.0.4 has an explicit 2025-06-16 entry. Uniform November 3 uploads, Cloud app and USB driver do not establish device-firmware dates. [firmware 1](https://www.mooeraudio.com/Downloads_xq/9.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manual explicitly lists Poly Pitch as a poly pitch shifter; parameter table calls it Poly Shift, range ±1 octave. Also Detune and Octave. This documents the algorithm, not measured chord quality or latency. [pitch 1](https://device.report/m/dac41d68caaa3b9e7928fe5d232719513943c9cc10b0ed4e900a5057305b2d34) |
| Pitch / preset recall | 255 slots across 85 banks of three. SAVE stores edited preset; expression parameter assignments, volume/expression mode and toe mappings are saved per preset. Calibration is global. Exact held-pedal recall untested. |
| Pitch / DSP resources | Pitch shares a multi-purpose effect block with other algorithms. Calculated total preset DSP depends on selected models; manual warns of transient clipping near 100%. No isolated pitch percentage found; no sibling bypass-allocation rules assumed. |
| Pitch / qualifications | Exact GE200 Plus/Plus Li manufacturer manual body read on mirror; PDF title metadata says P2 incorrectly. No hardware measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE200 Plus Official Overview](https://www.youtube.com/watch?v=dPhwf74YoCA) — Published 2025-07-30; distinguishes white standard and purple battery Li variants. (Official-channel indexed publication and description read).
- [GE200 Plus official overview news page](https://www.mooeraudio.com/news/19.html) — Embeds the official overview. (Manufacturer page read).
- [GE200 Plus downloads and update notes](https://www.mooeraudio.com/Downloads_xq/9.html) — Studio 1.5.0 dated 2026-10-29; older 1.0.5 download and dated 1.0.4 entry. (Exact-model manufacturer page read).
- [GE200 Plus/GE200 Plus Li Owner’s Manual](https://device.report/m/dac41d68caaa3b9e7928fe5d232719513943c9cc10b0ed4e900a5057305b2d34) — Poly Pitch, octave range, preset SAVE and expression memory, total DSP meter. (Manufacturer-authored extracted manual body read on mirror).

<!-- firmware-pitch:MOOER::GE200 Plus ends -->

<!-- model-images:MOOER::GE200 Plus begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE200 Plus — powered-on top-down view**

[![MOOER GE200 Plus — powered-on top-down view](images/mooer-ge200-plus-top-f3c6f3ab7970.jpg)](images/mooer-ge200-plus-top-f3c6f3ab7970.jpg)

[Image source](https://mooer.jp/products/mooer-ge200plus). Complete standard white GE200 Plus from its exact regional product page. LCD depicts 04A ToneQueen Clean; lit module indicators, HOME/EXP buttons and A footswitch ring visible. All three footswitches and expression pedal shown. Displayed whole-preset DSP is not isolated pitch cost.

**MOOER GE200 Plus — rear connections**

[![MOOER GE200 Plus — rear connections](images/mooer-ge200-plus-rear-297369764eb0.jpg)](images/mooer-ge200-plus-rear-297369764eb0.jpg)

[Image source](https://mooer.jp/products/mooer-ge200plus). Full straight rear panel of the standard white Plus: instrument IN, stereo XLR, ground lift, stereo jack outputs, EXP2, headphones, USB Type-C, power switch and DC 9 V 1 A input. All connector legends readable; this view does not show the Pro model’s FX-loop or DIN MIDI sockets.

</details>
<!-- model-images:MOOER::GE200 Plus ends -->


Checked 2026-10-19;partial. Distinct from GE200 original,GE200 Pro andGE200 Plus Li. Manufacturer establishes guitar multi-effects;ownership,bass/vocal membership unverified. [Exact product](https://www.mooeraudio.com/products/232.html).

| Field | Evidence / qualification |
|---|---|
| Processing / choices | 270+ effects;74 preamps,26 amps,77 cabinets. Overlapping headline counts not summed. Simultaneous ceiling/category census unverified. |
| Factory / user memory | 255 preset locations;factory/user split andinitial fill unverified. |
| Expression | Built-in/external/toe support unverified;no sibling transfer. |
| Knobs / footswitches / buttons | Separate counts unverified;no visual audit. |
| Display | Diagonal,technology,color/touch unverified. |
| Dimensions / mass | Unverified. |
| I/O | Dual quarter-inch outs,balancedXLR,headphones,Bluetooth5.0,USB-C/OTG. Completeinput/controlports,wiring andUSBchannels/formats unverified. |
| Power / battery / USB | Standard-power edition;removable5.5-hour battery andRGB strip belong toPlus Li. Voltage,current,polarity,USBpower unverified. |
| IR / NAM / capture | Third-party2048-point IR,20userIRslots;MNRS sampleloading20slots. NativeNAM andcaptureworkflow unverified;conversion evidence below. |
| Editor / software | PCeditor andmobileMOOERCloud;exactOS qualifications below. |
| Looper / drums / live | 60-second stereo looper;70 drum/metronome patterns combined. Retention,scenes,routing/trails unverified. |
| Synth / acoustic | Dedicated synth/acoustic simulation unverified. |
| IDR verified used | Unknown. |
| IDR verified new | Unknown. |
| IDR condition-unverified ask | Unknown. ExactGE200Plus/GE200-Plus/GE200 Plus searches found noqualifiedShopeehardwareoffer;BluesPlusGE200presetpack rejected. Not proof ofmarketabsence. |

### Software and NAM qualification

| Field | Evidence / qualification |
|---|---|
| Firmware / import revision | [Exact support index](https://www.mooeraudio.com/Downloads_xq/9.html):V1.0.5,2026-08-25 addsNAMA2fileimport;V1.0.4,2025-05-06 initialrelease. Productsoftware includesupdating,backup,editing;separateUSBASIOdriver isnot recordingsoftware. Windows10+;macOS10.15+ listed. Installedversion andcurrenthostoperation untested. |
| NAM / native versus conversion | [Manufacturer announcement](https://www.mooeraudio.com/news/29.html) explicitly classifiesGE200Plus/Pro asA2conversion;GE1000/GS1000nativeLite statements not transferred. Supportedarchitectures,converterlimits andstorageallocation unresolved. |

No dependencies,firmware,software orfiles downloaded orrun.

### GE200 Plus — exact manual corrections

Checked 2026-10-19. [MOOER-authored family manual, Warwick-origin reproduction](https://device.report/m/0f55d0035aa3b836aedc07bc6662d8d67aa911fb928054d16bb80ceb7706ec81) explicitly titles both Plus and Plus Li; model-specific values below are standard Plus. Text inspection; revision date unverified. Supersedes initial unknowns.

| Field | Manual evidence / qualification |
|---|---|
| Expression | Built-in EXP1/toe; external EXP2 TRS10–100kΩ. |
| Controls / display | Two knobs,three A/B/C footswitches; seven function buttons plus module buttons,total unverified. 3.5-inch color LCD;touch unknown. |
| Dimensions / mass | 324 L×162 W×58 H mm;standard1.42kg. |
| Power | Standard9VDC1A,center-negative;supply capacity,not measured draw. USB power unknown;Li battery not transferred. |
| I/O / USB | Mono quarter-inch input;dual unbalanced quarter-inch outs,dual balancedXLR,3.5mm stereo phones,EXP2,USB-C. USB2.0 audio2-in/2-out,44.1kHz24-bit. |
| Memory | 85×3 writable destinations=255;factory fill unknown. Unsaved changes lost on preset change. |
| IR / processing | WAV44.1kHz24-bit≤2048points. FX/COMP35,DS/OD28,AMP100(46+28preamps,26complete),CAB77(23+54),NS3,EQ6,MOD38,DELAY11,REVERB9. Counts overlap;simultaneous ceiling unknown. |
| Live / software | Cross-preset trails require matching chains/delay/reverb models;module Trail controls within-preset tails. Windows ASIO required for low-latency audio;Mac driverless;Normal/Re-Amp,dry/wet routing. |

Printed pp.2–4,12,27–28,40–54. [Exact Japan standard page](https://mooer.jp/products/mooer-ge200plus) instead lists297×146×58mm,1.4kg;unresolved against manual dimensions/mass. Japan explicitly reserves battery operation forLi. Regional CAB SIM THRU wording includesPOWER AMP aswellasCAB,whereEnglishmanualdescribesCAB;scopeconflictretained. Remainingfactoryfill,fullbuttoncount,USBpower,currentlibrary,priceandconverterarchitecturelimitsarenotresolved.

## GE200 Plus Li

<!-- firmware-pitch:MOOER::GE200 Plus Li begins -->
### Firmware and pitch audit — MOOER GE200 Plus Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025 (manufacturer release year). Manufacturer explicitly introduces GE200 Plus and Plus Li in 2025. Exact Li first-shipment day unresolved; July 30 overview is later than the June 16 firmware entry. [launch 1](https://www.mooeraudio.com/products/232.html) |
| Firmware / latest verification | 1.5.0 (Studio/update bundle; device payload unverified) — Located; latest status unverified. Joint Plus/Plus Li manual directs the battery variant to the GE200 Plus updater. Current Studio/update bundle 1.5.0 is dated 2026-10-29; internal device firmware version unverified, so date/span withheld. Older 1.0.5 lacks a release date, while 1.0.4 is dated 2025-06-16. Upload timestamps and separate Cloud/USB-driver versions are not device release dates. [firmware 1](https://www.mooeraudio.com/Downloads_xq/9.html) [firmware 2](https://device.report/m/dac41d68caaa3b9e7928fe5d232719513943c9cc10b0ed4e900a5057305b2d34) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manual explicitly lists Poly Pitch as a poly pitch shifter; parameter table calls it Poly Shift, range ±1 octave. Also Detune and Octave. This documents the algorithm, not measured chord quality or latency. [pitch 1](https://device.report/m/dac41d68caaa3b9e7928fe5d232719513943c9cc10b0ed4e900a5057305b2d34) |
| Pitch / preset recall | 255 slots across 85 banks of three. SAVE stores edited preset; expression parameter assignments, volume/expression mode and toe mappings are saved per preset. Calibration is global. Exact held-pedal recall untested. |
| Pitch / DSP resources | Pitch shares a multi-purpose effect block with other algorithms. Calculated total preset DSP depends on selected models; manual warns of transient clipping near 100%. No isolated pitch percentage found; no sibling bypass-allocation rules assumed. |
| Pitch / qualifications | Joint manufacturer Plus/Plus Li manual explicitly covers the battery edition. No isolated Li DSP, tracking or latency measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE200 Plus Official Overview](https://www.youtube.com/watch?v=dPhwf74YoCA) — Published 2025-07-30; distinguishes white standard and purple battery Li variants. (Official-channel indexed publication and description read).
- [GE200 Plus official overview news page](https://www.mooeraudio.com/news/19.html) — Embeds the official overview. (Manufacturer page read).
- [GE200 Plus downloads and update notes](https://www.mooeraudio.com/Downloads_xq/9.html) — Studio 1.5.0 dated 2026-10-29; older 1.0.5 download and dated 1.0.4 entry. (Exact-model manufacturer page read).
- [GE200 Plus/GE200 Plus Li Owner’s Manual](https://device.report/m/dac41d68caaa3b9e7928fe5d232719513943c9cc10b0ed4e900a5057305b2d34) — Poly Pitch, octave range, preset SAVE and expression memory, total DSP meter. (Manufacturer-authored extracted manual body read on mirror).
- [GE200 Plus/Plus Li joint manufacturer introduction](https://www.mooeraudio.com/products/232.html) — Explicit 2025 introduction; purple Li adds removable battery and RGB strip, with shared processing family. (Manufacturer product body read).

<!-- firmware-pitch:MOOER::GE200 Plus Li ends -->

<!-- model-images:MOOER::GE200 Plus Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE200 Plus Li — powered-on top-down view**

[![MOOER GE200 Plus Li — powered-on top-down view](images/mooer-ge200-plus-li-top-d27b61ee6af3.jpg)](images/mooer-ge200-plus-li-top-d27b61ee6af3.jpg)

[Image source](https://mooer.jp/products/mooer-ge200plus-li). Complete top-down product image from the exact Plus Li page: purple chassis, GE200Plus Li badge, multicolour expression pedal and illuminated strip. LCD depicts 04A ToneQueen Clean with lit A ring. Screen artwork includes SEND/RETURN and PWRAMP blocks despite the pictured chassis lacking loop sockets; do not infer hardware from this artwork. DSP total is not pitch cost.

**MOOER GE200 Plus Li — rear connections**

[![MOOER GE200 Plus Li — rear connections](images/mooer-ge200-plus-li-rear-c1ffc7e169d4.jpg)](images/mooer-ge200-plus-li-rear-c1ffc7e169d4.jpg)

[Image source](https://mooer.jp/products/mooer-ge200plus-li). Full straight rear panel of purple Plus Li: instrument IN, stereo XLR, ground lift, stereo jack outputs, EXP2, headphones, USB Type-C, power switch and DC 9 V 3 A input. All connector positions visible with readable legends; no physical FX-loop or DIN MIDI sockets in this view.

</details>
<!-- model-images:MOOER::GE200 Plus Li ends -->


Checked 2026-10-19; partial. Separate battery variant; bass/vocal suitability and ownership unverified. [Manufacturer family page explicitly covering both versions](https://www.mooeraudio.com/products/232.html).

| Field | Evidence / qualification |
|---|---|
| Expression | Built-in/external/toe support unverified. |
| Knobs / footswitches / buttons | Separate counts unverified; no visual audit. |
| Display | Size, color, technology and touch unverified. |
| Processing / choices | 270+ effects; 74 preamps, 26 amps, 77 cabinets. Headline counts overlap; simultaneous ceiling and category census unverified. |
| Memory | 255 preset locations; factory/user split unknown. |
| Dimensions / mass | Unverified; no sibling transfer. |
| Power / battery / USB | Purple Li version: removable lithium battery, advertised 5.5 hours, RGB strip. Voltage, current, polarity, charge time and USB power unverified. |
| I/O | Dual quarter-inch outs, balanced XLR, headphones, Bluetooth 5.0, USB-C OTG/audio/MIDI. Complete inputs, channels and wiring unverified. |
| IR / NAM / capture | 20 user IR slots, 2048 points; 20 MNRS sample slots. Native/converted NAM, capture workflow and Li-specific firmware compatibility unverified. |
| Editor / software | Dedicated PC editor and mobile MOOER Cloud. OS/version compatibility unverified; ASIO interface is not recording software. |
| Looper / drums / live | 60-second stereo looper; 70 drum/metronome patterns combined. Retention, scenes and trails unverified. |
| Synth / acoustic | Dedicated simulation unverified. |
| IDR verified used | Unknown. |
| IDR verified new | Unknown. |
| IDR condition-unverified ask | Unknown. Exact Shopee queries returned no qualified offer; not proof of market absence. Seller/item, condition, stock, bundle, warranty and voucher unverified. |

The shared product page explicitly names Plus Li; GE200 original/Pro specifications and standard Plus firmware/NAM announcements were not transferred. Text evidence only; no downloads or device operation.

### GE200 Plus Li — exact family manual follow-up

Checked 2026-10-19. [Manufacturer-authored manual reproduced from Warwick](https://device.report/m/0f55d0035aa3b836aedc07bc6662d8d67aa911fb928054d16bb80ceb7706ec81), title explicitly GE200 Plus / GE200 Plus Li; Li battery/lighting sections match the manufacturer product identity. Original Warwick URL returned 404; Rockboard copy unavailable. Text inspection only; revision date not established. The following supersedes initial unknowns.

| Field | Manual evidence / qualification |
|---|---|
| Expression | Built-in EXP1 with toe switch; external EXP2 TRS, 10–100kΩ. |
| Knobs / footswitches / buttons | Two knobs; three main footswitches A/B/C. Seven named function buttons plus module buttons; full button total unverified. Toe switch separate. |
| Display | 3.5-inch color LCD; touch unverified. |
| Dimensions / mass | 324 L ×162 W ×58 H mm; Li 1.5kg. |
| Power / battery / USB | Li supply 9VDC 3A, center-negative; capacity specification, not measured draw. Battery 3000mAh,22.2Wh,7.4V; approximately 2h10 charging with original adapter, unit off. USB power unverified. |
| I/O / USB | Mono quarter-inch input; two unbalanced quarter-inch outputs, two balanced XLR, stereo 3.5mm phones, EXP2, USB-C. USB2.0 audio 2-in/2-out,44.1kHz/24-bit. |
| IR / processing | WAV44.1kHz/24-bit,≤2048 points; nine module types, not proof of simultaneous ceiling. |

Printed pp.2–4,40–41 support these entries. Standard Plus has a different supply/mass; those values were not assigned to Li. Firmware/NAM, category census, factory memory and qualified IDR remain unresolved.

### GE200 Plus Li — memory and trails qualification

Checked 2026-10-19 against the [same manufacturer-authored family manual](https://device.report/m/0f55d0035aa3b836aedc07bc6662d8d67aa911fb928054d16bb80ceb7706ec81), printed pp.11–16,27–28; text only.

| Field | Evidence / qualification |
|---|---|
| Memory / saving | 85 banks × A/B/C =255 selectable save destinations; factory-filled count remains unknown. Unsaved edits disappear on preset change. SAVE opens storage/name selection; SAVE again commits, other keys except SELECT cancel. |
| CTRL / expression | Per-preset module-toggle/tap assignments and pedal mappings require saving. Calibration is global; EXP2 skips toe-force step. |
| Trails / routing | Cross-preset spillover requires matching chain configuration and delay/reverb models. Within-preset trails use each delay/reverb Trail parameter. CAB SIM THRU bypasses cabinets on quarter-inch/headphone outputs and locks CAB last. |
| USB / software | Windows low-latency audio requires ASIO; Mac is driverless. Normal/Re-Amp and per-side dry/wet recording supported. |

These operating details do not establish additional protected factory memory, unrestricted spillover, a scene engine or Li-specific NAM firmware support. No device operation or download.

### GE200 Plus Li — manual category census

Checked 2026-10-19; [same exact family manual](https://device.report/m/0f55d0035aa3b836aedc07bc6662d8d67aa911fb928054d16bb80ceb7706ec81), printed pp.42–54. Counts follow numbered model lists, not parameter rows.

| Field | Appendix choices / qualification |
|---|---|
| Processing / categories | FX/COMP35; DS/OD28; AMP100 (46 classic preamps+28 boutique preamps+26 complete amps); CAB77 (23 classic+54 boutique); NS3; EQ6; MOD38; DELAY11; REVERB9. |
| Processing / interpretation | Nine category lists total307 placements, including duplicated algorithms across FX/COMP, MOD and NS; not307 unique effects or simultaneous blocks. Published270+ headline retained. Installed-version census and simultaneous ceiling remain unverified. |
| Synth / bass classification | Pitch, ring and filter choices alone do not establish a dedicated synth engine; Bassman-named guitar models do not establish bass-instrument suitability. |

Revision date remains unverified; these are the inspected manual's counts, not proof of the current firmware library. Button total, Li-specific NAM support, factory-filled memory and qualified IDR offers remain open.

### GE200 Plus Li — regional source conflicts

Checked 2026-10-19. [MOOER Japan exact Li page](https://mooer.jp/products/mooer-ge200plus-li), linked by the global manufacturer's JP navigation, supplies regional product evidence.

| Field | Conflict / qualification |
|---|---|
| Dimensions / mass | Japan lists297×146×58mm,1.4kg; family manual lists324 L×162 W×58 H mm,Li1.5kg. No measured reconciliation; neither value silently replaces the other. |
| Power / charge | Japan overview says approximately2.5h charging; manual says2h10 with original adapter and unit off. Different conditions/revision remain unresolved. |
| Processing / categories | Japan lists100amps,77cabinets,130effects; the manual's non-amp/non-cab category placements sum130. Arithmetic agreement does not establish unique algorithms or current firmware census. |
| Routing / live | Japan CAB SIM THRU describes bypassing and locking both POWER AMP and CAB; English manual describes CAB. Scope discrepancy retained. Japan C-hold text says exit Groove Station; English manual says enter tap tempo. |
| Firmware / NAM | [Global support index](https://www.mooeraudio.com/Downloads_xq/9.html) explicitly namesGE200 Plus, notLi; [A2 announcement](https://www.mooeraudio.com/news/29.html) namesPlus/Pro conversion,notLi. These pages do not independently establish exactLi firmware compatibility. Unknown, not unsupported. |

No regional JPY price converted to IDR; no firmware/manual files downloaded or hardware operated. Full button count, factory-filled memory and qualified IDR remain open.

## GE200 Pro

<!-- firmware-pitch:MOOER::GE200 Pro begins -->
### Firmware and pitch audit — MOOER GE200 Pro

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-07-30 (manufacturer official video index proxy). Official MOOER launch-video date indexed for the exact Pro model; earliest shipment remains unresolved. Original GE200 and Pro Li are separate records. [launch 1](https://www.effectsdatabase.com/model/mooer/ge200/pro) [launch 2](https://www.youtube.com/watch?v=z_Qx6fkrQ58) |
| Firmware / latest verification | 1.5.0 (MOOER Studio/update bundle; device payload unverified) — Located; latest status unverified. English page dates MOOER Studio 1.5.0 to 2026-10-29 under firmware downloads; notes include CTRL modes, output-volume separation, linked amp/cab selection, bass models and fixes. Chinese page calls offered versions firmware, but internal device payload was not checked. Release-to-update span is withheld. Older 1.3.2 remains listed without a release date. Uniform November3 upload timestamps, Cloud app and USB driver are separate evidence. [firmware 1](https://www.mooeraudio.com/Downloads_xq/5.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/3.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manufacturer manual identifies FXB Poly Pitch as a poly pitch shifter; pitch parameter table calls it Poly Shift, range ±1 octave. Also Detune and Octave. Poly classification applies to that algorithm; no measured chord-tracking quality or latency. [pitch 1](https://device.report/m/535174c985b308a40e9f1ce95e9fe12dea91f3e2e605ee3beb5464aface35b6b) |
| Pitch / preset recall | 255 slots across 85 banks of three. SAVE selects bank/slot and stores edits; per-preset CTRL assignments and expression mapping documented. Exact held-pedal recall untested. |
| Pitch / DSP resources | FXB pitch shares its block with other algorithms. Total-preset DSP meter reflects selected models; manual warns of transient clipping near 100%. No isolated pitch percentage located. GE1000 allocation or bypass rules are not assumed for this device. |
| Pitch / qualifications | Manufacturer-authored July 2024 manual on mirror, pp8,12–19,39,51–52; later firmware may differ. No hardware measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [GE200 Pro official-video publication index](https://www.effectsdatabase.com/model/mooer/ge200/pro) — MOOER official video indexed 2024-07-30; later tutorial is September 6. (Exact-model video index read).
- [MOOER GE200 Pro Multi-Effect Official Video](https://www.youtube.com/watch?v=z_Qx6fkrQ58) — Exact video linked from dated model index. (Official-channel indexed identity read).
- [GE200 Pro English download and update notes](https://www.mooeraudio.com/Downloads_xq/5.html) — MOOER Studio 1.5.0 dated 2026-10-29; older 1.3.2 listed; upload timestamps separate. (Manufacturer exact-model page read).
- [GE200 Pro Chinese download page](https://cn.mooeraudio.com/Downloads_xq/3.html) — Firmware usage heading for GE200 Pro; 1.5.0 and 1.3.2 packages, separate Cloud and audio driver. (Manufacturer page read).
- [GE200 Pro/GE200 Pro Li Owner’s Manual — original English](https://device.report/m/535174c985b308a40e9f1ce95e9fe12dea91f3e2e605ee3beb5464aface35b6b) — FXB Poly Pitch, ±1 octave parameter, 255 slots, SAVE and total-preset DSP meter. (Manufacturer-authored extracted body read on mirror).

<!-- firmware-pitch:MOOER::GE200 Pro ends -->

<!-- model-images:MOOER::GE200 Pro begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE200 Pro — powered-on top-down view**

[![MOOER GE200 Pro — powered-on top-down view](images/mooer-ge200-pro-top-ea929ef2d0a0.jpg)](images/mooer-ge200-pro-top-ea929ef2d0a0.jpg)

[Image source](https://mooer.jp/products/mooer-ge200pro). Complete top-down product image from the standard GE200 Pro page, with GE200Pro chassis marking, unlit expression-pedal surface and no Pro Li ambient strip. Display depicts 04A ToneQueen Clean with illuminated switches. Its battery icon is shared screen artwork and does not establish battery hardware in the standard model; displayed DSP total is not pitch cost.

**MOOER GE200 Pro — rear connections**

[![MOOER GE200 Pro — rear connections](images/mooer-ge200-pro-rear-415349ae16d5.jpg)](images/mooer-ge200-pro-rear-415349ae16d5.jpg)

[Image source](https://mooer.jp/products/mooer-ge200pro). Full straight-on rear panel from the exact standard Pro page: EXP2, instrument IN, FX-loop send/return, stereo XLR, ground lift, stereo jack outputs, headphones, shared MIDI IN/OUT, USB Type-C, power switch and DC9V input. Legends readable; the regional description contains copied Li wording, so battery claims are not taken from this page.

</details>
<!-- model-images:MOOER::GE200 Pro ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE200-PRO source begins -->

Reviewed **2026-10-14**. **Partial**, eligible guitar multi-effects. Separate from original GE200, GE200 Pro Li and GE200 Plus. Sources identify both Pro variants explicitly; battery specifications are not transferred to the non-Li model.

### Required fields

| Field | Evidence / unknown |
|---|---|
| Expression | Built-in EXP1 with assignable **toe switch**; external EXP2 through one 1/4-inch TRS socket, documented 10–100 kOhm pedal range [M,J] |
| Knobs / footswitches / buttons | **2 / 5 / 7 plus module-button row**. MASTER/SELECT; BANK up/down,A/B/C; HOME,SAVE,EXP,SYSTEM,GLB-EQ,CTRL,GROOVE STATION. Total module-row button count **?** pending visual check. Toe and rear switches separate [M,J] |
| Display | **3.5-inch color LCD**; explicit touchscreen specification **?** [P,J] |
| Dimensions / weight | **324×162×58 mm, manufacturer L×W×H;1.6 kg**. Large under the defined footprint test in either horizontal orientation. Maximum pedal-up height **?** [MOOER-GE200-PRO-M] |
| Architecture | **11 module types**, movable chain, DSP-use limits; includes FX LOOP utility, not eleven unrestricted copies of arbitrary algorithms [MOOER-GE200-PRO-M] |
| Category choices | Inspected original appendix: **FXA35,DS/OD28,POWERAMP9,EQ6,FXB38,DELAY11,REVERB9**. FXA/FXB share some algorithms. AMP/CAB/NS detailed counts not independently transcribed in this pass [MOOER-GE200-PRO-M] |
| Model-total disagreement | Global launch page advertises **286**. Japanese regional copy lists **100 amps,9 power amps,77 cabs,114 effects**, with different inclusion/firmware context not resolved. Do not sum a supposedly unique current grand total [P,J] |
| Presets | **255 locations=85 banks×3**, editable; factory-filled/dedicated user split **?** [M,P] |
| Synth / acoustic simulator | Not established in this pass; absence of matching names in the older appendix is not a current-firmware exclusion |
| Audio I/O | **One mono** 1/4-inch instrument input; one mono send and return;2×1/4-inch unbalanced outputs;2×balanced XLR outputs;3.5mm stereo headphones. No mic/phantom or analog aux input in the full connector list [MOOER-GE200-PRO-M] |
| MIDI / USB | **One 5-pin DIN socket, selectable MIDI IN or OUT**, not two sockets. USB-C supports USB-MIDI and **2-in/2-out,24-bit/44.1kHz** audio, dry/wet recording and reamp [M,J] |
| Power | **9V DC,1A supply,center-negative**. No internal battery on non-Li Pro. USB-powered operation not established; USB audio does not prove bus power [M,J] |
| IR / proprietary imports | **20 user IR slots,up to2048 samples,WAV44.1kHz/24-bit**; separate **20 MNRS amp-model slots**. GE Labs sampling/import workflow is not onboard capture [P,M] |
| NAM | Manufacturer **GE200 Pro-family NAM A2 conversion**, not unrestricted native loading. Exact minimum firmware, architecture and region restrictions remain **?** [MOOER-GE200-PRO-N] |
| Computer editor | MOOER Studio **Windows/macOS** full editing. Older manual gives Win10+/macOS10.11+; current Chinese-region download page instead gives Win10+/macOS10.15+ for updating. Preserve version/region distinction; do not substitute another model's installer [M,D] |
| Mobile software | MOOER Cloud **iOS/Android** preset/sample management supported; independent verification of full mobile parameter editing **?**. Current iOS listing requires15.6+; Android minimum **?** [A,G,M] |
| Other features | **60s looper,70 drum patterns**, synchronized Groove Station, tuner,tap tempo,global EQ,Bluetooth audio,documented delay/reverb trails. FX-loop serial/parallel routing is not proof of two independent complete internal chains [P,J,M] |

### IDR evidence

| Condition / channel | Amount | Qualification |
|---|---:|---|
| Shopee, mixed Pro/Pro Li item [MOOER-GE200-PRO-S] | **? per model** | Saved discovery was Rp5.950.000–Rp6.950.000, but the exact variant-price mapping was not established; direct reopening failed. Not a GE200 Pro price range |
| Indonesian retailer: Galeri Musik Indonesia [MOOER-GE200-PRO-R] | **Rp5.800.000** | Current indexed page marks available. This is a retailer observation, **not Shopee checkout evidence**; shipping, accessories and final stock not verified |
| Used | **?** | No condition-verified used offer obtained |

The separately found Rp6.896.000 Shopee hardware offer is explicitly **Pro Li** and is not assigned to this model. No foreign conversion, voucher deduction or percentage-of-new used estimate is used.

### Evidence limitations

[MOOER-GE200-PRO-M] is the manufacturer-authored owner's manual transcription, beginning after the mirror's generated introduction/FAQ. Actual contents and appendix sections were read; the linked PDF could not be opened/rendered, so no visual control-count verification is claimed. Its original algorithm inventory is not represented as a tested October2026 firmware inventory. [MOOER-GE200-PRO-J] has mixed Pro/Li introductory copy; variant-specific power/weight use the explicitly separated manual specifications. Global product wording about stereo I/O does not override the manual's **single mono instrument input**.

[MOOER-GE200-PRO-M]: https://device.report/manual/14206389
[MOOER-GE200-PRO-P]: https://www.mooeraudio.com/products/205.html
[MOOER-GE200-PRO-J]: https://mooer.jp/products/mooer-ge200pro
[MOOER-GE200-PRO-N]: https://www.mooeraudio.com/news/29.html
[MOOER-GE200-PRO-D]: https://cn.mooeraudio.com/Downloads_xq/3.html
[MOOER-GE200-PRO-A]: https://apps.apple.com/id/app/mooer-cloud/id6471785934
[MOOER-GE200-PRO-G]: https://play.google.com/store/apps/developer?hl=en&id=MOOER
[MOOER-GE200-PRO-S]: https://shopee.co.id/Mooer-GE200-PRO-GE-200-PRO-GE200-PRO-Li-Amp-Modeling-Multi-Effects-Processor-i.3012339.46856067378
[MOOER-GE200-PRO-R]: https://galerimusikindonesia.com/product/mooer-ge200-pro-guitar-multi-effects-processor-id/

Next: **GE200 Pro Li**; verify its battery, supply, mass and exact Shopee offer separately. Resolve the module-button count, touch status, current category totals, firmware restrictions and used prices before declaring full verification.
<!-- MOOER-GE200-PRO source ends -->

### GE200 Pro — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and display): **2/5/7 + module-button row**; complete button total ?
- **External expression / toe switch** (Hardware, expression and display): EXP2 TRS; built-in toe switch yes
- **Published dimensions, mm; weight** (Hardware, expression and display): **324×162×58 (L×W×H);1.6kg**
- **Size classification** (Hardware, expression and display): Large under either horizontal orientation
- **Display** (Hardware, expression and display): **3.5-inch color LCD; touch ?**
- **Blocks and category choices** (Processing, memory and loading): **11 module types**, DSP-limited chain including FX LOOP. Original appendix: **FXA35,DS/OD28,POWERAMP9,EQ6,FXB38,DELAY11,REVERB9**. AMP/CAB/NS exact appendix subtotals not independently transcribed
- **Presets** (Processing, memory and loading): **255=85×3**; editable, factory-filled split ?
- **IR / NAM / proprietary models** (Processing, memory and loading): **20 user IRs up to2048 samples**, WAV44.1kHz/24-bit;20 separate MNRS amp slots; **NAM A2 conversion**
- **Synth / acoustic simulator** (Processing, memory and loading): Current algorithms ?
- **Audio and control ports** (Ports, power and software): **One mono input**,mono send/return;2×1/4-inch and2×XLR out;3.5mm phones;EXP2;**one DIN socket selectable IN/OUT**;USB-C
- **Power / battery** (Ports, power and software): **9V/1A center-negative**; no internal Li battery; USB-powered operation ?
- **Configuration and recording** (Ports, power and software): Studio Windows/macOS;Cloud iOS/Android preset/sample management,full mobile editing ?. **USB2-in/2-out24-bit44.1kHz**, MIDI,dry/wet,reamp
- **Practice/live** (Ports, power and software): **60s looper;70 rhythms**,sync,tuner,tap,globalEQ,FX-loop serial/parallel,delay/reverb trails
- **Used IDR** (Separate IDR evidence): ?
- **Shopee retail/indexed evidence** (Separate IDR evidence): **? per variant**; earlier mixed Pro/Pro Li item cannot supply a model-specific range
- **Separate local retailer / qualification** (Separate IDR evidence): GMI **Rp5.800.000**, indexed available; not Shopee checkout evidence

Sources: [effects/findings/2026-10-14-mooer-ge200-pro.md](MOOER.md#ge200-pro)<!-- historical-link:mooer-015 -->, [effects/shopee-multifx-4.md](../research-state.json)<!-- historical-link:mooer-016 -->. No legacy file was deleted.

### Preserved fourth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Findings commit** (Immediate model commits): `65454759f24b3aca8ce021a9a585b117483f90e7`

[Original shared source](../research-state.json)<!-- historical-link:mooer-017 -->,retained pending complete navigation/provenance audits.

### GE200 Pro — numbered amp, cabinet and noise inventories, 2026-10-18

Manufacturer-authored [own manual appendix](https://device.report/manual/14206389), printed pp44–49; manual body and numbered tables used, not the mirror introduction/FAQ. Original edition/installed firmware remain unconfirmed.

| Field | Appendix count / qualification |
|---|---|
| Category choices / AMP | Numbered groups give **46 classic preamps +28 boutique preamps +26 boutique complete amps =100 AMP entries**. Preamp-only versus complete-amp variants are distinct selector entries, not100 unique source amplifiers or simultaneous blocks. |
| Category choices / CAB | **23 Classic +54 Boutique =77 cabinet entries**. Boutique includes ChopTones active-labelled entries; these factory choices are separate from the20 user IR slots. Repeated source cabinet identities are not deduplicated across modeling variants. |
| Category choices / NS | **Three: Noise Killer, Intel Reducer, Noise Gate**. Intel Reducer targets white-noise separation; the gate offers threshold/attack/release/damping controls. These alternatives fill the earlier NS count gap. |

These numbered appendix counts corroborate the regional100-amp/77-cab wording, but do not reconcile the advertised286 grand total or certify a current firmware library. Historical source rows remain intact.


### GE200 Pro — looper persistence and selective reset, 2026-10-18

[Manufacturer-authored own manual](https://device.report/manual/14206389), printed pp21–23,32; document behavior, not a device test.

| Field | Verified behavior / qualification |
|---|---|
| Looper / undo and view exit | Hold the record/play/dub control for **Undo**, hold again for **Redo** after multiple layers. Press footswitch A to stop; holding A deletes the full recording. Looper/drums **continue when Groove Station view is closed**; reopen it to stop them. This does not establish power-off storage or preset-change persistence. |
| Looper / automatic start and sync | AUTO REC arms recording until input exceeds the selected threshold; threshold0 disables it. DRUM SYNC gives a **one-bar count-in** and aligns loop length to bars using half-bar rounding. These are timing controls, not additional loop tracks. |
| Memory / reset selection | Reset independently selects **Presets**, **Global Settings**, and **MNRS/IRS**. Preset reset deletes created/modified/imported presets; global reset includes MIDI, USB, trails and language; model reset deletes imported MNRS/GIR/IR data. This does not specify the factory-filled location count or guarantee backup recovery. |


### GE200 Pro — output EQ and instrument input trim, 2026-10-18

[Manufacturer-authored own manual](https://device.report/manual/14206389), printed pp23–24; manual body used, not generated mirror FAQ. Original edition and installed firmware remain unconfirmed.

| Field | Documented routing / qualification |
|---|---|
| I/O / global output EQ | Quarter-inch outputs and headphones share one Global EQ selection; **XLR has independent enable and parameter settings**. Frequency, high-cut and low-cut adjustments tailor outputs without editing each preset. This does not establish independent preset effect chains or different signals at every physical connector. |
| I/O / input trim | Global input level spans **−45 to +6 dB** and affects the **instrument input only**, excluding Bluetooth and USB audio. It can reduce input overload; this setting does not establish a published maximum analog input level or additional audio channels. |

## GE200 Pro Li

<!-- firmware-pitch:MOOER::GE200 Pro Li begins -->
### Firmware and pitch audit — MOOER GE200 Pro Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-07-30 (manufacturer official video index proxy). Joint GE200 Pro/Pro Li series launch-video index proxy; earliest Li retail shipment remains unresolved. Manual explicitly distinguishes the integrated-battery Li variant. [launch 1](https://www.effectsdatabase.com/model/mooer/ge200/pro) [launch 2](https://www.youtube.com/watch?v=z_Qx6fkrQ58) |
| Firmware / latest verification | 1.5.0 (MOOER Studio/update bundle; device payload unverified) — Located; latest status unverified. Joint Pro/Pro Li manual directs both variants to the GE200 PRO updater. Current download lists MOOER Studio 1.5.0 dated 2026-10-29; device payload version was not checked. Older 1.3.2 has no release date on this page. Span withheld; package upload dates, Cloud app and USB driver are separate. No Li-specific firmware branch established. [firmware 1](https://www.mooeraudio.com/Downloads_xq/5.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/3.html) [firmware 3](https://device.report/m/535174c985b308a40e9f1ce95e9fe12dea91f3e2e605ee3beb5464aface35b6b) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manufacturer manual identifies FXB Poly Pitch as a poly pitch shifter; pitch parameter table calls it Poly Shift, range ±1 octave. Also Detune and Octave. Poly classification applies to that algorithm; no measured chord-tracking quality or latency. [pitch 1](https://device.report/m/535174c985b308a40e9f1ce95e9fe12dea91f3e2e605ee3beb5464aface35b6b) |
| Pitch / preset recall | 255 slots across 85 banks of three. SAVE selects bank/slot and stores edits; per-preset CTRL assignments and expression mapping documented. Exact held-pedal recall untested. |
| Pitch / DSP resources | FXB pitch shares its block with other algorithms. Total-preset DSP meter reflects selected models; manual warns of transient clipping near 100%. No isolated pitch percentage located. GE1000 allocation or bypass rules are not assumed for this device. |
| Pitch / qualifications | Joint manufacturer Pro/Pro Li manual explicitly covers the battery variant. Poly Pitch, storage and DSP meter apply through that joint documentation; no Li hardware measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [GE200 Pro official-video publication index](https://www.effectsdatabase.com/model/mooer/ge200/pro) — MOOER official video indexed 2024-07-30; later tutorial is September 6. (Exact-model video index read).
- [MOOER GE200 Pro Multi-Effect Official Video](https://www.youtube.com/watch?v=z_Qx6fkrQ58) — Exact video linked from dated model index. (Official-channel indexed identity read).
- [GE200 Pro English download and update notes](https://www.mooeraudio.com/Downloads_xq/5.html) — MOOER Studio 1.5.0 dated 2026-10-29; older 1.3.2 listed; upload timestamps separate. (Manufacturer exact-model page read).
- [GE200 Pro Chinese download page](https://cn.mooeraudio.com/Downloads_xq/3.html) — Firmware usage heading for GE200 Pro; 1.5.0 and 1.3.2 packages, separate Cloud and audio driver. (Manufacturer page read).
- [GE200 Pro/GE200 Pro Li Owner’s Manual — original English](https://device.report/m/535174c985b308a40e9f1ce95e9fe12dea91f3e2e605ee3beb5464aface35b6b) — FXB Poly Pitch, ±1 octave parameter, 255 slots, SAVE and total-preset DSP meter. (Manufacturer-authored extracted body read on mirror).
- [GE200 Pro/Pro Li joint manufacturer page](https://www.mooeraudio.com/products/205.html) — Battery-equipped Pro Li is a distinct variant within the shared processor family. (Manufacturer page previously read).

<!-- firmware-pitch:MOOER::GE200 Pro Li ends -->

<!-- model-images:MOOER::GE200 Pro Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE200 Pro Li — powered-on top-down view**

[![MOOER GE200 Pro Li — powered-on top-down view](images/mooer-ge200-pro-li-top-2e0ddd9c6e82.jpg)](images/mooer-ge200-pro-li-top-2e0ddd9c6e82.jpg)

[Image source](https://mooer.jp/products/mooer-ge200pro-li). Complete top-down product image from the exact Pro Li regional page. Purple chassis, GE200Pro Li badge, multicolour expression pedal and illuminated ambient strip distinguish this variant. LCD depicts 04A ToneQueen Clean with lit footswitch rings; total preset DSP shown is not isolated pitch cost.

**MOOER GE200 Pro Li — rear connections**

[![MOOER GE200 Pro Li — rear connections](images/mooer-ge200-pro-li-rear-41db07b9cf72.jpg)](images/mooer-ge200-pro-li-rear-41db07b9cf72.jpg)

[Image source](https://mooer.jp/products/mooer-ge200pro-li). Complete straight rear panel of the purple Pro Li: EXP2, instrument IN, FX-loop send/return, stereo XLR, ground lift, stereo jack outputs, headphones, shared MIDI IN/OUT, USB Type-C, power switch and DC 9 V input. Connector legends readable; internal battery is not visible.

</details>
<!-- model-images:MOOER::GE200 Pro Li ends -->


Consolidated 2026-10-16. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE200-PRO-LI source begins -->

Reviewed **2026-10-14**. **Partial**, eligible guitar multi-effects. This battery version is a separate hardware record from GE200 Pro and original GE200. The shared manufacturer manual explicitly distinguishes these Pro variants; common architecture is therefore documented, not inferred from similar names.

### Required fields

| Field | Evidence / unknown |
|---|---|
| Expression | Built-in EXP1 with assignable toe switch; external EXP2,1/4-inch TRS,10–100kOhm documented range [M,J] |
| Knobs / footswitches / buttons | **2 /5 /7 plus module-button row**. Complete module-row count **?**; toe switch and rear toggles separate [M,J] |
| Screen | **3.5-inch color LCD**; explicit touchscreen specification **?**. Li ambient LED strip is not another display [P,J] |
| Dimensions / weight | **324×162×58mm (published L×W×H),1.789kg**; large under either horizontal orientation. Raised-pedal height **?** [MOOER-GE200-PRO-LI-M] |
| Battery / power | **7.4V,3000mAh,22.2Wh rechargeable lithium;9V DC/3A center-negative supply**. Approximately5.5h rated runtime; manual about2h10min charging, original adapter/device off. Regional copy rounds charging to2.5h. These are manufacturer claims, not measured results [M,J] |
| USB powering | **Not established**. USB-C recording is not proof of USB-powered operation or charging |
| Blocks | **11 module types**, movable chain,DSP limits,including FX LOOP utility. Serial/parallel loop support is not two complete internal chains [MOOER-GE200-PRO-LI-M] |
| Category choices | Original manual: **FXA35,DS/OD28,POWERAMP9,EQ6,FXB38,DELAY11,REVERB9**. AMP/CAB/NS exact appendix counts not independently transcribed here. FXA/FXB overlap; no unique grand total derived [MOOER-GE200-PRO-LI-M] |
| Library total | Global launch **286** versus regional **100 amps+9 power amps+77 cabs+114 effects**; inclusion/firmware difference unresolved [P,J] |
| Presets | **255=85 banks×3**, editable; factory-filled/dedicated factory/user split **?** [MOOER-GE200-PRO-LI-M] |
| Synth / acoustic simulator | Current specific algorithms **?**; neither an IR loader nor pitch effects establish these features |
| Connections | One mono1/4-inch instrument input; mono send/return;2×1/4-inch unbalanced outputs;2×balanced XLR outputs;3.5mm stereo phones;EXP2;**one switchable 5-pin MIDI IN/OUT socket**;USB-C;DC. No mic/phantom or analog aux input in complete port list [MOOER-GE200-PRO-LI-M] |
| IR / captures | **20 user IR slots,2048-sample maximum,WAV44.1kHz/24-bit**; separate20MNRS amp slots. GE Labs import workflow is not onboard capture [P,M] |
| NAM | **GE200 Pro-family NAM A2 conversion**, not native. Match Li/region firmware and converter; exact architecture/minimum firmware restrictions remain **?** [MOOER-GE200-PRO-LI-N] |
| Editors | MOOER Studio **Windows/macOS** full editor. Old manual Win10+/macOS10.11+ versus current Chinese-region updating requirement Win10+/macOS10.15+; do not cross-install regional packages [M,D] |
| Mobile apps | MOOER Cloud **iOS/Android** preset/sample management. Full mobile parameter editing not independently verified; current iOS minimum15.6+,Android minimum **?**,Linux editor not established [A,G,M] |
| USB / stage / practice | **2-in/2-out24-bit44.1kHz**,USB-MIDI,dry/wet/reamp;**60s looper,70 drum patterns**,sync,tuner,tap,globalEQ,Bluetooth audio,delay/reverb trails; customizable ambient LED strip on Li [P,J,M] |

### IDR listing evidence

| Channel / condition | Amount | Evidence and limitation |
|---|---:|---|
| Shopee retail hardware listing; detailed condition unknown [MOOER-GE200-PRO-LI-S] | **Rp6.896.000** | Shop96878449/item43405138331, displayed seller name **Nafiri Music Store**. Indexed title explicitly ProLi with battery. Direct reopening failed; indexed page about2months old, checkout stock/accessories/warranty unverified. Seller name is not independent authentication |
| Indonesian retailer, historical indexed offer [MOOER-GE200-PRO-LI-R] | **Rp6.895.000** | Galeri Musik Indonesia page marked available in an older crawl; direct reopening failed. Separate retailer observation, not current Shopee lower bound |
| Used | **?** | No condition-verified used offer obtained |

The previous mixed Pro/Pro Li listing's Rp5.950.000–Rp6.950.000 cannot be assigned to either individual model without variation mapping. No current market range or completed-sale price is claimed. Late-delivery compensation is not an applied discount.

### Sources and pending work

[MOOER-GE200-PRO-LI-M]: https://device.report/manual/14206389
[MOOER-GE200-PRO-LI-P]: https://www.mooeraudio.com/products/205.html
[MOOER-GE200-PRO-LI-J]: https://mooer.jp/products/mooer-ge200pro
[MOOER-GE200-PRO-LI-N]: https://www.mooeraudio.com/news/29.html
[MOOER-GE200-PRO-LI-D]: https://cn.mooeraudio.com/Downloads_xq/3.html
[MOOER-GE200-PRO-LI-A]: https://apps.apple.com/id/app/mooer-cloud/id6471785934
[MOOER-GE200-PRO-LI-G]: https://play.google.com/store/apps/developer?hl=en&id=MOOER
[MOOER-GE200-PRO-LI-S]: https://shopee.co.id/Mooer-GE200-PROLi-Amp-Modeling-Multi-Effects-Processor-with-Built-In-Rechargeable-Battery-i.96878449.43405138331
[MOOER-GE200-PRO-LI-R]: https://galerimusikindonesia.com/mooer-ge200-pro-li-amp-modeling-and-multi-effects-processor-with-built-in-rechargeable-battery-1974762786

Use the actual manufacturer-manual transcription, not the hosting site's generated Q&A. PDF rendering was unavailable; no visual control-count check is claimed. The original appendix is not a tested current-firmware inventory. [Non-Li finding](MOOER.md#ge200-pro) records the common evidence and conflicts without transferring Li power/weight to Pro.

Next marketplace target: **Hotone Ampero MP-100**, then Ampero II MP-350; preserve missing owned-model research and all scope exclusions. Remaining GE200 gaps: full button count,touch,firmware-qualified category totals,region-specific NAM conversion,used prices and actual stock.
<!-- MOOER-GE200-PRO-LI source ends -->

### GE200 Pro Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and display): **2/5/7 + module-button row**; complete button total ?
- **External expression / toe switch** (Hardware, expression and display): EXP2 TRS; built-in toe switch yes
- **Published dimensions, mm; weight** (Hardware, expression and display): **324×162×58 (L×W×H);1.789kg**
- **Size classification** (Hardware, expression and display): Large under either orientation
- **Display** (Hardware, expression and display): **3.5-inch color LCD; touch ?**
- **Blocks and category choices** (Processing, memory and loading): Same expressly shared Pro-family architecture; FXA/FXB overlap, not unique-effect totals
- **Presets** (Processing, memory and loading): **255=85×3**; split ?
- **IR / NAM / proprietary models** (Processing, memory and loading): Same documented IR/MNRS capacities; family A2 conversion, firmware/region restrictions retained
- **Synth / acoustic simulator** (Processing, memory and loading): Current algorithms ?
- **Audio and control ports** (Ports, power and software): Same expressly documented ports; no mic/phantom or analog aux input
- **Power / battery** (Ports, power and software): **9V/3A center-negative**;**7.4V3000mAh22.2Wh battery**;about5.5h rated,manual charge2h10min off;USB power ?
- **Configuration and recording** (Ports, power and software): Same functions. Old desktop minimums versus current regional updater requirements differ; see finding rather than assume identical installers
- **Practice/live** (Ports, power and software): Same plus customizable ambient LED strip; not an extra screen
- **Used IDR** (Separate IDR evidence): ?
- **Shopee retail/indexed evidence** (Separate IDR evidence): **Rp6.896.000**, seller name Nafiri Music Store; indexed, direct reopen failed
- **Separate local retailer / qualification** (Separate IDR evidence): Older GMI **Rp6.895.000** retained separately; current stock unverified

Sources: [effects/findings/2026-10-14-mooer-ge200-pro-li.md](MOOER.md#ge200-pro-li)<!-- historical-link:mooer-018 -->, [effects/shopee-multifx-4.md](../research-state.json)<!-- historical-link:mooer-019 -->. No legacy file was deleted.

### Preserved fourth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Findings commit** (Immediate model commits): `25261922a20825215da55a8f5a7676f0e2e9d4d4`

[Original shared source](../research-state.json)<!-- historical-link:mooer-020 -->,retained pending complete navigation/provenance audits.

## GE250

<!-- firmware-pitch:MOOER::GE250 begins -->
### Firmware and pitch audit — MOOER GE250

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2019-12-18 (manufacturer public introduction). Official MOOER introduction video publication; first retail shipment day unresolved. [launch 1](https://www.youtube.com/watch?v=Sj0FQaHeWdU) |
| Firmware / latest verification | 2.1.0 (manufacturer heading; device payload unverified) — Located; latest status unverified. Current page labels 2.1.0 as Firmware, dated 2026-11-06, but describes only PC-editor NAM import and names packages MS_For_GE250. Device payload version was not independently checked, so this date is not assigned as a confirmed device release. Earlier explicitly dated firmware 2.0.6 is 2021-11-01. Uniform 2026-11-10 file timestamps are uploads. Native NAM execution unverified. [firmware 1](https://www.mooeraudio.com/companyfile/GE250-Downloads-148.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manual explicitly lists POLYPITCH as a poly pitch shifter, alongside MONOPITCH and DETUNE in FXA/FXB. Poly classification applies to POLYPITCH; no measured chord-tracking quality or latency established. [pitch 1](https://device.report/m/f2e817a2f32a2d87cb78f162519454df25a15ef9e3dfc7cfff7a66ae0cdf5d8b) |
| Pitch / preset recall | 255 patches across 85 banks of three. SAVE selects a destination and stores the edited configuration. Expression and MERGE control are documented; exact held-pedal position recall untested. |
| Pitch / DSP resources | Pitch algorithms are FXA/FXB selections, sharing those slots with other effects. Home display includes total DSP resource load. No isolated POLYPITCH percentage located; example preset load is not per-algorithm cost. |
| Pitch / qualifications | Original manufacturer-authored 2019 manual on mirror; later firmware algorithm changes require separate evidence. No hardware measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Audio — GE250 introduction](https://www.youtube.com/watch?v=Sj0FQaHeWdU) — Published 2019-12-18; public introduction proxy. (Official-channel indexed publication read).
- [GE250 download and update notes](https://www.mooeraudio.com/companyfile/GE250-Downloads-148.html) — 2.1.0 heading dated2026-11-06 describes PC-only NAM import; 2.0.6 firmware dated2021-11-01; downloads use MS_For_GE250 naming. (Manufacturer exact-model page read).
- [GE250 Owner’s Manual — 2019 original](https://device.report/m/f2e817a2f32a2d87cb78f162519454df25a15ef9e3dfc7cfff7a66ae0cdf5d8b) — Printed pp6,15,24–28,37–39: DSP load display, SAVE and FXA/FXB POLYPITCH/MONOPITCH/DETUNE inventory. (Manufacturer-authored extracted English body read on mirror).

<!-- firmware-pitch:MOOER::GE250 ends -->

<!-- model-images:MOOER::GE250 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE250 — powered-on top view**

[![MOOER GE250 — powered-on top view](images/mooer-ge250-top-81a44cff79ca.jpg)](images/mooer-ge250-top-81a44cff79ca.jpg)

[Image source](https://www.gear4music.com/us/en/Guitar-and-Bass/Mooer-GE250-Multi-Effects-Pedal/39O1). Complete original GE250 photographed from near overhead with a slight perspective; illuminated LCD shows the GE250 boot splash and Beta 1.1.2. Historical product photograph, not evidence of the latest firmware. All five footswitches and expression pedal visible.

**MOOER GE250 — rear connections**

[![MOOER GE250 — rear connections](images/mooer-ge250-rear-21948a613481.jpg)](images/mooer-ge250-rear-21948a613481.jpg)

[Image source](https://www.gear4music.com/us/en/Guitar-and-Bass/Mooer-GE250-Multi-Effects-Pedal/39O1). Complete rear panel with readable AUX IN, EXP 2, instrument IN, FX-loop send/return, stereo XLR and ground lift, stereo jack outputs, headphones, MIDI IN/OUT, USB Type-B, power switch and DC 9 V 1 A input. Exact original GE250 chassis.

</details>
<!-- model-images:MOOER::GE250 ends -->


Guitar/bass-capable multi-effects, **large** by the repository's footprint limits. Not GE200, GE200 Pro or GE300. This is a partial record with explicit source and revision disagreements.

| Required field | Evidence-backed specification / unresolved issue |
|---|---|
| Expression | Built-in expression with toe switching; **one external 6.35 mm TRS EXP2** input for a 10–100 kΩ pedal. Do not infer two external inputs from EXP1/EXP2 names: EXP1 is internal. [M7,M8,M42,J] |
| Knobs / footswitches / buttons | **3 / 5 / ?**: OUTPUT master, XLR OUT master and VALUE encoder; bank up/down and A/B/C footswitches. Six editor buttons and a separate RHYTHM button are documented, but complete module-row button count remains unverified. Encoder press, toe and power are separate. [M7] |
| Display | **3.5-inch TFT color display**. Explicit touchscreen specification and pixel resolution remain unverified. [M7,C] |
| Dimensions / weight | **324 ×162 ×60 mm;1.7 kg**; horizontal axis labels require care, but large under either orientation. Cable and raised-pedal clearance are additional. [J] |
| Processing | Original manual explicitly says **10 effect blocks**, with movable order. Regional marketing lists **11 module types**; these are not silently converted into eleven simultaneous arbitrary effects. Exact current DSP exceptions remain unverified. [M16,J] |
| Preset memory | **255 editable locations =85 banks ×3**, with save/copy operations; factory-filled subset unverified. This is not255 factory plus255 additional user. [M16,M18] |
| Acoustic simulation | **Yes: ACOUSTIC 1, ACOUSTIC 2, ACOUSTIC 3**, entries68–70 in the manual's amp list. No general synth engine established by the inspected library; ring modulation and pitch effects alone are not synthesis. [M47] |
| Cabinet IRs | Original appendix contains **32 factory cabs and10 empty import locations33–42**, WAV24-bit/44.1 kHz/up to2048 samples. Later regional comparison says15 user IRs, without a reconciled firmware explanation in this pass; retain the capacity conflict. [M49,J,C] |
| Proprietary amp models | Original amp appendix contains **70 factory choices plus10 empty imported-model positions71–80**. MNRS import is documented separately. Tone Capture learns a response relative to an existing amp model; it is not unrestricted NAM execution. [M47,N] |
| NAM | Native/converted NAM support and supported architecture **not established for GE250** in the inspected model-specific evidence. Newer GE-family NAM announcements must not be copied to this older model without explicit applicability. |
| Power | **9 V DC,1 A,center-negative** supplied adapter specification, not measured draw. Regional page lists no battery operation; USB-powered operation is not established. [J] |
| Configuration | GE250 desktop editor **Windows/macOS** for presets and model/IR management. Windows ASIO driver and Mac driver-free USB audio are documented; exact current installer/firmware builds and minimum OS versions remain unverified. Mobile/Linux full editor not established. [M34,M35,N] |

### GE250 category-choice evidence

The original manufacturer's appendix documents **33 shared FXA/FXB choices**, **24 DS/OD choices**, **70 factory amp choices**, **32 factory cabinets**, and **9 delay choices**. Shared FXA/FXB algorithms are not counted twice as66 unique effects. Empty user import slots are not factory algorithms. Complete noise/EQ/reverb subtotals remain untranscribed. [M40,M41,M43,M47,M49,M51]

The official global page advertises70 amps and180+ effects. The Japanese page retains55-amp/152-effect/28-cab language alongside32-cab and180+ figures. These conflicting generations/inclusion conventions remain visible; no invented definitive grand total is calculated. [G,J]

### Connections, recording and stage functions

One6.35 mm mono instrument input; two6.35 mm mono main outs plus two balanced XLR outs; dedicated3.5 mm stereo AUX IN and headphones; mono6.35 mm FX send/return; one external EXP2; USB-B; **one five-pin MIDI socket configurable as IN or OUT**, not separate physical IN and OUT ports; DC. XLR outputs do not establish a microphone preamp or phantom power. [M8,M36,J]

USB direct recording and reamping with dry/wet routing are documented; internal24-bit/44.1 kHz processing. Exact USB input/output channel count was not numerically established in the inspected primary material and remains unknown. [M34,M35,J]

**70-second looper**, PRE/POST placement,60 drum patterns plus10 metronomes, tuner,CTRL switch assignments,delay/reverb trails and separate global-EQ routing are documented. The Japanese introductory150-second looper sentence contradicts its own70-second feature list and the global description;70 is retained with that conflict disclosed, not silently upgraded to150. [G,J]

Tone Capture and four-cable use involve instrument/line-level connections and the amplifier's FX loop. An amplifier speaker output must not be connected directly to the processor's signal input. [M19]

### GE250 — separate IDR evidence

| Price class | Amount | Exact offer and qualification |
|---|---:|---|
| Retail indexed hardware ask | **Rp7.350.000** | [Vin's Music Store,shop31173885/item24036833309](https://shopee.co.id/-Ready-Stock-mooer-ge250-guitar-amp-modelling-and-multy-effect-pedal-efek-multy-ge-250-mooer-original-i.31173885.24036833309). Ready Stock title retains June delivery text; not current checkout-stock verification |
| Retail historical ask, **sold out / shop holiday** | **Rp4.995.000** | [MICKEYMOUSE,shop19700013/item25182438810](https://shopee.co.id/Efek-Gitar-MOOER-GE250-AMP-Modelling-Multi-Effects-Pedal-Guitar-Elektrik-GE-250-Electric-Stomp-Box-Tone-Capture-Stompbox-32-IR-180-Effects-Midi-Function-i.19700013.25182438810). Cached August delivery text; not an available lower bound |
| Condition-verified used offer | **?** | Not obtained; no percentage-of-new estimate |

Detailed condition,selected variant,accessories,region,warranty,shipping and seller authenticity remain unverified. These asks are not completed-sale evidence or a current used-to-new range.

### GE250 — sources and inspection limitations

[G] [Official global product](https://www.mooeraudio.com/product/GE250-232.html), indexed manufacturer evidence; direct403. [Official Chinese product](https://cn.mooeraudio.com/product/GE250-221.html) independently names five switches,255 memories and70-second looping.
[J] [Official Japanese GE250 page](https://mooer.jp/products/mooerge250), connector/power/body specifications and internally inconsistent promotional counts.
[C] [Official regional GE-family comparison](https://mooer.jp/pages/mooer-ge), later IR-capacity/screen claims; its four-switch shorthand does not override the five physical switches enumerated in the model manual.
[N] [Official regional MNRS and Tone Capture explanation](https://mooer.jp/pages/mooer-mnrs).

Original **MOOER GE250 Owner's Manual V01**, supplementary HTML mirror of the manufacturer's document, not the host's generated FAQ: [M7 controls](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=7); [M8 ports](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=8); [M16 processing/memory](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=16); [M18 saving](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=18); [M19 Tone Capture](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=19); [M34 USB](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=34); [M35 reamp](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=35); [M36 MIDI mode](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=36); [M40 FXA/FXB](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=40); [M41 continued FX](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=41); [M42 toe function](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=42); [M43 drive list](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=43); [M47 amp/import list](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=47); [M49 cabinet slots](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=49); [M51 delays](https://www.manualslib.com/manual/1731405/Mooer-Ge250.html?page=51).

Official Japanese PDFs failed to load or exceeded the retrieval limit; the mirror PDF and official product images also failed. **No successful PDF/photo inspection is claimed.** Numbered manufacturer text and actual appendix entries supplied the evidence. Some manual pages were accessible only as indexed original-manual excerpts. Outstanding: full physical-button count,current complete algorithm inventory,10/11-block and10/15-IR reconciliation,explicit touch/USB-power,current firmware/software and used pricing.

## GE300

<!-- firmware-pitch:MOOER::GE300 begins -->
### Firmware and pitch audit — MOOER GE300

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2019-06-04 (manufacturer worldwide availability press release proxy). Manufacturer press-release reprint explicitly states worldwide dealer availability on June 4; earlier NAMM preview and May introduction are not this retail milestone. Earliest regional shipment remains unresolved. [launch 1](https://dshowmusic.com/mooer-ge300-multi-effects-processor/) |
| Firmware / latest verification | 5.1.4 — Located; latest status unverified. Exact-model firmware changelog explicitly dates 5.1.4, adding converted NAM A2 loading into AMP; A1/A2 use a converter, not proof of native NAM execution. Uniform package timestamps alone are not release evidence. Old product-page 1.1.x downloads are superseded; USB driver 5.70.0 is separate. [firmware 1](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) |
| Firmware / release date | 2026-08-04 (day precision) |
| Firmware / release-to-update duration | 7.17 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Original manual identifies Mono Pitch in FXA and Poly Pitch in FXB, explicitly calling FXB polyphony; also Octave, Detune and a separate three-voice polyphonic synth. Original Poly Pitch range ±12 semitones; firmware 4.0.1 expands Mono Pitch to ±24 and 3.0.1 adds Intelligent Harmony in FXA. [pitch 1](https://device.report/m/e1e304bb205c012e37523202f667e89fd5091c34e7a5e2c2f59934c64f6e5568) [pitch 2](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) [pitch 3](https://www.mooeraudio.com/product/GE300-223.html) |
| Pitch / preset recall | 256 preset slots; SAVE stores edits at the selected destination. EXP1/EXP2 and MERGE control pitch parameters. Exact held-pedal position on preset recall untested. |
| Pitch / DSP resources | Pitch consumes the corresponding FXA/FXB slot shared with other effects. Total preset CPU meter; at 100% the last-enabled module automatically switches off. No isolated pitch percentage located; example screen totals are not algorithm costs. |
| Pitch / qualifications | Manufacturer-authored original manual on mirror, pp7–8,19,28–30,85–89; later firmware changes qualified separately. No hardware quality, latency or DSP measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER GE300 worldwide launch press release — reprint](https://dshowmusic.com/mooer-ge300-multi-effects-processor/) — June 4, 2019 dateline and explicit worldwide availability; earlier preview is separate. (Manufacturer release text read on publisher).
- [GE300 firmware downloads and changelog](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) — Dated 5.1.4 entry, 2026-08-04; NAM conversion; 4.0.1 Mono Pitch range and 3.0.1 Harmony additions. (Exact-model manufacturer page read).
- [GE300 Owner’s Manual — original English](https://device.report/m/e1e304bb205c012e37523202f667e89fd5091c34e7a5e2c2f59934c64f6e5568) — CPU overload behavior; FXA/FXB pitch distinction; synth; SAVE, EXP and MERGE. (Manufacturer-authored extracted body read on mirror).
- [GE300 manufacturer product page](https://www.mooeraudio.com/product/GE300-223.html) — 256 presets; historical 1.1.x packages; separate polyphonic synth. (Manufacturer page read).

<!-- firmware-pitch:MOOER::GE300 ends -->

<!-- model-images:MOOER::GE300 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE300 — powered-on top view**

[![MOOER GE300 — powered-on top view](images/mooer-ge300-top-418064fa6421.jpg)](images/mooer-ge300-top-418064fa6421.jpg)

[Image source](https://www.gear4music.com/us/en/Guitar-and-Bass/Mooer-GE300-Multi-Effects-Pedal/2UHQ). Complete original GE300 from near overhead with slight perspective; illuminated LCD shows 01B UK BOX, with lit footswitch rings and effect buttons. All ten footswitches and expression pedal visible. The displayed whole-preset CPU total is not isolated pitch cost.

**MOOER GE300 — complete rear connections**

[![MOOER GE300 — complete rear connections](images/mooer-ge300-rear-8454fb5226db.jpg)](images/mooer-ge300-rear-8454fb5226db.jpg)

[Image source](https://www.gear4music.com/us/en/Guitar-and-Bass/Mooer-GE300-Multi-Effects-Pedal/2UHQ). Full-width original GE300 rear panel: AUX, EXP2, instrument input and guitar/line switch, stereo send/return, stereo jack outputs, headphones, stereo XLR and ground lift, MIDI IN and OUT/THRU, USB Type-B, power switch and DC input. Some small right-hand legends are low contrast; all connector positions visible.

</details>
<!-- model-images:MOOER::GE300 ends -->


**Checked 2026-10-16; partial exact-model profile.** Original GE300, not GE300 Lite. Original manufacturer manual (2019 document, V1.1.0 screen examples) and current model-specific v5.1.4 notes are kept separate. Guitar multi-effects including polyphonic synth; bass suitability remains unclassified pending explicit exact-model evidence. [G][M][F]

### GE300 — hardware and expression

| Field | Evidence |
|---|---|
| Pitch / saved transposition | **FXB → Poly Pitch, Pitch +2.0, Mix 100** shifts the signal up a whole step with no dry-through. Original manufacturer manual documents FXB polyphony, ±12 pitch range and Mix 100 as entirely wet; SAVE stores the preset. No hardware tracking-quality test. [Focused check](#ge300--portable-polyphonic-transposition-and-price-watch) |
| Dimensions / portable-board fit | Manufacturer manual p96 gives **410 ×201 ×62 mm, 3.0 kg**: a **41.0 ×20.1 cm** body rectangle fits 44.5 ×32 cm before plugs, power and other pedals. [Exact source](#ge300--portable-polyphonic-transposition-and-price-watch) |
| IDR price watch, 2026-11-20 | **Rp9.000.000** indexed Shopee ask, shop 68706004/item 51316128543; original GE300 title. Condition, stock and exact bundle unverified; not a verified used offer or bargain comparison. [Listing qualification](#ge300--portable-polyphonic-transposition-and-price-watch) |
| Built-in expression |One EXP1 pedal; forward toe press switches its assignment on/off. Toe actuation is separate from the ten main footswitches |
| Expression / conditional volume role | [Original VOL andtuner rules](#ge300--conditional-volume-role-and-tuner-source-details): active VOL makes EXP1 a volume pedal while its EXP1 LED isoff. Position/heel/toe0–100;Log/Linear/Exponential curves. Not established global EXP2 assignment orall-output muting. |
| Expression / MERGE activation | [Original pp88–89](#ge300--merge-activation-and-opposite-direction-endpoints): EXP1 MERGE requires its toe switch activated and LED illuminated. Multiple parameters can move in opposite directions between learned heel/toe values; no numeric target ceiling is specified. Distinct from LED-off conditional volume and global EXP2 assignment. |
| External expression |One EXP2 TRS socket; manual supports 10k–100k pedals. The same socket alternatively switches an external compatible amplifier; do not count two simultaneous connections |
| Expression / external toe boundary | Original manual pp89–90: **EXP2 has the same assignment functions asEXP1 butdoes not support its toe-down switch**. TRS cable and10k–100k pedal required;calibration precedes assignment. No tip/ring/wiper pinout orglobal volume scope is specified here. |
| I/O / amplifier-control compatibility | EXP2 instead becomes **EXT CTRL output** witha mono cable;assign CTRL toEXT CTRL andselect latching/momentary for the amp. Maker restricts it to **short-to-sleeve inputs ontraditional dual-channel amps**,warns other inputs can damage both devices,anddoes not guarantee all compatible-looking amps. This is switching output,not analog expression input inparallel,an audio port orMIDI. [Original manual pp89–90][M] |
| Routing / serial-loop A/B replacement | [Original manual pp56–57](#ge300--serial-loop-ab-replacement-and-example-conflicts): Send/Return around AMP let active serial FX LOOP replace internal AMP with the external preamp path; loop Off restores internal AMP. This is routing substitution,not extra model instances or verified arbitrary scene recall. |
| I/O / historical reamp mix fix | [2.0.6 history](#ge300--historical-reamp-and-editor-reliability-scope) reports a wet/dry mix adjustment fix; this is not expression-volume assignment or a new USB channel count. |
| I/O / USB MIDI and driver provenance | Rechecked **2026-11-05**: [exact GE300 manufacturer launch article](#ge300--chinese-manufacturer-usb-midi-and-display-evidence) explicitly supports MIDI overUSB;this feature is documented,whilecurrent message routing andUSB-host behavior remain unverified. [Exact-model download index](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) lists **MOOER_USBAudio5.70.0**,separate fromStudio5.1.4 Win/Mac packages;[Regional driver-list mismatch](#ge300--regional-usb-driver-list-mismatch) remains unresolved; OS/architecture requirements andinstalled versions unverified. |
| Editor / alternate-guide OS lead | A title-matched40-page guide reproduction lists **Windows10+ / macOS10.11+**; revision/current compatibility unverified. Manufacturer-listed PDF returns403. [Provenance and limits](#ge300--alternate-studio-guide-os-requirements-and-provenance). |
| Rotary knobs |**9**: three independent master output knobs (XLR/headphone/jack), SELECT encoder, five parameter knobs |
| Footswitches |**10**: four CTRL, four A–D and bank up/down; assignable LED colors |
| Buttons |**23** separate front buttons: 15 module, six menu (DISPLAY/GLB-EQ/CTRL/SYSTEM/SAVE/EXP), two page arrows. SELECT push and rear power switch are separate |
| Display |**5-inch TFT color GUI**, color corroborated by original rendered panel; Chinese manufacturer launch article additionally specifies **IPS**. Pixel resolution and touch support remain unknown. [Exact source qualification](#ge300--chinese-manufacturer-usb-midi-and-display-evidence). |
| Display / brightness control | [Original manual,printedp84](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019/V1.1.0 example,rechecked2026-11-04: SCREEN uses parameter knob1 toadjust brightness. Illustrated LIGHT20 isnot a documented range ordefault;automatic dimming,touch andcurrent5.1.4 equivalence remain unverified. |
| Body |**410×201×62 mm; 3 kg**, unit dimensions, original specifications; large footprint |
| I/O / input-level setup | [Original input-matching and meter guidance](#ge300--input-matching-and-meter-interpretation): physical Guitar/Line selection plus SYSTEM input trim; yellow target, sustained red warns of clipping. Numerical trim range remains unverified. |
| I/O / global output EQ | Original [manual,p63](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),checked2026-11-03: **separate Headphone,Output andXLR EQ**,each switchable independently ofpresets. Three bands each select **40Hz–16kHz**,gain **−10…+10dB**;low cut Off/1–800Hz,high cut Off/1–20kHz. This is system EQ,not a global expression-volume assignment orproof ofevery-source attenuation. |
| I/O / independent output trim and pan | Same original guide,p65: jack OUTPUT andXLR each have **Level0–100,default100**,attenuation-only trim; **PanL100–Center–R100**,defaultCenter. Headphones are not a third pair inthis output-control chapter. No analog-pedal mapping orcurrent5.1.4 equivalence inferred. |
| I/O / dry and processed output modes | Samep65: each main output pair selects **Dry/Effect,Effect/Dry,Dry/Dry,Effect/Effect(default)**;the first term isleft,the second right. Dry routes instrument input around signal processing;Effect carries processed input. This doesnot establish a powered-off bypass,USB playback routing,orwhether separate global EQ affects Dry. |
| Power |**DC9V,3A,center-negative**, supplied adapter specified. Operating battery and USB-bus-power support unknown; USB data does not establish power capability |

Numbered original panel and rear descriptions (printed pp3–5) were read; PDF page6 was rendered and visually inspected locally. Counts include master knobs, not only parameter knobs. [M]

### GE300 — processing and memory

| Field | Evidence |
|---|---|
| Processing / filter and envelope distinctions | [Original FX shaping limits](#ge300--static-filters-envelope-speed-and-stereo-boundaries):static Q/low-pass/high-pass filters differ from Touch/Auto Wah;Slow Gear Attack100 is fastest. Downstream mono blocks can collapse a stereo FX setting. Current-firmware equivalence untested. |
| Processing blocks |15 category blocks, CPU-limited, movable except input-side SYNTH; two FX categories do not make every category freely duplicable |
| Processing / power-amp count conflict | [Manufacturer Chinese GE300 launch article](https://cn.mooeraudio.com/news/魔耳专业级吉他音色处理器-GE300正式发布！-350.html), rechecked2026-11-03, advertises **11 sampled power amps**. The saved original manual instead lists **ten selectable power-amp voicings plus Off**, as retained below; Off disables modeling and is not an eleventh modeled amp. Preserve the discrepancy rather than silently equate those inventories. These are AMP parameters, not eleven simultaneous power-amp blocks or additions to the108 amp-menu choices. Neither source establishes current5.1.4 contents. |
| Live / global versus preset tempo | [Original TAP setting](#ge300--global-tempo-override-versus-preset-recall): PRESET follows recalled tempo; GLOBAL overrides preset tempo. SELECT or an assigned CTRL tap edits BPM. No global EXP-volume or looper-sync inference. |
| Processing / regional 5.1 effect roles | [MOOER Japan’s V5.1.0 overview](https://mooer.jp/pages/mooer-ge300v510), explicitly current **as of December 2025**, checked **2026-11-05**: FXB **Stereo Rotary** simulates a rotary speaker with stereo output; **Doubling** thickens guitar sound. DELAY **Studio** offers modulation; **Morph Pingpong** combines ping-pong repeats, modulation and saturation. REVERB **Theater** models theatre-like space; **Cathedral** has long decay; **Chorus Reverb** choruses the reverb. These qualify the seven already-counted additions, not new slots, synth engines or measured tracking. Exact parameter ranges and installed/current 5.1.4 equivalence remain unverified. |
| IR / regional DUAL CAB routing | the [regional V5.1.0 overview](https://mooer.jp/pages/mooer-ge300v510) describes two **1024-point IRs**, selectable as separate left/right responses or mixed; using one remains possible. Its “two per slot” wording is not a verified doubling of the separately documented 50-file library or proof of two independent CAB blocks. Exact pan/mix controls and current firmware equivalence remain unverified. Checked **2026-11-05**; no import or device operation. |
| Controls / V5.1.0 editing and recall | [MOOER Japan’s exact-model V5.1.0 overview](https://mooer.jp/pages/mooer-ge300v510), as of December2025, checked2026-11-05: chain-view parameters are directly edited with knobs1–5 and page buttons; changing presets without saving loses edits. Selecting VOL lets its displayed parameter follow the built-in volume pedal. This is visual feedback, not touch support or global EXP2 assignment. |
| Controls / V5.1.0 CTRL and patch level | Same regional source: Preset/Global CTRL modes; Preset CTRL supports latching/momentary, LED colors and toggling up to seven modules together. This corroborates that target limit beyond the original manual, not seven scenes or extra DSP slots. In Preset Display, pressing SELECT accesses the upper-left Patch Level. Numeric range, output coverage and current5.1.4 equivalence remain unverified. |
| Preset memory |256 editable total memories; current factory-filled/user-reserved split unknown |
| Memory / historical export addressing | [Original Studio file-name rules](#ge300--historical-preset-filenames-and-export-collisions): `.mo` address names determine placement; duplicate serial numbers export only the last preset. Current Studio5.1 equivalence unverified. |
| Memory / explicit save and cancel | [Original manual,printedp85](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),checked2026-11-04: SAVE opens naming/destination;knobs1–5 edit characters,SELECT press advances characters androtation changes slot. A second SAVE confirms;DISPLAY cancels. This is explicit preset storage,not autosave,global backup orproof ofunsaved parameter/pedal recall. Current5.1.4 equivalence untested. |
| Processing / revision-qualified stereo delay | Manufacturer firmware history,checked2026-11-03: **V4.0.1 upgrades all then-existing Delay effects to stereo**. V5.1.0 later adds Studio andMorph PingPong;the historical blanket statement alone doesnot establish those later algorithms' channel behavior. Stereo processing doesnot establish trails,spillover orstereo routing through every subsequent block. [F] |
| Preset level / current-history boundary | **V5.1.0 adds Patch Level adjustment**. Its numeric range,output coverage andpreset recall behavior are not specified inthis release note;it doesnot prove a global analog expression-volume assignment. The same revision adds **long-press SELECT deletion ofloaded MNRS/IR files ondevice**;dependent-preset handling andundo behavior remain unknown. No device operation performed. [F] |
| Synth / acoustic |Three-voice polyphonic synth without special pickup; AMP106–108 explicitly acoustic simulators. Tone Capture instrument matching is separate |

**15 category blocks**, each with a dedicated button: SYNTH,COMP,WAH,FXA,DS/OD,AMP,CAB,NS,TONE CAP,EQ,FXB,FX LOOP,DELAY,REVERB,VOL. These are not 15 freely duplicable slots; CPU load can limit combinations. Blocks and output/send/return tap positions are movable, but SYNTH has a fixed input-side position with parallel voice routing; later notes prohibit RETURN before SYNTH. Stereo and higher-quality reverb consume more CPU. [M][F]

| Category | Original manual choices / qualification |
|---|---|
| SYNTH |One three-voice polyphonic engine, each voice has waveform,pitch,filter,envelope/arpeggiator; independent parallel voices, ordinary instrument input, no special pickup required |
| COMP |**10 original choices:** S-Comp,Red Comp,Yellow Comp,Blue Comp,Boost Comp,L-Studio Comp,Deluxe Comp,3-Band Comp,Limit,Blood Comp. One COMP category block,not ten simultaneous compressors. Original manualp23;current5.1.4 inventory unverified. |
| WAH |**10 original choices:** Cry Wah,535 Wah,846 Wah,847 Wah,Mae Wah,Custom Wah,Auto Wah,Touch Wah,Talk Wah Ah,Talk Wah Oh. Original manualp25;current5.1.4 inventory unverified. |
| FXA / FXB |40 numbered shared-list rows: 1–35 available in both with mono FXA/poly FXB pitch distinction; 36–40 drive/boost FXA-only. Not 40 in each |
| DS/OD |31 original models |
| AMP |108 original models; entries106–108 explicitly **Acoustic simulator1/2/3**, not merely acoustic amplifiers |
| CAB |43 original factory models; microphone modeling is a cabinet parameter, not a physical mic input |
| NS |3 original gates/reducers |
| TONE CAP |GUIT instrument EQ matching,AMP&STOMP capture,IR cabinet capture; proprietary capture separate from NAM |
| EQ |8 models; original Mooer B is described as guitar and its stated six bands conflict with five printed frequency values; not proof of bass compatibility |
| DELAY / REVERB |14 /11 original models;[complete25-name inventory and creative roles](#ge300--complete-original-delay-and-reverb-inventory). Later additions and current-firmware retention remain separately qualified. |
| FX LOOP / VOL |Routing and volume categories, not extra independent algorithm inventories |

### GE300 — remaining original tables, checked 2026-11-03

Read complete printed pp32–39,52 of the [previously saved original manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). All108 AMP and43 CAB names and the NS/EQ rows are retained in research-state.json;this completes those original named tables,not the current installed firmware census. No new download,visual inspection ordevice test.

| Field | Original-revision evidence / qualification |
|---|---|
| Category choices / AMP | **108 numbered choices =105 amplifier entries +three Acoustic1/2/3 simulators**. Those three are inside108,not additional. Original/Distinct modes and10 selectable power-amp voicings plusOff are parameters,not another set of amp models;Off bypasses power-amp modeling. A Bassman-derived guitar-amp name doesnot establish exact-model bass suitability. |
| Category choices / CAB | **43 stock choices**,separate fromoriginal20 userIR locations44–63. **21 microphone types**,withtwo virtual microphones andindependent type/center/distance plusblend. Microphone combinations are not additional cabinets orphysical microphone inputs. Original512/1024/2048-point selection is superseded by the separately recorded2.0.6 change;currentNAM/dualIR limits remain separate. |
| Category choices / NS | **Noise Killer;Intel Reducer;Noise Gate**. Three original selections,not the laterFXA Noise Reducer counted asecondtime inNS. Manual’s Attack/Release descriptions reverse the usual opening/closing terminology;preserve that documentation ambiguity ratherthan silently correcting timing behavior. |
| Category choices / EQ | **3-BandEQ;MooerG;MooerHM;MooerB;MooerG-6;MooerG-10;CustomEQ;StudioEQPro**. Eight original entries. The existingMooerB six-band/five-frequency conflict andguitar wording remain unresolved. |
| Processing / cabinet naming conflict | CAB39 is named **MrSmith112** butits reference says **PRSArchon212**. This is a source conflict,not evidence of asecondcab model;do not silently correct the name orborrow another model’s specifications. |

The old **317 total types /164 effects /108 amps /43 cabinets** are historical manufacturer counts, not a verified current v5.1.4 inventory. Subsequent releases add harmony,vibe,drives,FX and ambience models; a complete reconciled current per-category count remains unknown. [M][G][F]

### GE300 — original compressor and wah census

Checked **2026-11-03** in the already-saved [original manufacturer manual,printedpp23–27](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). The two named ten-choice lists above now replace count-only summaries;they do not establish current5.1.4 installed contents orfreely duplicable blocks.

Auto Wah uses an **LFO-driven sweep**;Touch Wah uses a **dynamic envelope**. Talk Wah Ah/Oh are two vocal-formant algorithms,not microphone inputs orproof of a vocoder. Ordinary wah Position **0–100** means heel-to-toe sweep;manual assignment targets WAH→Position. This is a wah parameter range,not a global volume endpoint specification;the separate EXP2 no-toe restriction remains. No local download,installation ordevice operation.

### GE300 — revision delta audit, checked 2026-11-03

Read the saved original manual’s complete named tables on printed pp23,25,28,31,58,60; expanded names are retained in the root ledger. [Current exact-model firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) is a change log, not a complete installed-library list. No firmware/editor/manual was newly downloaded or operated.

| Field | Revision-qualified finding |
|---|---|
| Category choices / original FXA versus FXB | **40 FXA selections,35 FXB selections** in the original table. Rows1–34 share names;row35 is **Mono Pitch for FXA / Poly Pitch for FXB**;rows36–40 are FXA-only drives/boosts. Thus40 numbered rows do not prove40 unique algorithms shared by both blocks. Repeated drive/boost names also occur inDS/OD. |
| Processing / complete original FX names | [Full FXA/FXB named menu](#ge300--complete-original-fxa-and-fxb-named-inventory), retaining block-specific and firmware qualifications. |
| Category choices / later additions | V3.0.1: **Intelligent Harmony→FXA;60s Vibe→FXB**. V4.0.1: **four DS/OD models;Noise Reducer→FXA;Auto Pan/Stereo Enhancer→FXB**. V5.1.0: **Stereo Rotary/Doubling→FXB;Studio/Morph PingPong→DELAY;Theater/Cathedral/Chorus Reverb→REVERB**. These are additions documented for GE300,not borrowed from Lite. |
| Processing / provisional arithmetic | Assuming every original selection and documented addition remains: **FXA42,FXB40,DS/OD35,DELAY16,REVERB14**. These are derived retention-dependent totals,not certified installed5.1.4 counts. Do not add sharedFXA/FXB choices together as unique algorithms. COMP10/WAH10 original tables remain revision-qualified. |
| Looper / trails | V1.2.0 documents patch-change and effect-off tails for **seven delays** (Digital,Analog,Dynamic,Real,Tape,Mod,PingPong) and **seven reverbs** (Room,Hall,Plate,Fl-Reverb,Swell-Reverb,Spring,Mod). No duration or blanket all-model guarantee;later added models need their own evidence. Latency fix language is not a measured zero-gap result. |



**256 preset memories**, save destination selectable and editable; exact current factory-filled subset and separately reserved user count unknown. Factory and user counts must not be added to256. CTRL assignments may be global or per preset; original sub-patches toggle module groups, with v5.1.0 adding parameter changes. Exact sub-patch count and seamless switching remain unverified; model-specific V1.2.0 tail support is qualified in the revision audit above. [M][F]

### GE300 — IR, NAM and software

Original **20 user IR slots** became **50**, with **80 MNRS slots** documented in v4.0.1. v5.1.0 supports two simultaneous1024-point IRs in DUAL CAB. Original2048-point support and the specification table's literal2018 typo are retained as a source conflict. WAV24bit44.1kHz is listed originally; later32-bit import fix exists, but full current import conversion/rate rules remain unresolved. [M][F]

**NAM A1/A2 through conversion**, AMP module only, v5.1.4 (2026-08-04); not native NAM execution. Converter fidelity, architecture subvariants and current concurrent model limits remain unknown. MOOER .GNR/.GIR imports and onboard Tone Capture are proprietary paths, not interchangeable format claims. [F]

**MOOER Studio editor for Windows and macOS**: parameter editing,preset/IR transfer,backup and updates. Current exact OS minimums unknown; old product lists Win7/8/10 and macOS10.10–10.15, not a current support promise. Windows USB ASIO driver is separate from the editor; original Mac USB audio is plug-and-play. Mobile editing remains unknown. No software was installed. [M][G][F]

### GE300 — complete ports and live features

**I/O:** 6.35mm mono instrument input with guitar/line selection; 3.5mm stereo AUX; two6.35mm L/R outputs; two balanced XLR outputs with ground lift; 6.35mm stereo headphones; stereo FX loop with two send and two return TS jacks; EXP2 TRS expression/amp-control; five-pin DIN MIDI IN and OUT/THRU; USB-B; DC input and power switch. XLR sockets are outputs: no physical microphone input or phantom supply documented in the complete rear inventory. [M]

**USB audio2-in/2-out,24bit44.1kHz**, selectable dry/effected recording,monitor mix and reamp. The Chinese manufacturer launch article explicitly documents MIDI transmission over USB; current routing, host capability and driver/message details remain unverified. [Exact source qualification](#ge300--chinese-manufacturer-usb-midi-and-display-evidence). Output tap routing supports simultaneous PA cab simulation and an amplifier path without cab; four-cable rigs and stereo external processing are documented. [M][G]

**30-minute stereo looper**, overdub,undo/redo,reverse,half-speed/one-shot and saved loop import/export/backup. [Regional30-second summary conflict](#ge300--regional-cabinet-and-looper-copy-conflicts) is not a verified alternative mode. Tuner and tap tempo; built-in drum/rhythm support unknown. Original manual has two footswitch modes; **V2.0.6 FS mode3** uses A–D plusCTRL1–4 for eight preset choices,then pressing the current preset enters eight-CTRL mode;Bank± returns to preset selection. These are reused physical switches,not eight extra switches orscenes. [Firmware history][F]. Programmable controls do not establish a specific scene ceiling. [M][F]

### GE300 — historical Studio file-transfer boundaries

Checked **2026-11-03**,manufacturer-authored [MOOER Studio for GE300 Software User Guide](https://v4.cecdn.yun300.cn/fsite_1804040320/MOOER_STUDIO_FOR_GE300_EN.pdf),printedpp7–9;exact GE300 title,manufacturer imprint andmatching EN_V01_2020.04.28 reproduction. This predates redesigned5.1 software;current equivalence unverified. Remote text only,no download orfile operation.

| Field | Historical documented scope |
|---|---|
| IR / source-file acceptance | WAV at **44.1/48/88.2/96kHz**,**8/16/24/32bit**. This expands the earlier historical24bit44.1kHz-only description;processing length andcurrent conversion rules remain separately qualified. |
| Looper / audio import and replacement | Same WAV rates/depths;file **shorter than30minutes**. Import/export require STOP;other operations unavailable during transfer. Existing loop data is **replaced after confirmation**,not appended asanother track. Empty loops cannot export. This doesnot establish power-cycle retention. |
| Memory / capture and preset transfer | Guide states **Tone Capture is included in preset files**;single-import collisions offer Replace/Save as,pack collisions Replace/Skip/Cancel. This is proprietary Tone Capture,not NAM/IR asset embedding. Single preset import requires Save;packs store automatically. GE300 presets are documented asnot shareable withother MOOER devices inthis guide;not a verified current-format rule. |

### GE300 — separate IDR evidence

| Price class | Amount | Exact offer and qualification |
|---|---:|---|
| Retail indexed hardware ask |**Rp11.928.000** |[Vin's Music Store,shop31173885/item29362925028](https://shopee.co.id/-Ready-Stock-mooer-ge300-amp-modelling-synth-multy-efek-multy-effect-mooer-Original-ge-300-i.31173885.29362925028), checked2026-10-16; title/indexed price only. Direct retrieval failed; Ready Stock title and old delivery text do not prove current inventory |
| Non-Shopee retail pre-order; cache conflict | **Rp12.674.069 search / Rp11.928.535 direct snapshot** | [Melodia exact GE300, SKU GE300](https://www.melodiamusik.com/product/mooer-ge-300/), checked **2026-11-03**. Search says crawled last week; direct page says 1.6 years ago. Both label **Pre Order**. Neither is live-stock proof. Crossed Rp14.910.670 is not validated savings. Condition, selected bundle, warranty/import region, lead time, voucher, shipping/tax and checkout total unknown. Store contact is Jakarta Selatan, not verified dispatch location. Seller’s 4kg field is not manufacturer unit mass; bass-category placement does not establish bass suitability. |
| Condition-unverified Shopee hardware ask | **Rp9,000,000** | [Sadean Sae,shop68706004/item51316128543](https://shopee.co.id/MOOER-GE300-Amp-modelling-Synth-Multi-Effects-i.68706004.51316128543), **Kota Bogor**, checked **2026-11-05**. Exact original GE300 title and amount exposed by today-crawled search result; direct retrieval returned cache miss. No explicit new/used condition, selected variant, working-state confirmation, adapter/accessory bundle, warranty/import region or live stock established. Relative next-day delivery and up-toRp10,000 late-arrival voucher are not current checkout evidence or an immediate discount. Shipping/tax and delivered total unknown. Separate from Vin’s,GE300 Lite and the earlier category-only leads; not a completed sale or a verified used-price floor. |
| Condition-verified used hardware |**?** |No qualified used offer obtained; no inferred discount |

Selected condition/variant,bundle,region,warranty,voucher,shipping and live stock remain unverified. This is not a live retail range or completed-sale evidence.

### GE300 — historical total and capture compatibility

Checked2026-11-03. [Manufacturer Chinese exact-model page](https://cn.mooeraudio.com/product/27.html) explicitly lists COMP10,WAH10,DS/OD31,NS3,EQ8,peripheral effects75,DELAY14,REVERB11 plus tuner/volume beneath its164-effects claim. The numerical categories sum to**162**;adding tuner andvolume produces**164**. Peripheral75 equals the original40FXA+35FXB **category selections**,not75 deduplicated shared algorithms. This explains the arithmetic without certifying a current installed census. Likewise108amps+43cabs+164effects=315,so the older317 headline remains unreconciled;do not silently invent two missing models.

[Exact GE300 firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) separately documents:

- **V1.2.0 rejects Tone Capture files created inV1.1.0 andclears those captures**;V1.1.1 captures are accepted. A saved backup doesnot itself make incompatible captures loadable.
- V2.0.6 changes cabinet microphone models andcan alter older preset tone;the maker advises checking/adjusting presets. With50loaded sample files,the maker gives approximate26-second boot time,not a universal timing guarantee.
- V5.1.0 resets factory settings;backup withthe previous MOOER Studio version is prescribed. Later NAM conversion support doesnot establish backward-compatible preset/capture interchange.

No update,software orfile conversion was run. Old data-loss notices remain historical version-specific evidence,not a claim that every update clears all files.

**Shopee recheck2026-11-03:** exact Vin’s Music Store31173885/29362925028 search snapshot now reports KotaDepok andRp11,928,000,crawledfive days earlier. Direct reopening stillfails(cachemiss). ReadyStock title,relative delivery andabsence ofa Habis marker are not live-stock proof;condition/variant/bundle/warranty/checkout remain unknown. This supplements the original October16 ask ratherthan replacing its date.

### GE300 — control-mode labels and parameter recall

Checked2026-11-03 in the [manufacturer exact-model firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html),not an installed-device test. V2.0.6 explicitly defines FS mode3 as described above. V3.0.1 adds **six-character custom CTRL names** andextends AMP/CAB names to31characters,with scrolling beyond18. These are main-UI names;GE300 is not established as an individual footswitch-screen model.

The B2.0.0/V2.0.6 entries describe **PARA PREF**:Default resets parameters when changing a model inside its block;Maintain preserves parameter values for the replacement model. Default is the factory setting. This is model-change behavior,not a guarantee that values retain the same meaning across models,nor global expression assignment orpreset-change recall. V4.0.1 separately expands Mono Pitch from±12 to±24semitones andinstructs users toreadjust its settings. Installed/current-preset state remains unknown. No download,update,editor launch ordevice operation.

### GE300 — sources and remaining checks

[G] [Official GE300 product](https://www.mooeraudio.com/product/GE300-223.html).
[M] [Manufacturer GE300 manual,original PDF mirrored by RockBoard](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf): printed pp1–5 hardware/power,16–17 blocks,18–22 synth,23–60 categories,66–67 USB,85 saving,86–90 expression,92 looper,95–96 specifications. Identity/revision checked against original GE300 cover and diagrams; mirror-generated FAQs are not used.
[F] [Official exact-model downloads and firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html): model-specific current capabilities override old promotional capacities. Research read documentation only, without installing firmware/editor/dependencies.

Remaining: complete current algorithms,factory/user memory split,pixels/touch,explicit battery/USB operation,current IR source formats,NAM subvariant/quality limits,current USB-MIDI message/driver routing andhost capability,drums/scenes,qualified used and live-stock IDR evidence. No whole-model verification claim.

### GE300 — synth topology and expression revision limits, 2026-10-28

Complete printed pp19–22,86–88 read from the previously saved [original GE300 manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). No new download, visual inspection or device operation; original revision, not a recertification of every5.1.4 parameter.

| Field | Evidence / qualification |
|---|---|
| Synth / per-voice controls | Three independent parallel voices each offer **five waveforms** (sine,sawtooth,triangle,square,pulse),pitch−24.0…+24.0 semitones,Attack/Level0–100. Attack100 is fastest. Filter Off/LP/HP/BP/Peak;Static/Touch/LFO control,static cutoff60Hz–10kHz,resonance0–100. These settings do not add separate block instances. |
| Synth / filter modulation distinction | Rechecked **2026-11-04**,original printedp20: **Touch** follows instrument dynamics with Sensitivity0–100; **LFO** sweeps automatically with Rate0–100 or tempo divisions. The Rate scale is not documented asHz. Static cutoff,Touch sensitivity andLFO rate are different mode-dependent controls;envelope filtering alone doesnot establish note tracking orinput polyphony. |
| Synth / arpeggiator | Each voice has Pattern0–100 and speed0.2–20Hz or tempo divisions. Pattern parameter range is not an independently verified count of101 unique active patterns; Off appears in the illustrated screen. Rechecked2026-11-04:p20 lists arpeggiator tempo divisions from¼ through1/32,including dotted/triplet variants;filter LFO additionally lists1/1 and½. The two speed menus are not interchangeable. |
| Routing / synth master | Dry Thru Level0–100 runs parallel to the whole synth. Input feeds each voice directly;SYNTH stays first for tracking,while Effect out port to0–13 routes its output later in the chain. This is not permission to move synth tracking behind other processing or a complete dual-rig architecture. |
| Expression / original scope | FUNCTION assigns one parameter within the preset;EXP1 toe switch optionally toggles its block. MERGE learns reversible heel/toe endpoints for multiple parameters across blocks. This does not establish global volume assignment or headphone/bypass/tail/looper attenuation. Built-in treadle excludes GE300 from the no-treadle shortlist. |

[Exact-model firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) reopened2026-10-28 still lists5.1.4;3.0.1 notes a volume-expression Linear/Exponential fix,which does not prove assignment scope. [Shopee item31173885/29362925028](https://shopee.co.id/-Ready-Stock-mooer-ge300-amp-modelling-synth-multy-efek-multy-effect-mooer-Original-ge-300-i.31173885.29362925028) returned cache miss;olderRp11.928.000 remains historical with condition,stock,bundle and voucher unresolved.

Offer recheck2026-11-03: fresh search exposes a **five-day-old indexed snapshot** of the same Vin’s Music Store item31173885/29362925028 at **Rp11.928.000**,KotaDepok. Direct opening still returns cache miss. “Ready Stock,” relative delivery and recent-activity snippets are not current stock authentication;condition,selected variation,bundle,warranty,shipping andcheckout remain unknown. No qualified used offer established.

### GE300 — looper shortcut conflict and separate loop levels

Checked **2026-11-03** in the previously saved [original manufacturer manual,printedpp4,11,92](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),matching originalGE300 title/panel,not Lite orcurrent installed firmware. No new download orvisual/hardware test.

| Field | Original-revision evidence / qualification |
|---|---|
| Looper / shortcut conflict | Panel textp4 says **A+B=TUNER,B+C=LOOPER**;looper chapterp92 instead says **C+D enters/exits LOOPER**. These are conflicting instructions,not proof both combinations work oranother physical switch bank. Later3.0.1 press-versus-hold access option doesnot identify which pair resolves this conflict. |
| Footswitch / configurable access | Both CTRL instructions andlooper chapter explicitly support assigning **LOOPER enter/exit toone CTRL switch**. This documents an independently configurable access route without settling the default pair. GLOBAL/PRESET assignment scope isselected inCTRL;not a global EXP-volume lock. |
| Looper / separate levels and playback | Knob1 **REC VOL** changes loop-recording input;knob2 **PLAY VOL** changes loop playback. A records/dubs,B plays,C once,D stops/hold-clears;CTRL1undo/redo,2reverse,3half-speed,4exit. Half-speed lowers pitch one octave. These are looper-mode reuse ofexisting switches,not extra hardware orproof expression attenuates recorded playback. Numeric level ranges andpower-loss retention are not established bythis passage. |

The [current exact-model downloads index](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) separately lists **MS_For_GE3005.1.4 Win/Mac** and **MOOER_USBAudio5.70.0 Setup**. Editor/firmware bundle labeling andUSB-driver version are distinct;neither certifies OS/architecture minima orinstalled versions. Its uniformAugust4,2026 file timestamps arenot proven release dates for every older package. Nothing downloaded orinstalled. Current category census,NAM subvariant limits,current USB-MIDI message/driver routing andhost capability,qualified stock andother retainedunknowns remain open.


### GE300 — USB monitor routing, electrical limits and overload behavior

Checked **2026-11-03** in complete printedpp6–7,66–67,95–96 ofthe previously saved [original GE300 manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). Original2019/V1.1.0 examples;current5.1.4 equivalence not assumed. No download,software launch ordevice test.

| Field | Original-revision evidence / qualification |
|---|---|
| Processing / overload response | Home-screen explanation says **at100% CPU,the last module enabled is automatically turned off**. The15category buttons therefore do not guarantee every desired combination remains active. No current-firmware threshold ormeasured performance inferred. |
| USB / recording sources | NORMAL mode independently selects **DIRECT (dry input) orEFFECT (DSP)** for left/right recording channels. REC VOL controls recording send;PLAY VOL controls computer playback;Direct/Playback mixes playback with local DSP monitoring. These are two recording channels,not additional physical inputs orproof of global EXP attenuation. |
| USB / reamp routing | RE-AMP routes computer playback throughDSP andback tothecomputer;PLAY VOL sets thecomputer send into processing,REC VOL theprocessed return. The illustrated128-sample buffer,5.40ms input and4.49ms output latency are a configuration example,not guaranteed round-trip latency. |
| I/O / input limits | Instrument input impedance **1MΩ Guitar /10kΩ Line**,maximum+12dBu. Return **1MΩ,+12dBu**. AUX **100kΩ,+12dBu**. These are published electrical ratings,not measurementsof aunit orEXP resistance. |
| I/O / output limits | Quarter-inch mains **470Ω,+12dBu**;XLR **300Ω,+18dBu**;Send **100Ω,+12dBu**. Dedicated stereo phones table lists **16Ω,+12dBu** under Impedance/Maximum Output Level;it doesnot explicitly call16Ω a minimum headphone load orprovide amplifier wattage. |
| I/O / conversion ratings | [Exact-model manufacturer product table](https://www.mooeraudio.com/product/GE300-223.html), checked **2026-11-06**, revision unstated: A/D **24-bit,44.1kHz**; A/D and D/A each list **114dB dynamic range** and **20Hz–20kHz,+0/−1dB** frequency response. These are published conversion ratings,not measured end-to-end noise,latency ortracking quality. D/A bit depth is not separately stated in that row. |
| I/O / AUX source conflict | Rear descriptionp6 calls3.5mm AUX **stereo**;specificationp95 instead callsit **mono**. Existing stereo description retains its source,butthis internal conflict remains unresolved. Do not infer a summed orsingle-channel implementation from either alone. |

The [current manufacturer product table](https://www.mooeraudio.com/product/GE300-223.html), rechecked2026-11-06, also explicitly calls AUX stereo,corroborating the rear-description side ofthe preserved mono/stereo conflict. It lists USB2.0 **2-in/2-out,24-bit/44.1kHz**;these are audio channels,not physical input counts orUSB-MIDI host support. It corroborates the listed main/XLR/send/phone ratings;its historical software/library copy isnot current firmware certification. Global orpreset expression assignment,output attenuation,current USB-MIDI message/driver routing andhost capability,drums,factory occupancy,current source-file import rules andqualified live hardware stock remain separate open questions.

### GE300 — Chinese manufacturer USB MIDI and display evidence

Checked **2026-11-03**, [MOOER exact GE300 launch article](https://cn.mooeraudio.com/news/%E9%AD%94%E8%80%B3%E4%B8%93%E4%B8%9A%E7%BA%A7%E5%90%89%E4%BB%96%E9%9F%B3%E8%89%B2%E5%A4%84%E7%90%86%E5%99%A8-GE300%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83%EF%BC%81-350.html). Undated readable launch text; not a current5.1.4 feature census or device test.

| Field | Manufacturer evidence / qualification |
|---|---|
| I/O / USB MIDI | Article explicitly permits **MIDI command transmission over USB**, alongside physical MIDI ports. It separately describes incomingCC functional control,PC preset selection,outgoing preset changes andMIDI-clock input/output. This resolves the earlier undocumented USB-MIDI status for this published revision;USB-host capability andevery current message/driver remain unverified. |
| Display / panel technology | Explicit **5-inch IPS** screen,complementing the original manual’s colorTFT description. Pixel resolution,touch support andseparate footswitch LCDs remain unverified;IPS doesnot imply touch. |
| Synth / arpeggiator count basis | Article advertises **50 selected arpeggiators**. The manual’s Pattern0–100 range remains separate;neither is certified as101 unique patterns orcurrent installed content. Five waveforms andthree independent polyphonic voices are corroborated. |
| I/O / output wording conflict | Article calls the quarter-inch outputs **stereoTRS**;original manual/specification says two unbalancedmono jacks. Preserve the source conflict;do not infer balanced operation fromTRS wording. |

No download,software launch,MIDI messages orhardware operation. Earlier unknowns remain dated history;current verification gaps are narrowed only as specified above.

### GE300 — creative-effects capability check, 2026-11-03

Original 2019 manufacturer manual (V1.1.0 screen examples), pp19–22,28–30,34; exact-model firmware notes through 5.1.4 (2026-08-04). Checked original manufacturer text; no device test. [Source 1](https://www.mooeraudio.com/product/GE300-223.html) · [Source 2](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf) · [Source 3](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html)

| Field | Exact-model creative capability / qualification |
|---|---|
| Synth / acoustic | Dedicated three-layer polyphonic SYNTH with independent waveform, pitch, filter and arpeggiator per voice; ordinary instrument input, no divided pickup required. Three layers do not imply a three-note ceiling. |
| Pitch / category choices | Mono Pitch in FXA versus Poly Pitch in FXB. Intelligent Harmony added to FXA in 3.0.1; Chinese manufacturer notes explicitly require single-note playing and a tuned guitar. 4.0.1 expands Mono Pitch from ±12 to ±24 semitones; do not extend this change to Poly Pitch by assumption. |
| Synth / acoustic instrument tones | Acoustic1/2/3 are dedicated acoustic simulators in AMP entries106–108. GUITAR Tone Capture matches instrument EQ/tonal characteristics, a separate process from synthesis. |
| Special processing | Stutter choppy filter, Lofi sample/bit reduction, Ring Mod, Slow Gear and per-synth-voice arpeggiators. Original FXA/FXB alternatives are not unlimited duplicate blocks. Original manual p30: Detune±100cents; Lofi1500–44100Hz/1–16bit effect controls, not converter specifications. |
| Architecture / firmware limitations | SYNTH tracking remains first, with its output routed later and dry mixed separately. FXA/FXB and AMP choices occupy their own blocks. NAM A2 conversion in5.1.4, AMP only; English heading2026-08-04 versusChinese2026-07-22,first-release date unresolved; it supplies neither synthesis nor arbitrary effects. Original GE300 only, not Lite; installed firmware and real tracking/latency untested. |

[Four-category comparison](../CREATIVE-EFFECTS.md). Ownership not inferred.

### GE300 — complete original MIDI address map and control boundaries

Checked **2026-11-03** against the previously saved [manufacturer original manual,printedpp68–77](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019 document withV1.1.0 menu examples. Complete RX table checked:256 unique patch entries,no gaps orformula mismatches. This is historical documentation,not a current5.1.4 device test. No local download orMIDI messages sent.

| Field | Original-revision evidence / qualification |
|---|---|
| MIDI / complete receive mapping | **1A–32D:bank0,PC0–127;33A–64D:bank1,PC0–127**. Boundary32D=0/127,33A=1/0;64D=1/127. BANK SELECT is**CC0,value0–1**. Incoming PC mappings are customizable;this is the documented default table,not immutable addressing orproof all256 slots are factory-filled. No additional CC32 requirement inferred. |
| MIDI / block controls | Fixed **CC10–24**,respectively:SYNTH,COMP,WAH,FXA,OD/DS,AMP,CAB,NS,TONE CAP,EQ,FXB,FX LOOP,DELAY,REVERB,VOL On/Off. Each row prints **0–127**,without defining a universal high/low threshold ortrigger rule. Do not substitute another processor’s64/127 convention. |
| MIDI / loop and utility controls | **CC25** Looper enter/exit;**26** Tuner enter/exit;**30** Tap Tempo;**50–57** REC/DUB,PLAY,ONCE,STOP,CLEAR,UNDO/REDO,REVERSE,half-speed respectively. Allprint0–127;per-command edge/release semantics are unspecified here. These messages control the existing looper,not extra loops. |
| MIDI / expression and CTRL | **CC58** EXP1 On/Off;**60/61** EXP1/EXP2 pedal;**70–77** CTRL1–4 thenCTRLA–D. Values0–127 are MIDI data,not dB,pedal resistance orglobal-volume endpoint proof. No dedicated direct master-volume target appears inthis table;configurable expression/CTRL targets remain separate. |
| MIDI / routing and clock | Output port selects **MIDI OUT** transmission or **MIDI THRU** forwarding fromDIN input. Receive-clock synchronizes preset tempo;send-clock follows tap tempo. Incoming/outgoing PC maps are separately editable. Clock support doesnot establish looper beat synchronization;the separate manufacturer USB-MIDI statement doesnot prove every DIN mapping applies unchanged overUSB. |

### GE300 — Chinese release-history harmony limit and regional differences

Checked **2026-11-03** in the [manufacturer Chinese exact-model release history](https://cn.mooeraudio.com/companyfile/GE300-%E4%B8%8B%E8%BD%BD%E4%B8%AD%E5%BF%83-31.html),compared with the [English history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html). No device orsoftware test.

| Field | Revision-qualified evidence / unresolved difference |
|---|---|
| Pitch / Intelligent Harmony single-note restriction | Chinese **V3.0.1** explicitly limits FXA Harmony to **single-note playing**,with guitar tuning toavoid incorrect harmonies. It recommends FXA after gain effects forclearer harmony. This resolves the earlier note-handling unknown;Poly Pitch andthe separate three-layer synth retain their own polyphony evidence. |
| Firmware / regional introduction and date labels | Chinese history places parameter-memory Sub-Patch,DUAL CAB andthe redesigned UI under **V5.0.8,2025-08-29**;English history lists corresponding features under **V5.1.0,2025-10-15**. Chinese **V5.1.4** heading says **2026-07-22**,English says **2026-08-04**;Chinese package metadata also saysAugust4. Preserve these labels;regional-build equivalence,copy errors andone universal first-release date are not established. |
| Live / Chinese5.0.8 utility fixes | That entry expands tuner reference to **430–450Hz** andlists fixes forSub-Patch parameter memory,footswitch-mode retention afterpower-off,USB audio volume,backup/restore andIR-import crashes. This is release-note evidence,not proof every corresponding English build implements identical fixes orall pedal endpoints mute. |

Installed firmware,exact Sub-Patch count,switching continuity,current factory fill andqualified Shopee stock remain unresolved. No local download,update,import ordevice operation.

### GE300 — original Detune and Lofi parameter ranges

Checked **2026-11-03** in the [manufacturer’s original 2019 manual, printed p30](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf), reproduced original PDF with V1.1.0 screen examples. **Detune spans −100…+100 cents**; **Lofi Sample spans1500–44100Hz and Bit spans1–16bit**. These are FXA/FXB effect parameters, not the device’s recording/converter specification or independent extra blocks.

The same historical table gives Mono/Poly Pitch **−12…+12 semitones**; the later4.0.1 Mono Pitch expansion to±24 remains separately documented above and is not transferred to Poly Pitch. Numeric pitch ranges do not establish tracking quality or chord support for Detune/Lofi. Current installed values remain untested.

### GE300 — data-clearing revisions and beta sample-slot label conflict

Checked **2026-11-04**, [manufacturer exact GE300 firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html);release-specific text,not installed-device testing.

- **V3.0.1** explicitly says the update clears **all user data** andrequires advance backup. **V4.0.1** repeats that scope andnames theBackup function. **V2.0.6** says it resets all data. These extend the already retained V1.2.0 capture incompatibility andV5.1.0 factory-reset notices;they do not prove every later update clears data. Preserving a backup doesnot establish cross-version compatibility of every capture orpreset.
- The **B2.0.0 beta** addition labels50 locations **“Cab (.GNR)”**;the **V2.0.6** addition instead labels50 **AMP (.GNR)** sample locations,andits editor notes separately add **.GIR cabinet files**. Preserve the beta label conflict rather than treating.GNR as an interchangeable cabinet-IR format oradding both labels into100 slots. Later4.0.1 capacities remain separately documented as80MNRS/50IR.

The currently exposed index still heads with5.1.4,not proof ofinstalled firmware. Source-file conversion rules,current category census,factory occupancy,drums/scene limits andqualified stock remain open. No backup,reset,update,download orfile conversion performed.

### GE300 — additional exact-item discovery leads, not qualified offers

Checked **2026-11-04**, [Shopee Indonesia category snapshot](https://shopee.co.id/search?keyword=jual+mooer+300), **two-month cache**. Clicking its cards exposed item identities;direct pages failed both with the observed display-model query andwithout it. No current-stock orselected-variant confirmation.

| Lead only | Indexed amount / location | Unresolved selection andseller evidence |
|---|---|---|
| [Mooer GE300 hardware title,shop158144224/item28129284656](https://shopee.co.id/Mooer-GE-300-Amp-Modelling-Synth-Multi-Effect-i.158144224.28129284656) |Rp10,923,710;Surabaya |Card title says GE300 amp/synth/multi-effect;display_model_id218300599883 is not inspected variant contents. Seller name,condition,selected hardware/bundle andstock unknown. |
| [Original GE300 title,shop108313506/item27973845605](https://shopee.co.id/Mooer-ge300-amp-modelling-synth-multy-efek-multy-effect-mooer-Original-ge-300-i.108313506.27973845605) |Rp11,928,000;Depok |Separate fromVin’s shop31173885;display_model_id252491157360 doesnot establish equivalent selected package. Seller name,condition,variant andstock unknown. |

For both,working state,adapter/accessories,warranty/import region,voucher eligibility,shipping/tax andcheckout total remain unresolved. Category location isnot independently verified dispatch origin. These leads do not form acondition-qualified new/used range orsupersede Vin’s existing ask. The separate Vin’s item again returned cache miss;its six-day indexed snapshot repeatsRp11,928,000 rather than proving availability. No seller contacted orpurchase made.

### GE300 — guitar Tone Capture requires source and target sampling

Checked **2026-11-04**, [original manufacturer manual,printedpp41–43](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019/V1.1.0 examples;manufacturer-authored mirrored PDF,not generated FAQs. Current5.1.4 equivalence untested.

**GUIT mode** compares **TARGET**,the guitar whose tone is wanted,with **SOURCE**,the guitar used to play the resulting model. The target must have some form ofpickup. The documented procedure samples the two instruments separately throughINPUT andasks for comparable playing across their range. This is instrument-tone matching using the maker’s proprietary non-linear IR method,not a free-standing piano/organ synthesis engine orproof ofacoustic-body IR file compatibility. The three dedicated Acoustic simulator choices remain separate.

The guide says the capture is automatically stored as **USER**,thenrenamed withSAVE confirmation;this local capture step is not acomplete rig/global backup orproof ofall dependencies beingembedded inexports. EQ/output adjustment follows capture. Manufacturer recreation claims do not establish measured fidelity orconvert astandard-pickup capture into divided-pickup synthesis.

The bass-support search produced no qualifying exact-model primary statement;retain **unclassified**,notNo. A bass EQ control,amp-derived name orretailer category doesnot change instrument membership. Current source-format/conversion andlive-offer gaps remain open. No capture,save,connection,download ordevice operation performed.

### GE300 — grouped CTRL targets versus Sub-Patch states

Checked **2026-11-04**, [original manufacturer manual,printedpp9–11](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019 document. The illustrated mode screens includeV1.0.0;this is not aclaim every example usesV1.1.0 ormatchescurrent5.1.4.

- **ON/OFF** assigns a CTRL switch to toggle **at most seven effect blocks together**. This is an assignment target limit,notseven simultaneous DSP blocks orseven stored scenes. The page separately lists **SUB-PATCH** as loop-switcher-style recall ofblock on/off states;it doesnot establish parameter recall inthis original version. Do not transfer the seven-target limit toSub-Patch without its own evidence.
- CTRL switch type can be **Latching orMomentary**,with LED color selectable. PRESET/GLOBAL selects theassignment’s scope;this doesnot create global expression-volume control. Original Mode1 offers four direct CTRL switches;Mode2 offers eight byreusingA–D,withpreset selection reached throughBank±. These are control positions,not additional switches orproof ofeight independent Sub-Patch memories.
- Later English **5.1.0** adds Sub-Patch parameter changes alongside block-toggle states;the separately retained Chinese5.0.8 labeling remains unresolved. Current state count,switching continuity andparameter coverage need exact current documentation.

No switch assignment orhardware test performed. Existing preset count,tail restrictions andindependent queues remain unchanged.

### GE300 — regional cabinet and looper copy conflicts

Checked **2026-11-04** against the [MOOER Japan exact GE300 product listing](https://mooer.jp/products/mooerge300), JAN4562459884502; no firmware revision or page-update date supplied. Regional product copy is not an independently verified current installed inventory.

| Field | Published conflict / retained baseline |
|---|---|
| Categories / regional CAB conflict | Opening and main-feature prose list **43** cabinets; a later feature list instead says **48**. The original manual census remains43. Do not infer five newly added cabinets or transfer this unversioned48 into the current5.1.4 inventory. The page also retains20user IR locations, distinct from later versioned50-slot evidence. |
| Looper / regional duration conflict | Overview and detailed looper paragraph specify **30 minutes**; a later summary instead says **30 seconds**. The original manual’s30-minute stereo looper remains the documented baseline; no separate30-second mode is established by that sentence. |
| Power / regional battery notation | The battery-operation field contains a **dash**, alongside9V center-negative adapter wording. This is recorded as regional notation, not an explicit no-battery statement or evidence about USB bus power. |

These source conflicts do not change processing counts, instrument membership or ownership. Current library, factory fill, NAM architecture subvariants, numeric display specifications and condition/stock-qualified Shopee hardware remain unresolved. No local download or device operation.

### GE300 — conditional volume role and tuner source details

Checked **2026-11-04** against the [original manufacturer manual mirrored byRockBoard](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),printed **62,91**,2019 document withV1.1.0 screen examples. Current5.1.4 equivalence remains unverified.

The movable **VOL** block has **Position,Min andMax each0–100**,with **Logarithmic,Linear orExponential** response. WithVOL active,the built-in **EXP1 doubles asvolume whenits EXP1 LED isoff**. Therefore an unlit EXP1 indicator alone doesnot establish that pedal movement hasno volume effect. This conditional built-in role is separate from FUNCTION/MERGE target selection;the text doesnot establish a universal external EXP2 volume lock,held-position recall orcoverage ofphones,USB,AUX,downstream tails andrecorded loops. Numeric0 is a parameter endpoint,not independently verified silence across every route.

Tuner **MUTE** provides silent tuning; **BYPASS** retains sound. The guide permits A+B access orassignment toone CTRL switch. It doesnot establish which precise paths bypass processing,analog powered-off passthrough,orvolume-pedal operation during tuner bypass. No device control,connection ordownload performed.

### GE300 — effects-loop mixing and contradictory routing note

Checked **2026-11-05**, [original manufacturer manual,2019,printed15,53](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf);exact GE300 identity andrevision retained. Original text,not device testing orcurrent5.1.4 certification.

| Field | Evidence / qualification |
|---|---|
| I/O / loop mixing | Send/Return levels each **−60…+6dB**;Parallel Dry/Wet **0–100**. Fully wet follows theexternal loop;fully dry bypasses it. Output mode **Mono/Stereo/Auto**;Auto selects stereo wheneither right Send orReturn isconnected. Send/Return positions save per preset. These are loop controls,not global expression-volume assignment orproof ofall-output mute. |
| Routing / contradictory loop order | Printed53 says **Return before Send**;printed15’s four-cable example instead places **Send before AMP andReturn after CAB**. Preserve the internal contradiction;neither establishes a universal current ordering rule. The Send Level explanation also incorrectly describes low-frequency tone,whileits parameter name anddB range identify alevel control. No hardware resolution inferred. |


### GE300 — regional USB-driver list mismatch

Checked **2026-11-05**, exact original GE300 manufacturer downloads, not Lite. The [Chinese page](https://cn.mooeraudio.com/companyfile/GE300-%E4%B8%8B%E8%BD%BD%E4%B8%AD%E5%BF%83-31.html) was readable as indexed original text; direct reopening failed. Its file list names **MOOER_UsbAudio_V5.58.0**, while its recording-driver guidance names **MOOER_USBAudio_V5.70.0_Setup**. The [English exact-model page](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) separately lists **5.70.0**.

This is a regional page/content mismatch, not evidence that either archive was inspected, that5.58.0 is required for a particular firmware, or that5.70.0 is the newest compatible release. The Chinese guidance distinguishes the USB audio driver from recording software: audio recording still requires a separate recording application. It does not establish a new editor function or driver support for every OS/architecture.

Preserve the older Win7/8/10 and macOS10.10–10.15 listing as historical qualification; no current OS certification follows. Exact package contents,checksums,installed versions andregional-build equivalence remain unverified. No file downloaded,driver installed ordevice operated.

### GE300 — global tempo override versus preset recall

Checked **2026-11-05**, [original manufacturer manual, printed p83](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019 document with V1.1.0 screen example; current5.1.4 equivalence remains unverified. Original GE300,not Lite.

SYSTEM’s **TAP** setting chooses **PRESET**,where the recalled preset decides tap tempo,or **GLOBAL**,where master tap tempo overrides individual preset tempos. On the home screen,press SELECT to highlight BPM and rotate it to edit; alternatively assign a CTRL footswitch to Tap Tempo. This is an assignable action,not a separate dedicated tap switch.

The illustrated **120.0 BPM is an example**,not a documented default or range. This passage does not establish power-cycle retention,priority against received MIDI clock,seamless tempo transitions,automatic looper retiming oruniversal synchronization of every effect. Individual synth/filter/delay sync modes retain their own qualifications.

Global tempo scope does not make EXP2 assignment global or establish all-source volume coverage. Existing preset-memory,library androuting contradictions remain intact. No settings changed,firmware downloaded orhardware operated.

### GE300 — input matching and meter interpretation

Checked **2026-11-05** in the [original manufacturer manual, printedp64](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),2019 document withV1.1.0 screen examples. Original GE300,not Lite;current5.1.4 equivalence untested.

The manual first selects the physical **Guitar/Line input setting** for the connected source,then uses **SYSTEM→Input,knob1** to boost or attenuate input level while playing at performance intensity. Its target is the **yellow meter region**;green-only is described as too low andcontinual red as too high,with possible internal clipping. This is the manufacturer’s gain-staging guidance,not a measured clipping threshold orrecommendation to normalize different instruments to identical knob values.

The screen’s **0dB is an example**;the passage doesnot publish the adjustment endpoints or establish whether trim acts before/after conversion. It is input gain,not preset Patch Level,output trim or expression-volume assignment. No source was connected ordevice setting changed.

### GE300 — volume-curve fix and sample-dependent startup scope

Checked **2026-11-05** in the [manufacturer original-GE300 release history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html),not GE300 Lite.

- **3.0.1** reports fixing Linear/Exponential volume-expression modes. The original manual’s curve options therefore need this later behavior qualification;the note doesnot identify every affected earlier build orquantify the fault. It doesnot establish external global volume assignment,endpoints oroutput coverage.
- **2.0.6** warns that boot time grows with loaded sample files,giving **approximately26seconds with50loaded files**. This is a historical conditional estimate,not measured current5.1.4 startup time,a limit of50total presets,orproof oflinear scaling tolarger later libraries.
- The same entry says changed **CAB microphone models may alter older presets’ tone** andmay require adjustment. The B2.0.0 text describes relatively greater bass andless treble afterthe microphone-model correction. Neither guarantees identical sound across revisions orimplies a new cabinet algorithm.

Keep the separate reset/backup,80MNRS/50IR capacity andregional release-label qualifications. Current installed firmware remains unknown;no update,calibration,download ordevice operation. Targeted Shopee used/Melodia searches yielded no new qualified offer;the existing dated asks remain unchanged.

### GE300 — historical reamp and editor reliability scope

Checked **2026-11-05** in the [original GE300 manufacturer release history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html). The **2.0.6 entry**, under its **“Bug Fixes in B2.0.0”** heading, reports repairing an unadjustable REAMP wet/dry mix, silent sample files and repeated expression recalibration after factory reset. Preserve that heading ambiguity rather than assign a precise first-fixed beta build.

Its separate editor notes report fixes for loading 32-bit IR files and renaming TONE CAPTURE files. These are historical reliability corrections, not expanded IR length, new capture architecture, complete backup guarantees or current OS certification. Calibration concerns pedal travel; it does not establish global assignment, minimum/maximum volume or headphone/tail coverage. Current installed behavior remains untested.

### GE300 — historical preset filenames and export collisions

Checked **2026-11-05**, manufacturer-authored **MOOER Studio for GE300 Software User Guide**, printedp7, [English reproduction](https://manuals.plus/m/a11d8dafe0e17eb234277900110a0139de3eb3611a2de0b3343e721fb78068f4_optim.pdf). Exact GE300 title andmatching18-page structure corroborate the retained **EN_V01_2020.04.28** guide; this is not the redesigned Studio5.1 manual.

Exports use **`.mo`** files. The guide requires **`00A-NAME.mo`** addressing syntax;its example renames **`01A-US Deluxe.mo` to`11A-US Deluxe.mo`** tochange preset placement from01A to11A. This is file-address interpretation,not a drag-reorder guarantee,extra storage orproof a rename edits the device immediately.

Its separate warning says that when serial preset files have thesame number in their names, **only the last preset is exported**. Do not interpret a successful batch export as proof every selected entry survives an address collision. The text doesnot specify a checksum,sorting rule,recovery process orwhether modern Studio behaves identically. Existing capture embedding,pack auto-store andsingle-import Save qualifications remain intact. No files renamed,imported,exported ordownloaded;device untouched.

### GE300 — serial-loop A/B replacement and example conflicts

Checked **2026-11-05**, [manufacturer original2019 GE300 manual,printed pp55–57](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). Current5.1.4 equivalence remains untested.

The A/B example places Send and Return around **AMP** in serial mode. **FX LOOP On bypasses the internal AMP and substitutes the connected external preamp path; Off restores the internal AMP and bypasses that external path.** A CTRL switch operates FX LOOP. This documents a routing alternative,not simultaneous dual-amp processing,extra blocks orgeneral scene recall. Its Return−3dB is an example,not universal gain matching.

The preceding stereo-reverb example’s prose specifies **Parallel/Stereo**, with the external reverb fully wet and internal Dry/Wet setting its blend. Its illustrated fields instead say **Series/Mono**. Keep that internal conflict; do not present the screen as an independently verified parallel setup. The separate Return-before-Send versus four-cable-order contradiction remains unresolved.

Existing output-tap,CAB andreturn-level restrictions still apply. No hardware connection,setting change,download oraudio measurement. Factory occupancy,qualified offers andremaining firmware/format gaps remain open.

### GE300 — static filters, envelope speed and stereo boundaries

<a id="ge300--static-filters-envelope-speed-and-stereo-boundaries"></a>

Checked **2026-11-05**, [manufacturer original2019 manual, printed pp26–30](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). Exact original GE300; current5.1.4 equivalence untested.

- FXA/FXB **Low pass filter,High pass filter andQ filter** are static processing; Q filter is described as a notch/half-cocked-wah sound. They do not establish tracking synthesis. Separately, **Touch Wah** follows input dynamics, while **Auto Wah** uses an LFO with triangular,sine,stepped orrandom waveforms.
- **Slow Gear Attack0–100** controls swell time, with **100 fastest**; Touch Wah Attack uses the same stated direction. Neither value is milliseconds orproof ofanalog expression-volume assignment.
- FX **Output Mode** selects mono/stereo; the manual warns that subsequent mono modules make stereo FX sound mono. This is routing dependence,not note polyphony ormeasured channel separation.
- The Phaser Sweep description calls its range “six-octave or twelve-octave,” although the model names say **6 Stage/12 Stage Analog Phaser**. Preserve that wording conflict;do not convert stage counts into a verified frequency span.

No device operation ornew local download. Current library,qualified stock andthe other saved verification gaps remain open.

### GE300 — complete original delay and reverb inventory

Checked **2026-11-05**, [manufacturer original2019 manual,printed58–61](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf),V1.1.0 screen examples. Original table text,not current installed-library certification.

| Category | Complete original names |
|---|---|
| DELAY —14 | Digital; Analog; Dynamic; Real; Tape; Mod; Reverse; Dual Delay; Multi Tap Delay; Ping Pong; Vintage Delay; Galaxy Delay; Fuzz Delay; Crystal Delay |
| REVERB —11 | Room; Hall; Plate; Filter-Reverb; Fl-Reverb; Reverse-Reverb; Swell-Reverb; Spring; Mod; Shimmer; Dist-Reverb |

Dual Delay has two internal delays;Multi Tap Delay four. These are not extra selectable blocks. Vintage Delay reduces repeat fidelity;Galaxy swells/modulates repeats;Fuzz Delay distorts repeats;Crystal combines harmonization/modulation. Reverse-Reverb reverses ambience;Swell-Reverb fades it in;Filter-Reverb applies filtering. None establishes input-tracking synthesis.

Delay Time **20–2000ms**;reverb Pre Delay **0–200ms**. Both Mix controls span **0–100,dry to wet-only**. Listed stereo output modes cost more CPU;reverb High quality also increases CPU use. Internal wet/dry mix is not global expression assignment orcross-preset spillover. Keep later Studio/Morph Pingpong andTheater/Cathedral/Chorus Reverb additions separate;no current retention guarantee.

### GE300 — complete original FXA and FXB named inventory

Checked **2026-11-05**, [manufacturer-authored original manual on distributor mirror](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf), printed28;2019 document,V1.1.0 examples. Original GE300 only.

| Rows | Blocks | Complete original names |
|---|---|---|
| 1–12 | Both | 3-Band EQ; 5-BAND EQ; Studio EQ; Slow Gear; Octave; Phaser; Step Phaser; Fat Phaser; 6 Stage Analog Phaser; 12 Stage Analog Phaser; Dual Phaser; Modern Phaser |
| 13–24 | Both | Flanger; Jet-Flanger; Flanger Pro; Triple Flanger; Modern Flanger; Tremolo; Optical Tremolo; 60s Tremolo; Stutter; Vibrato; Rotary; Modern Rotary |
| 25–34 | Both | Ana-Chorus; 70’s Chorus; Tri-Chorus; Ring Mod; Delay; Detune; Lofi; Low pass filter; High pass filter; Q filter |
| 35 | FXA / FXB respectively | Mono Pitch / Poly Pitch |
| 36–40 | FXA only | 808 OD; Tube Drive; BB Drive; Pure Boost; Flex Boost |

The40 numbered rows yield **40 FXA selections and35 FXB selections**, not40 shared types orsimultaneous instances. Row35 changes by block. Later documented additions remain separately version-qualified; current5.1.4 retention is unverified. EQ,filter,rotary andSlow Gear processing do not establish additional tracking synthesizers. Existing stereo-collapse andnote-handling qualifications remain.

### GE300 — MERGE activation and opposite-direction endpoints

Checked **2026-11-06**, original2019 manufacturer manual withV1.1.0 screen examples, [printed88–89](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf). MERGE learns heel/toe parameter values across effect blocks. Its five-parameter drive example raises Gain15→60 andMid23→60 while lowering Bass75→35,Treble60→25 andOutput50→35. These are displayed parameter values,not dB or a maximum of five targets. The text allows as many parameters as desired without specifying a numeric ceiling.

For **EXP1**, the manual expressly requires activating the toe switch and illuminating its LED. EXP2 supports the same assignment functions but lacks that toe-switch function. Preserve this alongside the separate **LED-off conditional VOL role**; neither state alone proves universal bypass or silence. Current5.1.4 equivalence,global EXP2 assignment,recall andall-source attenuation remain unverified. No calibration,assignment ordevice operation performed.

### GE300 — alternate Studio guide OS requirements and provenance

Checked **2026-11-06**. The [manufacturer GE300 download page](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) links **MS_For_GE300_Software_User_Guide_EN.pdf**, advertised36.4MB, to [this exact resource](https://omo-oss-file110.thefastfile.com/portal-saas/new2022113010221252588/cms/file/ms_for_ge300_software_user_guide_en.pdf). Retrieval returned **HTTP403**; its revision and contents were not verified. The shared2026-08-04 catalogue timestamp does not date the guide itself.

An [original-document reproduction with matching title](https://www.scribd.com/document/989905922/MS-FOR-GE300-Software-User-Guide-EN),40pages with printed1–37, identifies MOOER Studio for **GE300**. Original printedp2 lists **Windows10 or higher / macOS10.11 or higher**. This differs from the retained2020 guide’s Windows7+/macOS10.10+ requirements. No explicit firmware version or byte-for-byte match to the manufacturer file was established; neither the uploader’s summary nor another site’s October2025 dating is adopted. Treat these as revision-unverified guide requirements, not a certified current5.1.4 OS/CPU matrix. Historical requirements remain intact. No editor,driver orfirmware installed orrun;no hardware test.

### GE300 — portable polyphonic transposition and price watch

Checked **2026-11-20**, original GE300 only. The [manufacturer-authored original manual, distributed by RockBoard/Warwick](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_Manual_EN.pdf), printed pp28–30, assigns **Poly Pitch to FXB** and explicitly distinguishes its polyphonic operation from FXA Mono Pitch. The table supplies a **−12.0 to +12.0** pitch range and defines **Mix 100** as entirely wet. Therefore the fixed whole-step recipe is **FXB → Poly Pitch → Pitch +2.0, Mix 100**, then save the song preset. Printed p85: press SAVE, choose the location/name and press SAVE again. This establishes the controls, not measured chord-tracking quality or latency.

Printed p96 (PDF index98) gives **410 ×201 ×62 mm and 3.0 kg**. The **41.0 ×20.1 cm** bare body fits the 44.5 ×32 cm board; cable, power and other-pedal clearance remain additional. This footprint comes from the exact-model manufacturer manual, not a retailer. The [official firmware history](https://www.mooeraudio.com/companyfile/GE300-Downloads-145.html) expands **Mono Pitch** to ±24 in 4.0.1; that change is not transferred to Poly Pitch. The manual is a manufacturer-authored distributor copy because the official manual-download endpoint returned 403.

**Price watch, not a bargain claim:** [Shopee shop 68706004/item 51316128543](https://shopee.co.id/MOOER-GE300-Amp-modelling-Synth-Multi-Effects-i.68706004.51316128543), indexed **Rp9.000.000**, checked 2026-11-20. The title identifies original GE300. Condition, current stock, selected variant, bundle, warranty, shipping and checkout price remain unverified. No used/new discount or completed sale is established; retain as a capability-qualified watchlist model.

## GE300 Lite

<!-- firmware-pitch:MOOER::GE300 Lite begins -->
### Firmware and pitch audit — MOOER GE300 Lite

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2020-06-24 (manufacturer launch demo publication). Official MOOER launch demo publication; earlier NAMM 2020 prototype preview and exact first retail shipment are separate. [launch 1](https://www.youtube.com/watch?v=poqp8IAj3pM) |
| Firmware / latest verification | 5.0.3 — Located; latest status unverified. Exact-model firmware changelog dates 5.0.3 and adds converted NAM A2 loading into AMP. A1/A2 require conversion, not demonstrated native NAM execution. All package timestamps match the page upload; dated changelog is release evidence. USB driver 5.70.0 is separate. 5.0.2 notes expand Mono Pitch to ±24 semitones and explicitly exclude Sub-Patch parameter memory due to hardware limits. [firmware 1](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html) |
| Firmware / release date | 2026-08-04 (day precision) |
| Firmware / release-to-update duration | 6.11 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. German manufacturer manual explicitly identifies Poly Pitch in FXB as polyphonic, alongside Mono Pitch in FXA, Octave and Detune. Original pitch table gives ±12 semitones; later 5.0.2 notes expand Mono Pitch to ±24. Full GE300 synth claims are not transferred to Lite. [pitch 1](https://manuals.plus/m/e1fd5f10e6a6e64b427b8dae634bcacfbb3fd651f583feb371f110eb274a2032) [pitch 2](https://v4.cecdn.yun300.cn/fsite_1804040320%2FGE300%20LITE_Manual_EN_.pdf) [pitch 3](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html) |
| Pitch / preset recall | 255 slots across 85 banks of three; effect type, values, order, expression and CTRL assignments are stored. SAVE selects destination and confirms. Two external expression ports and MERGE; exact held-pedal recall untested. Sub-Patch memory unsupported per current firmware notes. |
| Pitch / DSP resources | Pitch occupies its FXA/FXB selection among other effects. Home screen shows total preset CPU; no isolated pitch percentage located. Trail reserves DSP even with delay/reverb off. Full GE300 automatic-overload behavior is not assumed for Lite. |
| Pitch / qualifications | English manual effect inventory is incomplete in retrieved text; German manufacturer-authored manual supplies explicit polyphony. No hardware measurement. Direct English-PDF fetch failed with HTTP 403 and distributor mirror returned HTTP 404; cached extracted manual bodies were read. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Audio — GE300 LITE Official Demo](https://www.youtube.com/watch?v=poqp8IAj3pM) — Published 2020-06-24; public launch proxy, not earliest NAMM preview. (Official-channel indexed publication read).
- [GE300 Lite firmware downloads and release notes](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html) — 5.0.3 dated 2026-08-04; conversion; Mono Pitch range; no Sub-Patch memory. (Exact-model manufacturer page read).
- [GE300 Lite English owner’s manual](https://v4.cecdn.yun300.cn/fsite_1804040320%2FGE300%20LITE_Manual_EN_.pdf) — Printed pp10–15,24,50,84: CPU display, 255 slots, stored settings, SAVE, expression, pitch range and Trail DSP reservation. (Manufacturer-hosted cached PDF text read; direct fetch HTTP 403).
- [GE300 Lite German manufacturer manual — V01](https://manuals.plus/m/e1fd5f10e6a6e64b427b8dae634bcacfbb3fd651f583feb371f110eb274a2032) — Printed pp26–30: Mono Pitch FXA and Poly Pitch FXB, explicit polyphonic description; separate from stereo-output discussion. (Manufacturer-authored extracted text on mirror read).

<!-- firmware-pitch:MOOER::GE300 Lite ends -->

<!-- model-images:MOOER::GE300 Lite begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE300 Lite — powered-on top view**

[![MOOER GE300 Lite — powered-on top view](images/mooer-ge300-lite-top-21805482800b.jpg)](images/mooer-ge300-lite-top-21805482800b.jpg)

[Image source](https://www.gear4music.com/Guitar-and-Bass/Mooer-GE300-LITE-Multi-Effects-Pedal/8E2A). Complete GE300 Lite from near overhead with slight perspective; illuminated LCD shows 21B Outer Space, with lit effect buttons and footswitch rings. All eight footswitches visible; compact Lite chassis with no built-in expression pedal.

**MOOER GE300 Lite — rear connections**

[![MOOER GE300 Lite — rear connections](images/mooer-ge300-lite-rear-518f914b3b8e.jpg)](images/mooer-ge300-lite-rear-518f914b3b8e.jpg)

[Image source](https://www.gear4music.com/Guitar-and-Bass/Mooer-GE300-LITE-Multi-Effects-Pedal/8E2A). Full rear panel with readable AUX IN, instrument input and guitar/line switch, EXP1/EXP2, send/return, stereo jack outputs, headphones, stereo XLR and ground lift, shared MIDI IN/OUT, USB Type-B, power switch and DC 9 V 2 A input. Exact GE300 Lite chassis.

</details>
<!-- model-images:MOOER::GE300 Lite ends -->


Guitar multi-effects; checked2026-10-18,partial. Separate model fromGE300; no sibling specifications adopted. [Own product page](https://www.mooeraudio.com/product/GE300Lite-239.html). Bass/vocal suitability remains unclassified.

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Expression | Two external expression inputs,shared with AMP CTRL. ManualWAH instructions include software **Toeswitch** on/off control;Manual specifies **TRS expression pedals,10–100kΩ**,heel/toe calibration and**Merge** for multiple parameters/endpoints/directions;pinout andtoe-switch hardware compatibility remainunverified. Built-in treadle notestablished. |
| K/F/B | **9 text-derived rotaries**: SELECT, five parameter knobs, three independent master controls for XLR/phones/quarter-inch. **Eight footswitches**: bankup/down, CTRL1–3, A/B/C. Eight named non-effect-block buttons plus effect-block keys; full button count and panel-image corroboration pending. |
| Display | Own manual: **5-inch,854×480 color LCD**;touch unverified. |
| Processing / categories | **13 blocks;108 amp models,164 effects,43 factory cabinets**. Manual category headlines: **COMP10;WAH10;FXA40;FXB35;DS/OD31;NS3;EQ8;REVERB11**. Manual routing paragraph says **12 blocks** versus13 elsewhere;reconciliation,delay census andsimultaneous DSP ceiling unverified;shared FXA/B choices mustnot be summed asunique algorithms. These are **V01 counts**,not a currentlibrary census;newer additions below. |
| Memory | Manual: **85 banks×3=255 preset slots**,superseding product-page **255 banks** wording. Manual specifies **162 factory presets**:banks1–27 cab-on forFRFR/headphones;28–54 cab-off forpower amps. Factory presets arewithin255 slots,not additional. |
| Synth / acoustic | Own V02 manual,printedp57: **Acoustic1/2/3 are dedicated simulators in AMP106–108**. Own V01p50 documents Mono Pitch/Poly Pitch and Detune;note handling beyond names remains unverified. GUITAR Tone Capture is separate tonal matching; original GE300 synth engine is not transferred. [Revision-qualified details](#ge300-lite--own-manual-acoustic-and-pitch-evidence). |
| Dimensions / mass | Manual: **287×208×64mm;2.1kg**,axes unstated;not GE300 measurements. |
| I/O | Guitar/line input,stereo-mini AUX,two1/4-inch outputs,1/4-inch stereo phones,two balancedXLR withgroundlift,EXP1/2,MIDI IN/OUT-configurable port,USB-B,DC. Manual rear-panel text specifies **one mono1/4-inch SEND and RETURN pair**. Product overview calls itstereo;manual specification table also callsSEND stereo. Conflicting wording retained;no second pair inferred. |
| Power | Manual requires **9VDC2A,center-negative** supply;capacity requirement,not measured draw. Battery/USBpower,barrel dimensions unverified. |
| Editor / platforms | Mac/Windows editing,preset transfer,IR loading,firmware updates andUSB audio documented;Manual: USB **24-bit44.1kHz**;Windows ASIO driver required,Mac needs noextra driver. Normal/Re-Amp modes andper-side dry/processed sends documented. CurrentOS/channel limits unverified. |
| IR / NAM / capture | **V01 manual:20 userIR slots;V5.0.2 notes:50 slots withdual third-party IR loading**,independent/blendedL/R. Third-party IR≤2048samples inoldmanual;Tone Capture AMP/GUITAR/CAB modes. [Own downloads](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html): **V5.0.3,2026-08-04**,NAM A1/A2 load throughconverter intoAMP only;not evidence ofnativeNAM execution. |
| Looper / practical | **30-second stereo looper**,storable sessions;adjustable tuner. Manual: loop continues throughpreset changes andautomatically survivespower-off;undo/redo,reverse,half-speed,once andstop/clear documented. Half-speed lowers pitch oneoctave;no doubled recording capacity inferred. Drums/scenes unverified; historical conditional trails documented below. |
| IDR price | Noqualified exactShopeehardwareoffer fromGE300Lite/GE300 Lite queries. Used/new,seller/item,condition,stock,bundle,warranty/voucher unknown. |

### GE300 Lite — later library and memory qualifications

[Own firmware notes](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html),checked2026-10-18;no installed-version confirmation.

| Field | Revision-qualified evidence / limit |
|---|---|
| Processing / later library | **V3.0.1** adds Intelligent Harmony toFXA and60sVibe toFXB. **V5.0.2** lists four drives,Noise Reducer inFXA,four FXB additions,two delays andthree reverbs;all delays upgraded tostereo. Original category totals remain historical;current unique census unverified. |
| IR / MNRS capacity | **V5.0.2:80 AMP MNRS slots,50 CAB IR slots**,dual third-party IR loading. **V2.0.2** fixes CAB at2048points andremoves POINT selection,qualifying theolder manual’sadjustable setting. |
| Memory / Sub-Patch | **V5.0.2 explicitly doesnot support Sub-Patch parameter memory**,citing hardware limits;PATCH LEVEL added. Notes requirebackup becauseupdate erases userdata. |
| Live / version limits | V5.0.2 expands tuner to**430–450Hz** andMonoPitch to**±24semitones**;older presets mayneed adjustment. V2.0.2 FS-mode text namesA–D/CTRL1–4 plusBankcontrols,unlikeLite manual;do notinfer extrafoot hardware fromthis conflicting wording. |

| Field | Revision-qualified evidence / limit |
|---|---|
| Live / conditional trails | Own V01 manual,p78: seven delay and seven reverb types support trails. Same eligible type and Trail On required across patches; destination preset governs. Enabled trails move effects to chain end, permit only VOL/CAB afterward and consume DSP even when effects are off. Not universal gapless switching or global EXP tail attenuation. [Exact limits](#ge300-lite--conditional-trails-routing-and-dsp-boundaries). |


### GE300 Lite — manufacturer-confirmed Lite omissions and named additions

Checked **2026-11-06**. [MOOER’s Chinese exact-model product page](https://cn.mooeraudio.com/product/48.html), unstamped product revision, explicitly says Lite omits the original GE300’s built-in expression pedal and synthesizer module. This resolves those two earlier unknowns for the documented Lite architecture; it does not certify every later installed effect or establish global volume. Its sibling-comparison prose is not used to copy any other GE300 specifications.

| Field | Exact-model evidence / qualification |
|---|---|
| Expression / built-in correction | **No built-in treadle**, explicitly manufacturer-stated; two external EXP inputs remain. External toe compatibility, global assignment, range and signal coverage remain unresolved. |
| Synth / exact Lite architecture | **Original GE300 synthesizer module omitted**, explicitly manufacturer-stated. Do not present Lite as having the original three-layer engine. Mono/Poly Pitch, acoustic simulators and tonal capture remain separate capabilities. This is not a universal claim about all synth-like recipes or future firmware. |
| Display / panel technology | **5-inch IPS** stated by the exact Lite page; manual’s color LCD854×480 remains independent evidence. Touch remains unverified; no panel specification inferred merely from the original GE300 comparison. |
| Categories / V5.0.2 named additions | [Own release notes](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html), heading **2026-01-05**: DS/OD **ROD881, RED AT, ODR1, BE OD**; FXA **Noise Reducer**; FXB **Auto Pan, Stereo Enhancer, Stereo Rotary, Doubling**; Delay **Studio Delay, Morph PingPong**; Reverb **Theater, Cathedral, Chorus Reverb**. These name the previously counted additions, not a new total or simultaneous-block increase. |

The product page retains historical20IR wording; V5.0.2’s50-slot qualification above remains. Release dates are the page’s headings, not independently established first-release or installed versions. No exact Shopee hardware offer emerged from this pass; no IDR or stock inferred. No local download, installation or device operation.


| Field | Historical USB specification / qualification |
|---|---|
| USB audio / exact channel count | [Own Lite V01-2020.07.22 manual, printed p81](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf), checked **2026-11-06**, explicitly specifies **USB2.0,2 IN/2 OUT,44.1kHz,24bit**, with Type-B connector. This establishes the documented historical channel count, not measured latency, current-driver/firmware equivalence or USB power. |
| USB audio / recording versus playback controls | Same manual, printed29–30: **Rec Vol** adjusts audio sent to the computer; **Play Vol** adjusts returned playback. Left/Right Out independently select **Direct** (unprocessed) or **Effect**. Re-Amp feeds computer playback into the effect chain; return to Normal afterward to avoid muted guitar during ordinary recording. These two channels are not extra independent stereo dry and stereo wet pairs; no additional loopback channel is established. |

<!-- comparison evidence ends -->

Firmware qualification: own downloads labels **V5.0.2,2026-01-05** as a factory-resetting major update,with startup black-screen andEXP FXloop-mix fixes. Backups are required by those notes; no update performed. Installed firmware andpreset compatibility remain unverified.

Manual follow-up checked2026-10-18: [MOOER-authored Lite manual,distributor copy](https://cdn.rockboard.de/nos/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GE_300_LITE_Manual_EN.pdf),V01-2020.07.22,model title/publisher andLite panel match. Printedpp1,4,7,12,29–30,80–81 support corrections above. USB specifications are audio formats,not proof ofUSB power. Text inspection only;no panel-image count certified. Remaining controls,category census,expression/toe,battery andqualified-offer gaps remain explicit.

Controls/library follow-up2026-10-18: [manufacturer manual reproduced on alternate mirror](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf),sameV01-2020.07.22 title,85-page structure andLite-specific controls asprevious distributor copy,which was unavailable thispass. Printedpp4–5,12,44–45 support updates. Counts aretext-derived;no visual panel corroboration ordevice operation. SoftwareToeswitch wording doesnot prove a built-in mechanical switch.

Category follow-up2026-10-18: [own V01 manual copy](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf),printedpp48,51,55–56,72–76. FXA includes drives/boosts beyondFXB;both covermodulation,EQ,pitch,delay,filters. UserIR use removes microphone parameters while retaining cuts,early reflection,level andsample-point controls. DELAY introduction mistakenly repeatsFXloop wording;no category total inferred. These published category headlines do not establish aunique315-algorithm census,current installedlibrary orconcurrent capacity.

Operational follow-up2026-10-18: [same own V01 manual](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf),printedpp14,17,24–25. Four movable routing points aremainoutput,XLRoutput,SEND,RETURN;RETURN cannot precedeSEND. These routing objects are notfour extra audioeffects. Loop retention isnot evidence ofmultiple independently stored loopslots. No device orpedal operated.

### GE300 Lite — expression-volume audit, 2026-10-19

**Global volume assignment not established.** [Manufacturer-authored Lite V01 manual](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf), printed pp24–26,42: EXP Function selects an effect parameter; Merge defines heel/toe endpoints and direction. **PRESET/GLOBAL belongs to CTRL footswitch settings**, not proven EXP scope. PARA PREF maintains effect defaults,not a global volume target. TRS10–100kΩ requirement doesnot establish arbitrary M-VAVE compatibility. Some routing diagrams label VOL despite incomplete dedicated-volume documentation;retain the inconsistency,not a definitive absence claim. Placement,min/max,held-position recall,bypass,headphone,tail/recorded-loop attenuation remain unresolved. Bank up/down and A/B/C selection are documented;general sequential preset down/up unverified. Existing287×208×64mm axes are unstated;either horizontal orientation exceeds preference.

[Own firmware index](https://www.mooeraudio.com/companyfile/GE300-Lite-Downloads-150.html) rechecked:V5.0.2 fixes EXP control of FX Loop Wet/Dry Mix;this isnot global-volume proof. V5.0.3 NAM conversion notes donot settle assignment scope. Exact installed firmware unverified. No local download ordevice test.

Exact Shopee Indonesia GE300 Lite search2026-10-19 returned unrelated gaming-chair/accessory hits,no qualified hardware seller/item offer. New/usedIDR,condition,bundle,warranty,stock andshipping remain unknown. No full GE300 offer orspecification transferred.

### GE300 Lite — own-manual acoustic and pitch evidence

Checked **2026-11-04** in the manufacturer-authored **V02-2020.09.08** [GE300 LITE manual, indexed printed p57](https://img.audiomania.ru/data/mooer_ge300_lite.pdf): AMP entries **106 Acoustic1,107 Acoustic2,108 Acoustic3** explicitly describe acoustic simulators. The complete PDF exceeds the web reader limit; original indexed table text was available. This closes the earlier dedicated-simulator uncertainty without borrowing the original GE300 engine. These choices occupy AMP, distinct from GUITAR Tone Capture’s tonal matching.

The readable [Lite V01-2020.07.22 manual, printed p50](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf) gives **Mono Pitch/Poly Pitch ±12 semitones**, **Detune ±100 cents**, and **Lofi1.5–44.1kHz/1–16bit** controls. Names do not independently certify tracking quality or unrestricted chord handling. Preserve the separate V5.0.2 MonoPitch±24 change; do not extend it to Poly Pitch by assumption. Dedicated synth remains unverified.

V01/V02 panel text, printedp4, identifies SELECT plus five parameter knobs and three independent master controls: **nine rotaries**, text-derived. Six named menu buttons and two page arrows exclude the additional effect-block keys; total separate buttons remains unresolved. No visual census or device operation.

### GE300 Lite — conditional trails, routing and DSP boundaries

Checked **2026-11-04** in the [manufacturer Lite V01-2020.07.22 manual, printed p78](https://device.report/m/3bfcaf5bf9953f7daa8dcb5a20cfaf3a3e077f88dbcce614acf8c0b00c48ac63.pdf), original Trail Function chapter. Historical documentation, not a hardware test or current-firmware certification.

- Supported delays: **Digital, Analog, Dynamic, Real, Tape, Mod, PingPong**. Supported reverbs: **Room, Hall, Plate, Fl-Reverb, Swell-Reverb, Spring, Mod**. Seven eligible types in each list are not complete category inventories.
- For preset changes, use matching eligible delay/reverb types with Trail enabled; behavior depends on the **destination preset**. The stated carryover is a few seconds, not a measured duration or a guarantee of gapless switching.
- Trail-enabled effects move to the chain end; only **VOL and CAB** may follow them. Trail consumes DSP even when the delay/reverb effects are off. This constrains routing and available processing.

The routing exception does not settle the existing VOL-documentation conflict, global EXP assignment or attenuation of phones/USB/recorded loops/tails. The older spillover uncertainty is narrowed to these conditional documented trails. Delay-category census remains unresolved; no total is derived by subtracting other category headlines from164. No device setting, local download or firmware operation.

## GE1000

<!-- firmware-pitch:MOOER::GE1000 begins -->
### Firmware and pitch audit — MOOER GE1000

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-01-25 (manufacturer demo date index proxy). Official MOOER launch demo date listed in the video index; public introduction proxy, not confirmed first shipment. The index page’s June 2025 creation date is not the hardware release. [launch 1](https://www.effectsdatabase.com/model/mooer/ge1000) [launch 2](https://www.youtube.com/watch?v=JNnjGTvPVxE) |
| Firmware / latest verification | 3.1.0 (device), 3.1.1 (Studio update, device build unconfirmed) — Located; latest status unverified. The last explicit device version is 3.1.0. Both regional firmware sections now lead with the Studio 3.1.1 package dated July 28, 2026. Its device build is unspecified. The December 21 Cloud 2.0.0 release adds AI Preset 3.0 to the mobile app. The December 23 file timestamps do not date a new device release. [firmware 1](https://www.mooeraudio.com/Downloads_xq/4.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/2.html) |
| Firmware / release date | 2026-07-15 (day precision) |
| Firmware / release-to-update duration | 2.47 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manufacturer manual lists Poly Shift as a poly pitch shifter with ±1 octave range, plus Detune, Octave and Harmony in the modulation category. Poly classification applies to Poly Shift; Harmony polyphony and measured tracking/latency remain unverified. [pitch 1](https://shop.warwick.de/media/55/3c/7c/1750089556/53668503f536bd30_ME_GE1000_Manual_2.5_EN.pdf.pdf?ts=1750089556) |
| Pitch / preset recall | 255 slots across 85 banks of three. Presets store module types, sequence, on/off, parameters and expression settings; SAVE confirms destination. Exact held-pedal position recall untested. |
| Pitch / DSP resources | Fourteen chain positions support repeated modules within DSP limits. DSP is reserved by module presence, independent of bypass or parameter settings. Exhausted choices gray out; Groove Station adds load, and meter updates lag. No isolated Poly Shift percentage located. |
| Pitch / qualifications | Manufacturer-authored 2.5 manual, pp2,10–12,17,70–71; current firmware may differ. No hardware measurement. PDF metadata incorrectly says P2; body explicitly identifies GE1000/GE1000 Li. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-22 review date and original revision limits.

Earlier firmware evidence as of 2026-11-22 · English changelog dates GE1000 3.1.0 to July 15; Chinese page explicitly calls it device firmware. Newer July 28 entry is APP/MS_For_GE1000 3.1.1; bundled device payload unverified. This span uses the latest explicitly identified device release, not proof no newer payload exists. Native NAM applies specifically to A2 Lite; A1 requires conversion. Cloud 1.7.0 and USB driver 5.70.0 are separate; uniform September upload timestamps are not release dates.

Sources checked:

- [GE1000 firmware and mobile app history](https://www.mooeraudio.com/Downloads_xq/4.html) — Studio 3.1.1 improves NAM A2 Lite playback and import volume balance. A1 requires conversion. Windows 10+ and macOS 10.13+ are listed. Cloud 2.0.0 is a separate app update. (checked 2027-01-01).
- [GE1000 Chinese firmware and app history](https://cn.mooeraudio.com/Downloads_xq/2.html) — The firmware section separates MS_For_GE1000_V3.1.1 from the explicitly labeled firmware 3.1.0. Minimum macOS 12.0 conflicts with the English page. (checked 2027-01-01).
- [GE1000 official-video publication index](https://www.effectsdatabase.com/model/mooer/ge1000) — Official MOOER demo dated 2024-01-25; page created June 2025 is separate. (Index read; date proxy for embedded manufacturer video only).
- [MOOER GE1000/GE1000 Li Multi-Effect Official Demo](https://www.youtube.com/watch?v=JNnjGTvPVxE) — Exact official video linked from dated index. (Official-channel indexed identity read; direct open failed).
- [GE1000 English firmware downloads and notes](https://www.mooeraudio.com/Downloads_xq/4.html) — GE1000 3.1.0 dated 2026-07-15; APP 3.1.1 dated July 28; A2 Lite native versus A1 conversion. (Manufacturer exact-model changelog read).
- [GE1000 Chinese firmware downloads and notes](https://cn.mooeraudio.com/Downloads_xq/2.html) — Explicit device firmware V3.1.0 versus MS_For_GE1000 V3.1.1 entry. (Manufacturer exact-model page read).
- [GE1000/GE1000 Li Owner’s Manual — 2.5 English](https://shop.warwick.de/media/55/3c/7c/1750089556/53668503f536bd30_ME_GE1000_Manual_2.5_EN.pdf.pdf?ts=1750089556) — Poly Shift range, 255 slots, SAVE, 14 positions and DSP reservation independent of bypass. (Manufacturer-authored PDF body read on distributor mirror).

<!-- firmware-pitch:MOOER::GE1000 ends -->

<!-- model-images:MOOER::GE1000 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE1000 — powered-on angled top view**

[![MOOER GE1000 — powered-on angled top view](images/mooer-ge1000-top-74fb3fa7ae4d.jpg)](images/mooer-ge1000-top-74fb3fa7ae4d.jpg)

[Image source](https://mooer.jp/products/mooer-ge1000). Complete standard GE1000, identified by chassis and pedal markings on its exact regional product page. LCD shows the GE SERIES boot screen and lights are illuminated. Angled view; a straight overhead photograph remains pending. All five footswitches and expression pedal visible.

**MOOER GE1000 — angled rear connections**

[![MOOER GE1000 — angled rear connections](images/mooer-ge1000-rear-6ccb60c5daae.jpg)](images/mooer-ge1000-rear-6ccb60c5daae.jpg)

[Image source](https://www.gear4music.com/Guitar-and-Bass/Mooer-GE1000-Intelligent-Multi-Effects-Processor/67ZG). Full rear edge of the standard GE1000 visible at an angle: instrument input, FX-loop send/return, stereo XLR, ground lift, headphones, stereo jack outputs, shared MIDI IN/OUT, USB Type-C and DC input. Connector shapes visible; small legends are low contrast, so a clearer straight-on rear photograph remains desirable.

</details>
<!-- model-images:MOOER::GE1000 ends -->


Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE1000 source begins -->

Reviewed 2026-10-14. Guitar/bass multi-effects, **large**, built-in expression. Separate from GE1000 Li and GS1000. Partial record; current firmware and contradictory source wording are not silently reconciled.

### Required fields

| Field | Finding |
|---|---|
| Expression | Built-in volume/expression with assignable toe switch; no external EXP socket in complete rear inventory. MIDI/wireless controllers are separate options [J,M] |
| Controls K/F/B | **2/5/17**, plus power button, toe switch and rear ground toggle separately. MASTER and SELECT; bank up/down and A/B/C;14 module buttons plus HOME/SAVE/SETTINGS. Checked against manufacturer's product photograph and numbered manual [I,M]. Global marketing says six rotary controls, inconsistent with the actual panel |
| Size / weight | **337×170×57 mm**, published L×W×H; **1.9 kg**. Large under either horizontal orientation. Pedal-up clearance additional [J] |
| Screen | **5-inch color LCD touchscreen** [J,P] |
| Processing | **14 slots**, two seven-position rows, DSP-limited; **11 module categories** in the checked manual. Repeat modules supported except loop restrictions; do not equate categories with simultaneous slots [J,M] |
| Presets | **255 editable locations =85 banks×3**; factory-filled subset not established [J,M] |
| IR import | **50 user IR slots**, WAV24-bit/44.1kHz, up to2048 samples. Separate50 MNRS amp slots [J,C] |
| NAM / capture | **Native NAM A2 Lite** in current manufacturer roadmap; unrestricted A2 Full not claimed. MNRS/GNR amp and GIR cabinet files are proprietary and separate. [Studio 3.1.1 notes](https://www.mooeraudio.com/Downloads_xq/4.html) specify A1 conversion and AMP-only import. MOOER recommends PREAMP SAMPLE for pedals or heads and ENTIRE SAMPLE for complete amp and cab models. Installed build unverified [N] |
| Synth / acoustic sim | No specifically named synth or electric-to-acoustic simulator established in the inspected appendix; current firmware additions remain unverified. Pitch/ring modulation is not automatically synthesis |
| DC / battery / USB power | **9V/1A center-negative specified supply**; standard GE1000 has no Li battery. USB-powered operation not established. Li model's3A supply must not be transferred to this record [J,M] |
| Audio I/O | One¼-inch instrument input; stereo TRS send and return;2×¼-inch unbalanced main outs;2×balanced XLR outs;3.5mm stereo phones. No mic/phantom or analog aux input in complete rear diagram [J,M] |
| MIDI / USB | **One** five-pin DIN socket selectable IN or OUT, not two ports; USB-C audio/MIDI/editing; wireless footswitch support [J,M] |
| Configuration | MOOER Studio **Windows/macOS** full editor; Cloud mobile preset/sample management. Exact mobile OS/minimums and full mobile editing not established. Manual minimum Win10/macOS10.11 is revision-specific [M]. Studio 3.1.1 lists Windows 10+, with macOS 10.13+ in English and 12.0+ in Chinese. Cloud 2.0.0 is a mobile release |
| Recording | **2-in/2-out**,24-bit,44.1–192kHz USB; dry/wet and reamp; Windows ASIO/macOS class-compliant [J,M] |
| Practice/live | **8-minute looper** in manual2.5; drum/looper synchronization, sub-patches, tuner and trails. Current rhythm-pattern count unverified [M] |

### Category-count evidence

The manufacturer-authored manual labelled **2.5** lists: dynamic13,filter13,drive35,power-amp11,EQ9,FX-loop3,modulation30,delay16,reverb11. Cabinets:25 classic+54 boutique+10 bass. Amplifier sublists include28 boutique preamps,26 complete boutique amps and10 bass preamps; the complete classic-amp subtotal was not independently transcribed here.

These are **manual-revision counts**, not a claim of the current native-NAM firmware's complete library. The same manual advertises340+ models, while the Japanese landing page retains280+. No invented grand total is calculated from incomplete or overlapping inventories.

### IDR offers

| Condition | Amount | Evidence |
|---|---:|---|
| Retail listing; detailed condition/stock unconfirmed | **Rp7.520.000** | [Shopee seller named Nafiri Music Store, shop96878449/item44105166119](https://shopee.co.id/MOOER-GE1000-Multi-Effect-i.96878449.44105166119); indexed, direct reopening failed |
| Separate Indonesian retailer | **Rp7.520.000** | [Galeri Musik Indonesia](https://galerimusikindonesia.com/product/mooer-ge1000-guitar-multi-effect-processor-id/), page marks available; not Shopee checkout evidence |
| Used | **?** | No condition-verified used offer obtained |

Earlier Shopee item29678282909/Rp7.966.500 remains historical discovery, not reverified in this pass. Seller names, cached delivery claims and listing availability do not authenticate a seller or prove checkout stock. Shipping, regional variant, accessories and warranty are separate.

### Source conflicts and access limits

The manual's connection section explicitly describes a **mono input and stereo FX send/return**; its specification table calls INPUT stereo and RETURN mono. The Japanese page likewise has a mono-loop specification line despite explicitly documenting TRS stereo-loop operation. Preserve this discrepancy; use the operational connector descriptions, not an unsupported stereo-input claim.

Global marketing mentions Bluetooth output and six rotary controls; Japanese documentation/manual describe Bluetooth playback from a phone and the panel shows two rotary controls. Bluetooth headphone transmission is therefore **not confirmed**. The Japanese family summary's four-switch figure appears to count the lower assignable row; the physical panel and manual show five switches total.

PDF screenshots failed. Parsed manufacturer-manual text was inspected; the separate official product PNG was successfully opened and visually checked. No claim is made that failed PDF images were inspected.

[J] [MOOER Japan GE1000](https://mooer.jp/products/mooer-ge1000).
[C] [MOOER Japan GE-family comparison](https://mooer.jp/pages/mooer-ge), IR/MNRS capacities; note its switch-count convention.
[P] [Global GE1000/GE1000 Li product page](https://www.mooeraudio.com/products/224.html), indexed manufacturer content; direct403.
[I] [Official product PNG](https://mooer.jp/cdn/shop/files/GE1000-01.png?v=1710383838&width=1946).
[M] [Manufacturer manual2.5 mirrored as PDF](https://device.report/m/5403155073cfb71359e53afafadf89ef33fa549dc3d2271270ddff47915c16fc_optim.pdf); [text mirror](https://device.report/manuals/mooer-ge1000-multi-effects-manual-b-stock). Use the actual manual, not the mirror's generated FAQ.
[N] [Manufacturer August2026 NAM roadmap](https://www.mooeraudio.com/news/29.html), indexed complete announcement; direct retrieval failed.

Next saved marketplace model: **Hotone Ampero II Stage MP-380**. GE1000 Li is a separate pending regional-retail variant, not counted by this record.
<!-- MOOER-GE1000 source ends -->

### GE1000 comparison category counts

| Field | Preserved manual qualification |
|---|---|
| Category choices | Manual2.5:dynamic13,filter13,drive35,power-amp11,EQ9,FX-loop3,MOD30,delay16,reverb11;cabs25 classic+54 boutique+10 bass;28 boutique preamps,26 complete boutique amps,10 bass preamps;classic amp subtotal incomplete. Manual340+ versus regional280+ retained;not a current native-NAM inventory. |

### GE1000 — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **Processing and memory** (Processing, storage and loading): 14 DSP-limited slots, 11 module categories in checked manual; 255 editable locations; revision-specific category counts retained
- **IR / NAM / captures** (Processing, storage and loading): 50 IR slots up to 2048 samples; 50 separate MNRS amp slots; native NAM A2 Lite in dated manufacturer roadmap, exact installed build unverified
- **Connection / software highlights** (Connections, power and apps): Mono input, stereo TRS loop, XLR/quarter-inch outs, phones, single selectable DIN MIDI IN/OUT, USB-C; desktop Studio and mobile Cloud functions distinguished
- **Documented power** (Connections, power and apps): Non-Li 9 V/1 A center-negative supply; no internal Li battery; USB powering unverified
- **Used IDR** (IDR observations and original commits): ?
- **Retail observation** (IDR observations and original commits): Rp7.520.000, indexed Shopee; separate retailer observation same amount
- **Original model commit** (IDR observations and original commits): `671fc47896c8c6544598926e789ad4a0be19c1eb`

Sources: [effects/findings/2026-10-14-mooer-ge1000.md](MOOER.md#ge1000)<!-- historical-link:mooer-036 -->, [effects/shopee-multifx-5.md](../research-state.json)<!-- historical-link:mooer-037 -->. No legacy file was deleted.

### Preserved fifth Shopee expansion shared comparison

Historical2026-10-14 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Built-in / external expression** (Hardware and displays): Yes + toe / no dedicated EXP socket in checked inventory
- **Published dimensions, mm; weight** (Hardware and displays): L337×W170×H57; 1.9 kg

[Original shared source](../research-state.json)<!-- historical-link:mooer-038 -->,retained pending complete navigation/provenance audits.

### GE1000 — analog specifications and control scope

Checked2026-10-18 against [MOOER Japan’s exact GE1000 page](https://mooer.jp/products/mooer-ge1000). No downloads orhardware operation.

| Field | Finding / qualification |
|---|---|
| I/O / input and conversion levels | INPUT andRETURN **1MΩ,max+10dBu**. AD **24-bit/44.1kHz**,114dB dynamic range;DA115dB dynamic range. Published response20Hz–20kHz,+0/−1dB;SNR115dB. USB selectable rates remain separate from internal AD sampling. The earlier mono/stereo-loop wording conflict remains unresolved. |
| I/O / output ratings | Main quarter-inch andXLR outputs **600Ω,max+18dBu**;SEND **510Ω,max+18dBu**;PHONES **6Ω,max+18dBu**. These are published maximum levels,not power into an unspecified headphone load. |
| Live / GWF4 control scope | Optional wireless footswitch controls the **four CTRL functions assigned within the current preset**. This doesnot establish arbitrary extra processing slots oranalog expression input. |
| Editor / loop file management | Studio supports phrase-loop audio import/export aswell as preset transfer,backup/restore andGNR/GIR/IR import. File management isnot proof ofon-device power-off loop persistence orfull mobile editing. |
| IDR / same-item access follow-up | [Nafiri shop96878449/item44105166119](https://shopee.co.id/MOOER-GE1000-Multi-Effect-i.96878449.44105166119) now opens as a two-month cached page: **Rp7.520.000**,Kota Jakarta Utara. Same offer,not another price observation tocount twice. Condition,stock,variant,adapter/bundle,warranty,voucher,shipping/tax remain unknown;relative delivery text doesnot prove fresh stock. |

## GE1000 Li

<!-- firmware-pitch:MOOER::GE1000 Li begins -->
### Firmware and pitch audit — MOOER GE1000 Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-01-25 (manufacturer demo date index proxy). Joint GE1000/GE1000 Li official demo indexed on 2024-01-25. Public launch proxy; earliest shipment and earlier trade-show availability unresolved. [launch 1](https://www.effectsdatabase.com/model/mooer/ge1000/li) [launch 2](https://www.youtube.com/watch?v=JNnjGTvPVxE) |
| Firmware / latest verification | 3.1.0 (device), 3.1.1 (Studio update, device build unconfirmed) — Located; latest status unverified. The joint GE1000 and GE1000 Li manual documents a shared updater. The last explicit device version is 3.1.0. Studio 3.1.1 leads the firmware sections for the series but its installed Li build remains unconfirmed. Cloud 2.0.0 (December 21, 2026) is a mobile app update. [firmware 1](https://www.mooeraudio.com/Downloads_xq/4.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/2.html) [firmware 3](https://www.mooeraudio.com/products/224.html) |
| Firmware / release date | 2026-07-15 (day precision) |
| Firmware / release-to-update duration | 2.47 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manufacturer manual lists Poly Shift as a poly pitch shifter with ±1 octave range, plus Detune, Octave and Harmony in the modulation category. Poly classification applies to Poly Shift; Harmony polyphony and measured tracking/latency remain unverified. [pitch 1](https://shop.warwick.de/media/55/3c/7c/1750089556/53668503f536bd30_ME_GE1000_Manual_2.5_EN.pdf.pdf?ts=1750089556) |
| Pitch / preset recall | 255 slots across 85 banks of three. Presets store module types, sequence, on/off, parameters and expression settings; SAVE confirms destination. Exact held-pedal position recall untested. |
| Pitch / DSP resources | Fourteen chain positions support repeated modules within DSP limits. DSP is reserved by module presence, independent of bypass or parameter settings. Exhausted choices gray out; Groove Station adds load, and meter updates lag. No isolated Poly Shift percentage located. |
| Pitch / qualifications | Joint manufacturer GE1000/GE1000 Li 2.5 manual explicitly covers the battery model; no isolated Li DSP or tracking measurement. Later firmware may differ. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-22 review date and original revision limits.

Earlier firmware evidence as of 2026-11-22 · Shared GE1000-series updater documented in the joint GE1000/GE1000 Li manual. Explicit device 3.1.0 release dated July 15, 2026; newer July 28 entry is APP/MS_For_GE1000 3.1.1, whose bundled device payload was not checked. Latest-device claim remains qualified. NAM A2 Lite is native; A1 requires conversion. Cloud and USB-driver releases are separate.

Sources checked:

- [GE1000 firmware and mobile app history](https://www.mooeraudio.com/Downloads_xq/4.html) — Studio 3.1.1 improves NAM A2 Lite playback and import volume balance. A1 requires conversion. Windows 10+ and macOS 10.13+ are listed. Cloud 2.0.0 is a separate app update. (checked 2027-01-01).
- [GE1000 Chinese firmware and app history](https://cn.mooeraudio.com/Downloads_xq/2.html) — The firmware section separates MS_For_GE1000_V3.1.1 from the explicitly labeled firmware 3.1.0. Minimum macOS 12.0 conflicts with the English page. (checked 2027-01-01).
- [GE1000 and GE1000 Li manufacturer page](https://www.mooeraudio.com/products/224.html) — MOOER identifies the standard and battery variants together. Shared updater scope is documented in the retained joint manual. (checked 2027-01-01).
- [GE1000 Li official-video publication index](https://www.effectsdatabase.com/model/mooer/ge1000/li) — Joint official demo indexed 2024-01-25; exact first shipment unresolved. (Index read; date proxy for embedded manufacturer video only).
- [MOOER GE1000/GE1000 Li Multi-Effect Official Demo](https://www.youtube.com/watch?v=JNnjGTvPVxE) — Exact official video linked from dated index. (Official-channel indexed identity read; direct open failed).
- [GE1000 English firmware downloads and notes](https://www.mooeraudio.com/Downloads_xq/4.html) — GE1000 3.1.0 dated 2026-07-15; APP 3.1.1 dated July 28; A2 Lite native versus A1 conversion. (Manufacturer exact-model changelog read).
- [GE1000 Chinese firmware downloads and notes](https://cn.mooeraudio.com/Downloads_xq/2.html) — Explicit device firmware V3.1.0 versus MS_For_GE1000 V3.1.1 entry. (Manufacturer exact-model page read).
- [GE1000/GE1000 Li Owner’s Manual — 2.5 English](https://shop.warwick.de/media/55/3c/7c/1750089556/53668503f536bd30_ME_GE1000_Manual_2.5_EN.pdf.pdf?ts=1750089556) — Joint manual covers both variants; same software updater, Poly Shift, preset storage and DSP reservation rules. (Manufacturer-authored PDF body read on distributor mirror).
- [GE1000/GE1000 Li joint manufacturer page](https://www.mooeraudio.com/products/224.html) — GE1000 Li explicitly identified as integrated-battery version of the joint processor family. (Manufacturer page read).

<!-- firmware-pitch:MOOER::GE1000 Li ends -->

<!-- model-images:MOOER::GE1000 Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GE1000 Li — powered-on top-down view**

[![MOOER GE1000 Li — powered-on top-down view](images/mooer-ge1000-li-top-c02f96360f71.jpg)](images/mooer-ge1000-li-top-c02f96360f71.jpg)

[Image source](https://mooer.jp/products/mooer-ge1000li). Complete top-down product view from the exact GE1000 Li regional page, with its multicolour expression pedal. Illuminated LCD shows the GE SERIES boot screen; lit footswitch rings and HOME indicator visible. All five footswitches and panel controls shown; boot artwork does not establish installed firmware version.

**MOOER GE1000 Li — straight rear connections**

[![MOOER GE1000 Li — straight rear connections](images/mooer-ge1000-li-rear-5f5db3f6f302.jpg)](images/mooer-ge1000-li-rear-5f5db3f6f302.jpg)

[Image source](https://mooer.jp/products/mooer-ge1000li). Full rear edge photographed straight on from the exact Li product page: instrument input, FX-loop send/return, stereo XLR, ground lift, headphones, stereo jack outputs, shared MIDI IN/OUT, USB Type-C and DC input. Connector legends readable; battery itself is internal and not visible in this view.

</details>
<!-- model-images:MOOER::GE1000 Li ends -->


Consolidated 2026-10-17. The complete original observation below retains its technical date, prices, sources, contradictions and unknowns. This is a document consolidation, not a fresh stock or firmware verification. Historical next-model notes are provenance; use research-state.json for current work.

<!-- MOOER-GE1000-LI source begins -->

**Checked 2026-10-15. Partial guitar/bass multi-effects; large; built-in expression.** Separate battery-equipped hardware. The manufacturer expressly covers GE1000 and GE1000 Li in one manual; shared functions below are not inferred from chassis resemblance.

| Required field | Finding / limitation |
|---|---|
| Expression | Built-in pedal with assignable toe switch; no external EXP socket in complete rear inventory. Wireless/MIDI controller support is separate [M,J] |
| Knobs / footswitches / buttons | **2 / 5 / 17**, plus power and toe switches separately: MASTER/SELECT, two bank switches+A/B/C, HOME/SAVE/SETTINGS+14 module buttons. Global marketing's six-dial claim conflicts with numbered manual/panel [M,G] |
| Screen | **5-inch color LCD touchscreen** [M,J,G] |
| Dimensions / weight | **337×170×57 mm L×W×H**. Manual **2.0 kg** versus regional specification **2.1 kg**: unresolved. Standard non-Li1.9kg is not this unit [M,J] |
| Power / battery | **9 V/3 A center-negative supply**; rechargeable **7.4 V,4750 mAh,35.15 Wh**. Rated approximately6h at50% screen brightness/25°C; approximately2.5h charging while off. USB-powered operation not established [M,J] |
| Blocks / routing | **14 slots across two rows, DSP-limited; 11 module categories**, repeat modules except FX-loop restrictions [M,J] |
| Library | Manual2.5 advertises **340+**, older regional page **280+**. Shared manual category transcriptions retained in [standard-model finding](MOOER.md#ge1000): dynamics13,filter13,drive35,poweramp11,EQ9,loop3,modulation30,delay16,reverb11; complete current AMP/CAB totals still pending. Old-manual counts are not a test of current NAM firmware |
| Presets | **255 editable locations =85 banks×3**; factory-filled subset unverified [M,J] |
| Synth / acoustic simulator | Specific current synth and electric-to-acoustic algorithms unverified. Pitch effects and acoustic amp/cab samples are not automatically those functions |
| IR / captures | **50 user IR slots**, WAV24-bit/44.1kHz up to2048 samples;50 separate MNRS amp slots. Proprietary GNR/GIR and cabinet IRs remain distinct [M,C] |
| NAM | GE1000-family **native A2 Lite**, per dated August2026 manufacturer roadmap. A2 Full or unrestricted architectures are not claimed; exact physical-unit firmware must be checked [N]. [Series update notes](https://www.mooeraudio.com/Downloads_xq/4.html) limit NAM imports to AMP and specify conversion for A1 |
| Audio I/O | **Mono**6.35-mm instrument input; stereo TRS send and return; two unbalanced6.35-mm main outs, two balanced XLR outs,3.5-mm stereo phones. Complete operational definitions take precedence over conflicting summary table wording [M] |
| Control/data | **One five-pin DIN socket selectable MIDI IN or OUT**, USB-C audio/MIDI/editor. No microphone/phantom or analog aux input in full rear inventory [M] |
| Apps | MOOER Studio **Windows/macOS** full editing, backup/import/update; mobile Cloud preset/sample management is not automatically full mobile editing. Exact mobile OS requirements and Linux editor remain unverified [M,J]. The Studio 3.1.1 package lists Windows 10+ and different macOS minimums in English (10.13) and Chinese (12.0). Cloud 2.0.0 adds AI Preset 3.0 |
| Audio/practice | USB **2-in/2-out**,24-bit44.1–192kHz, reamp; Bluetooth **audio reception** documented. Eight-minute looper in manual2.5, drum synchronization, tuner, sub-patches/trails. Current rhythm count unverified [M] |
| Used IDR | **?**, no condition-verified current Indonesian used offer obtained |
| Retail IDR | **Rp8.544.000**, Bandar Musik Jakarta brand catalogue marks on-stock; separate **Rp9.078.000**, Melodia indexed product page marks available. These are separate retailer asks, not Shopee checkout or a completed-sale range [P1,P2] |

### Marketplace and evidence qualifications

Targeted Shopee searches did not establish an exact Indonesian GE1000 Li item in this pass; Thai Shopee results were excluded from Indonesian availability/pricing. This does not prove Shopee Indonesia unavailability. [Nafiri's Rp8.544.000 page](https://nafiriguitar.com/products/mooer-ge1000li-multi-effects-pedal-with-built-in-rechargeable-battery) contains both sold-out and pickup/add-to-cart markers, so stock is unconfirmed rather than declared available. Melodia's direct reopening failed; its price is indexed evidence. No shipping, vouchers, warranty or condition authentication is silently included.

### Primary evidence and conflicts

[M] MOOER-authored shared Owner's Manual2.5, [actual manual text](https://device.report/manuals/mooer-ge1000-multi-effects-manual-b-stock): numbered controls/connections, editable memory, specifications and appendix. Use original manual text, not the mirror's generated introduction/FAQ. The earlier PDF-rendering failure is retained; no new visual inspection is claimed.
[J] [Official Japan GE1000 Li page](https://mooer.jp/products/mooer-ge1000li).
[G] [Global GE1000/GE1000 Li product page](https://www.mooeraudio.com/products/224.html), indexed manufacturer text.
[C] [Official regional family comparison](https://mooer.jp/pages/mooer-ge), IR/MNRS capacities; abbreviated footswitch count is not the complete hardware count.
[N] [Manufacturer NAM A2 roadmap, August2026](https://www.mooeraudio.com/news/29.html).
[P1] [Bandar Musik Jakarta MOOER catalogue](https://bandarmusikjakarta.com/brand/Mooer).
[P2] [Melodia GE1000 Li](https://www.melodiamusik.com/product/mooer-ge1000li-multi-effects-pedal-with-rechargeable-battery/).

Manual connection section defines mono input and stereo loop, but its summary table swaps some mono/stereo wording; regional page has the same loop inconsistency. Global marketing claims Bluetooth output while the detailed operational sources describe receiving music; Bluetooth headphones are therefore not established. Preserve those conflicts and weight discrepancy. **Next priority: original JOYO GEM BOX and remaining ever-owned processors.**
<!-- MOOER-GE1000-LI source ends -->

### GE1000 Li — supporting comparison provenance

The complete supporting comparison was read before merging. Its model-specific values are retained below, including historical shorthand. These do not override fuller qualifications above. Original files and incoming links remain available.

- **K/F/B** (Hardware, expression and screen): 2/5/17
- **Published dimensions and weight** (Hardware, expression and screen): L337×W170×H57 mm;manual2.0kg versus regional2.1kg — **conflict**
- **Screen** (Hardware, expression and screen): **5-inch color LCD touchscreen**
- **Size classification** (Hardware, expression and screen): Large
- **Simultaneous processing / factory choices** (Processing, memory, IR and NAM): **14 DSP-limited slots,11 module categories** in manual2.5;340+ manual versus older280+ regional advertising. Revision-specific category counts in finding
- **Presets** (Processing, memory, IR and NAM): **255 editable,85×3**; factory-filled subset unverified
- **IR / captures / NAM** (Processing, memory, IR and NAM): **50 user IRs up to2048 samples +50 separate MNRS amp slots**; manufacturer roadmap specifies **native A2 Lite**, not unrestricted A2 Full
- **Audio/control ports** (Connections, power and applications): Mono6.35mm in;stereo TRS send/return;stereo quarter-inch and XLR output pairs;3.5mm phones;**one DIN socket selectable MIDI IN/OUT**;USB-C
- **Power and battery** (Connections, power and applications): **9V/3A center-negative supply;7.4V4750mAh35.15Wh**,about6h rated at50% screen/25°C,about2.5h charge while off
- **Software / recording / practice** (Connections, power and applications): Windows/macOS Studio;mobile Cloud management separately;USB2-in/2-out24-bit44.1–192kHz;8-minute looper in manual2.5;Bluetooth audio reception
- **Used IDR** (Separate IDR evidence): ?
- **Model-specific retail evidence** (Separate IDR evidence): **Rp8.544.000** Bandar Musik Jakarta;separate **Rp9.078.000** Melodia indexed retailer ask
- **Unresolved marketplace evidence** (Separate IDR evidence): Exact Indonesian Shopee item not established in this pass; Thai results excluded. Nafiri same-price page has contradictory stock markers

Sources: [effects/findings/2026-10-15-mooer-ge1000-li.md](MOOER.md#ge1000-li)<!-- historical-link:mooer-039 -->, [effects/shopee-multifx-6.md](../research-state.json)<!-- historical-link:mooer-040 -->. No legacy file was deleted.

### Preserved sixth Shopee expansion shared comparison

Historical2026-10-15 source wording. Current firmware-qualified findings retain precedence. Offers,old classifications and unknowns preserve their original context;this is not a new stock/specification verification.

- **Initial findings commit** (Individual commits): `3a4f00547cf493fc3f11936067e4e87990873547`
- **Follow-up correction** (Individual commits): Weight and port-summary disagreements retained

[Original shared source](../research-state.json)<!-- historical-link:mooer-041 -->,retained pending complete navigation/provenance audits.

## GS1000

<!-- firmware-pitch:MOOER::GS1000 begins -->
### Firmware and pitch audit — MOOER GS1000

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-01-16 (manufacturer overview index proxy). Official MOOER overview indexed 2025-01-16. Public launch proxy; first retail shipment unresolved. Index page creation in April is separate. [launch 1](https://www.effectsdatabase.com/model/mooer/gs1000) [launch 2](https://www.youtube.com/watch?v=xWFxq2uiq1k) |
| Firmware / latest verification | 1.3.0 — Located; latest status unverified. Both GS1000 firmware histories list the Studio 1.3.0 update dated July 28, 2026. The device payload was not independently checked. Cloud 2.0.0 is a mobile release dated December 21, and the December 23 listing timestamps do not establish a newer firmware version. The July 14 versus June 20 discrepancy concerns the older 1.2.7 release. [firmware 1](https://www.mooeraudio.com/Downloads_xq/7.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/5.html) |
| Firmware / release date | 2026-07-28 (day precision) |
| Firmware / release-to-update duration | 1.53 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Manual explicitly identifies Poly Shift as poly pitch shifting, ±1 octave; also Detune, Octave and Harmony. Poly classification applies to Poly Shift. Chinese 1.2.5 firmware notes fix transition noise and stepped pitch-pedal response; effectiveness not hardware-tested. [pitch 1](https://device.report/m/20328f54c51d8337935d5fb4a2ad9307be9c4b2c8e9326dd00493c888879eac6) [pitch 2](https://cn.mooeraudio.com/Downloads_xq/5.html) |
| Pitch / preset recall | 200 slots. SAVE stores the chain, on/off states, parameters, I/O and expression settings. Sub-Patch grouping documented; exact held-pedal recall untested. |
| Pitch / DSP resources | Fourteen chain positions allow repeated modules within DSP limits. Module presence reserves DSP regardless of bypass or settings; unavailable additions gray out. Total meter updates lag; near 100% risks transient clipping. No isolated Poly Shift percentage located. |
| Pitch / qualifications | Joint manufacturer GS1000/GS1000 Li manual body read on mirror. No hardware quality, latency or DSP measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-22 review date and original revision limits.

Earlier firmware evidence as of 2026-11-22 · English exact-model firmware changelog dates GS1000 1.3.0 and adds native NAM A2 Lite loading; A1 requires conversion. Chinese page lists the matching package/date. Payload not independently inspected. Uniform September upload times and Cloud/USB-driver versions are separate. Earlier 1.2.7 dates conflict: English July 14 versus Chinese June 20, 2026; latest 1.3.0 date agrees.

Sources checked:

- [GS1000 firmware and application downloads](https://www.mooeraudio.com/Downloads_xq/7.html) — MOOER Studio 1.3.0 adds native NAM A2 Lite and requires conversion for A1. The English page lists macOS 10.13+ and Windows 10+. Mobile Cloud 2.0.0 adds AI Preset 3.0. (checked 2027-01-01).
- [GS1000 regional firmware and app records](https://cn.mooeraudio.com/Downloads_xq/5.html) — Same firmware package and date, Windows 10+, but macOS 12.0+. December Cloud update listed separately. (checked 2027-01-01).
- [GS1000 official-video publication index](https://www.effectsdatabase.com/model/mooer/gs1000) — Official overview indexed 2025-01-16; page creation is later. (Exact-model index read).
- [MOOER GS1000 Official Overview Video](https://www.youtube.com/watch?v=xWFxq2uiq1k) — Exact overview linked from dated index. (Official-channel indexed identity and description read).
- [GS1000 English firmware downloads and notes](https://www.mooeraudio.com/Downloads_xq/7.html) — Device 1.3.0 dated 2026-07-28; native A2 Lite, converted A1. (Manufacturer exact-model changelog read).
- [GS1000 Chinese firmware downloads and notes](https://cn.mooeraudio.com/Downloads_xq/5.html) — 1.3.0 date agrees; 1.2.5 device section includes Poly Shift fixes; 1.2.7 date differs. (Manufacturer exact-model page read).
- [GS1000/GS1000 Li Owner’s Manual](https://device.report/m/20328f54c51d8337935d5fb4a2ad9307be9c4b2c8e9326dd00493c888879eac6) — Poly Shift range; 200 slots; SAVE; 14 positions; DSP reservation and Sub-Patch. (Manufacturer-authored extracted body read on mirror).

<!-- firmware-pitch:MOOER::GS1000 ends -->

<!-- model-images:MOOER::GS1000 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GS1000 powered-on top view**

[![MOOER GS1000 powered-on top view](images/mooer-gs1000-top-62916855bc21.png)](images/mooer-gs1000-top-62916855bc21.png)

[Image source](https://mooer.jp/products/mooer-gs1000). Straight overhead standard white GS1000 with illuminated power, HOME indicator, light strip and 50 A display. Screen shows a complete preset DSP reading of 15%; this is not an isolated pitch-shifter cost.

**MOOER GS1000 rear connections**

[![MOOER GS1000 rear connections](images/mooer-gs1000-rear-a5b4883bb978.jpg)](images/mooer-gs1000-rear-a5b4883bb978.jpg)

[Image source](https://mooer.jp/products/mooer-gs1000). Straight full rear panel: EXP, guitar input, combo MIC input, MIC GAIN and 48V switch, stereo FX LOOP SEND/RETURN, balanced L/R outputs, phones, USB-C, MIDI IN/OUT and DC inlet. No separate XLR output pair; the combo XLR is an input. Connector functions follow the labeled panel and manual, not connector shape alone.

</details>
<!-- model-images:MOOER::GS1000 ends -->


**Checked 2026-10-16; partial standard-model profile.** GS1000 uses an external supply; **GS1000 Li is a separate battery variant**, now recorded in its [own comparison](#gs1000-li). The manufacturer manual covers both and explicitly separates current rating and mass. Guitar/bass and independent live microphone processing qualify this model for all three instrument views; acoustic instrument mic+line use does not establish a dedicated acoustic simulator or vocal harmony. [Original manual][GS-M] and [regional exact-model product][GS-J].

### GS1000 — hardware, expression and display

| Field | Exact-model evidence |
|---|---|
| Built-in expression |**No** pedal in the complete control diagram; no built-in toe switch |
| External expression |One 6.35mm TRS EXP input for 10–100kΩ pedals; controls volume or multiple effect parameters, mappings saved per preset, global calibration. Pre/post master-volume placement. Separate external toe-switch connection not established |
| Rotary knobs |**3 total**: front MASTER and SELECT, rear MIC GAIN. SELECT also presses; do not count its push as a separate button |
| Footswitches |**4**, A–D; bank selection/tuner/Groove Station via pairs. Optional F4 wireless controller adds controls, not four extra switches on the unit |
| Buttons |**3** front menu buttons: HOME, SAVE, SAMPLING. Front power pushbutton and rear 48V toggle counted separately |
| Display |**5-inch color touchscreen**, original rendered color panel and regional specifications; resolution pixels unknown |
| Dimensions / weight |**240×161×67mm (L×W×H); 1.23kg**, standard unit; medium footprint. Li is 1.37kg, not this unit |
| Power / battery / USB |**DC 9V 2A center-negative**, supplied adapter. Standard version has no integrated operating battery; Li's 9V 3A adapter, 7.4V 4750mAh battery and conditional six-hour rating must not be copied here. USB-bus operation unknown |

Original PDF controls/rear pages (printed3–5) were read and rendered; front and rear diagrams were visually inspected. The filter appendix generically mentions a Toe switch function, but the dedicated external-pedal calibration/mapping chapter does not establish a separate toe input or switch implementation. That inconsistency stays unresolved rather than inventing a physical toe control. [Original manual][GS-M].

### GS1000 — processing, memory and sound

| Field | Evidence and limits |
|---|---|
| Simultaneous processing blocks |**14 effect positions**, seven in chain A and seven in B, DSP-limited; **11 categories**, not an 11-block ceiling. Repeated category instances supported except FX LOOP; merely bypassing a loaded module does not release its DSP resources |
| Routing architecture |Five templates: Serial, Dual, Split, Mix, Parallel. Independent input/output nodes, movable split/mix; dual chains can separately process instrument and microphone. Mix cannot precede split or share its position |
| Preset memory |**200 total**, 50 banks×4(A–D); editable/saveable. Empty presets exist; exact current factory-filled and reserved-user subsets unknown. Not200 factory + 200 user |
| Synth / acoustic / vocal |Pitch/harmony/ring modulation are listed; dedicated synth engine and acoustic simulator unverified in inspected appendix. Mic/line acoustic processing documented. Vocal harmony, autotune and formant engines unverified; live microphone multi-effects does not imply them |
| Scene / sub-patch control |**3 SubPatches per preset** with module states and parameter mappings, plus stomp/tap/single/multiple/A–B CTRL functions. F4 wireless/MIDI can extend control |
| Looper / drums |**480 seconds/8minutes stereo**, explicitly stated by the [Chinese exact-model page](https://cn.mooeraudio.com/product/94.html); overdub, undo/redo, auto-record threshold, independent levels, drum sync, count-in and loop import/export. Chinese page says56kits+4metronome; global prose56kits versus54kits+4bullet remains inconsistent. Exact current rhythm inventory unresolved |

Original appendix model-choice counts, not freely assignable block counts or a verified current total:

| Category | Original manufacturer's printed list |
|---|---|
| Dynamic |13: 10 compressor/limiter choices and 3 gate/reducer choices |
| Filter |13 wah/filter models, including envelope/talk and fixed low/high-pass/Q |
| Overdrive |35 drive/boost/fuzz choices |
| Amplifier |116 named entries: 52 Classic preamps + 28 Boutique preamps + 26 Boutique full amps + 10 Bass models; imported sample slots separate |
| Power amp |11 choices |
| Cabinet |25 Classic + 53 printed Boutique names + 10 Bass = 88 named entries. Boutique numbering runs 1–54 but skips 47; do not silently claim 54 listed names |
| Equalizer |9 in appendix including AI EQ Master; later v1.2.5 adds Graphic EQ. Full current inventory reconciliation pending |
| FX Loop |3 modes:loop, send-only, return-only; one loop module at a time |
| Modulation |30 base+3V2 choices, including Poly Shift, Harmony, Octave, Ring and 60sVibe/Double/StereoRotary |
| Delay |16 base+3V2 choices |
| Reverb |11 base+3V2 choices |

The specification says 350 models while the feature prose says more than 350; the visible appendix rows above total 354 with cabinet 47 absent. These are retained revision/count differences, not a silently normalized current total. Actual bass library includes Ampeg, Markbass, Aguilar and Darkglass-derived models and 10 bass cabinets, supporting bass membership without relying on a tone knob. [Original manual][GS-M].

**Effect trails:** per-module Trail and global SPILL-OVER are distinct. Between-preset trails require copying a preset and retaining the effect chain and delay/reverb model choices; they do not support arbitrary changes to chains or those models. SubPatch switching changes mapped parameters/status within one preset. AI EQ Master learns a played phrase against selected type/genre and stores its result per preset; it is not a NAM-format claim. [Original manual][GS-M].

### GS1000 — IR, NAM, capture and editing

| Field | Evidence and firmware qualification |
|---|---|
| User IR |**50 slots**, third-party WAV, 44.1kHz24bit, up to2048points in original specs. Broader source-rate/bit-depth conversion and simultaneous IR ceiling unknown |
| Proprietary samples |**120 MNRS positions**, 30 each for drive/preamp/full amp/cabinet. Onboard capture, desktop/cloud exchange; .GNR fordrive/preamp/fullamp and.GIR forcabinet. These are separate from 50 third-party IR slots |
| NAM |v1.3.0 dated 2026-07-28: **native A2 Lite**, **A1 converted**; AMP module only. Do not expand Lite to all A2 architectures. Pedal/head samples recommended in PREAMP SAMPLE, amp+cab in ENTIRE SAMPLE. Concurrency, fidelity and architecture-size restrictions unknown |
| Desktop editor |**MOOER Studio Windows 10+ and macOS 10.13+** on the English page. The Chinese page gives macOS 12.0+ and Windows 10+. The earlier manual specifies macOS 10.11+. Full parameter/chain editing, preset management, IR/GNR/GIR transfer, backup, loop audio import/export and firmware updates |
| Mobile software |Original MOOER Cloud supports iOS 11+/Android 5.0+ over Bluetooth for preset/sample upload/download; these are historical app requirements, not confirmed current minima. Cloud 2.0.0 (2026-12-21) adds AI Preset 3.0. Full mobile parameter editing remains unverified |
| Drivers / USB audio |Separate Windows ASIO driver; original Mac audio plug-and-play. **2in/2out, 24bit44.1–192kHz USB**, wet/dry channel selection, hardware/software monitor mix and reamp.192kHz USB support is separate from44.1kHz internal ADC and IR specs |

[Original manual][GS-M], [current GS1000 firmware/editor page][GS-F] and [Chinese regional version notes][GS-C]. No editor, firmware, driver or dependency was installed. The global and Chinese v1.2.7 dates differ (July 14 versus June 20); v1.3.0 native/converted distinction agrees. The earlier September 1 and newer December 23 listing timestamps are separate from the July 28 update.

### GS1000 — complete connections

| Field | Physical ports / function |
|---|---|
| Inputs |One 6.35mm mono GUITAR IN/INPUT L for guitar/bass; one 6.35mm/XLR MIC IN/INPUT R combo for microphone or instrument/line. Together can form stereo input. Rear mic gain up to 60dB; switchable **48V phantom** |
| Main outputs |Two 6.35mm L/R**balanced TRS** by rear connection chapter, rendered labeling andglobal product. Japanese specification list calls them unbalanced; balanced claim is corroborated, conflict retained. TS cables provide unbalanced operation. **No XLR main outputs** |
| FX loop |One 6.35mm stereo TRS SEND andone RETURN, unbalanced stereo; TRS-to-dualTS breakout for stereo external effects. Serial/parallel, send/return levels, movable positions, four-cable/extended-I/O configurations |
| Headphones / auxiliary |3.5mm stereo PHONES. No separate analog AUX input in complete rear inventory; Bluetooth audio for accompaniment |
| Control / data |6.35mm TRS EXP; single 3.5mm TRS MIDI port configured **IN or OUT**, not two concurrent physical ports; USB-C for USB MIDI, audio, editor/data; wireless F4 support |
| Supply |DC input; front power pushbutton; rear 48Vtoggle. No speaker-power output |

The manual explicitly shows instrument and microphone entering independently processed chains. This establishes live mic-path membership in ALL-VOCAL without claiming a specialized singer harmony engine. [Original manual][GS-M] and [regional product][GS-J].

### GS1000 — separate IDR asking evidence

| Price class | Amount | Exact offer and qualifications |
|---|---:|---|
| Retail indexed standard hardware ask |**Rp6.888.000** |[Nafiri Music Store, shop96878449/item25445636952](https://shopee.co.id/Mooer-GS1000-Intelligent-Amp-Profiling-Processor-Multi-Effects-Pedal-i.96878449.25445636952), checked 2026-10-16. Indexed/directly retrieved text has 29 June delivery and seller Jakarta Utara; cached timing, not live checkout stock |
| Condition-verified used offer |**?** |No exact qualified used offer found in targeted bekas/second searches; no inferred discount |

Selected condition, variant, bundle, warranty, voucher, shipping and seller authenticity remain unverified. A separate list page shows Rp6.500.000 now and Rp6.120.000 in another cached page, but without a resolved item/seller/variation those are **not accepted offers or a retail range**. Acrylic covers, preset packs and unrelated items were excluded. Li pricing is not standard-model pricing.

### GS1000 — sources and outstanding fields

[GS-M]: https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf
[GS-J]: https://mooer.jp/products/mooer-gs1000
[GS-F]: https://www.mooeraudio.com/Downloads_xq/7.html
[GS-C]: https://cn.mooeraudio.com/Downloads_xq/5.html

- [Original manufacturer GS1000/GS1000 Li manual][GS-M], mirrored by RockBoard, 97 PDFpages:cover/model identity checked; printed 3–5 controls/ports, 10–17 architecture, 27–34 SubPatch/EXP, 40–43 sampling, 46–51 Groove/USB, 66–67 trails, 69–74 software/import, 76–77 specs, 78–92 effect appendix. No mirror-generated FAQ used.
- [Official global product](https://www.mooeraudio.com/products/219.html):multiple duplicated marketing sections and drum-count conflict retained. Local HTML retrieval returned 403; web tool access worked, original PDF mirror retrieval/rendering worked.
- [Official Japanese standard-model product][GS-J] and[series comparison](https://mooer.jp/pages/mooer-ge):explicit color, external-only expression, bass and acoustic mic/line use; regional unbalanced output conflict disclosed.
- [Current exact-model software/firmware][GS-F] and[regional Chinese notes][GS-C]:native A2 Lite versus converted A1, current desktop requirements, dated changes.

Remaining:current complete category inventory and drum count; factory-filled memory subset; pixel resolution; external toe function; USB power; IR source conversion/concurrency; NAM architecture/concurrency/fidelity; full mobile editor scope; qualified used/retail stock. This model is partial, not fully verified.

### GS1000 — reset scope and wireless-controller limit

Checked 2026-10-18 against the [original manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf), printed pp59,68; shared manual explicitly distinguishes standard/Li elsewhere. No reset, pairing or installation performed.

| Field | Verified behavior / qualification |
|---|---|
| Memory / selective factory reset | Separate selections restore **Presets**, **Global Settings**, **MNRS/IRS**, or **Looper audio**. Preset reset deletes created/imported sounds; sample reset deletes imported MNRS, GIR and IR data; loop reset deletes recordings. Global reset includes MIDI mappings, USB audio settings and trails. This is not a single settings-only operation. |
| I/O / wireless footswitch ceiling | **Only one F4 wireless footswitch can connect at a time.** Pairing is required initially or after factory reset; previously paired devices reconnect automatically when powered and in range. This limit does not establish the Bluetooth-audio connection ceiling. |

Fresh Shopee GS1000-Li searches established no exact Li hardware offer. The existing Nafiri standard item96878449/25445636952 and unresolved list-page amounts repeated; no new model or current-stock claim. The [manufacturer shared product page](https://www.mooeraudio.com/products/219.html) confirms Li exists, but product existence alone is not exact Shopee availability.

### GS1000 — dated firmware and Cloud changes

Checked 2026-10-18 against [global release notes](https://www.mooeraudio.com/Downloads_xq/7.html) and [Chinese release notes](https://cn.mooeraudio.com/Downloads_xq/5.html). Listed releases are not proof of an offered unit’s installed version; nothing downloaded.

| Field | Revision-qualified finding |
|---|---|
| Editor / Cloud NAM handling | Chinese **Cloud1.6.1,2026-07-28** adds NAM-A2 file handling for GS1000/GE1000. This does not establish full mobile parameter editing or expand hardware native support beyond A2 Lite. Cloud1.7.0’s stem pan/transpose/speed features are app functions, not new pedal effect blocks. |
| Processing / v1.2.5 fixes | **2026-04-23** notes fix low-B tuner recognition, Poly Shift transition noise/pedal stepping, and a 3 Band Compressor threshold fault causing freezes, missing output or sustained noise. Notes also correct Group Mode pedal changes affecting scene values. Not an independent stability test. |
| I/O / versioned fixes | **v1.2.3** fixes brief dropout during preset changes with Bluetooth/USB playback; **v1.2.7** fixes balanced-output issues without specifying their electrical cause. Neither proves arbitrary gapless switching or resolves the regional output wording conflict. |

### GS1000 — loop synchronization and reamp routing

Checked 2026-10-18 against the [original manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf), printed pp47–51.

| Field | Verified behavior / qualification |
|---|---|
| Looper / synchronization boundary | DRUM SYNC uses a one-bar count-in, except when AUTO REC is active or drums are already playing. The first loop is rounded to whole measures: a remainder below half a bar is discarded; above half a bar recording continues to the next bar. Exactly-half behavior is not specified. |
| Looper / leaving the screen | Closing Groove Station **does not stop playing loops or drums**. Reopen it to stop them; F4 can separately control DRUM ON/OFF. Screen exit is not storage or power-cycle persistence evidence. |
| I/O / reamp input persistence | Reamp requires **serial chain mode** and fixes the input source to **USB** until Normal mode is restored. The manual warns it can boot again in Reamp mode, leaving the guitar input silent. Return to Normal after reamping; this is routing behavior, not hardware failure or USB bus-power evidence. |

Loop import/export is documented elsewhere, but no supported loop-audio format was established in these inspected instructions. The existing IR WAV format must not be reused as a looper-file specification.

### GS1000 — electrical interface limits

Checked 2026-10-18 against the [original manufacturer manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf), printed pp76–77. Manufacturer ratings, not independent measurements.

| Field | Published specification / qualification |
|---|---|
| I/O / input electrical limits | Guitar and RETURN: **1 MΩ, maximum +10 dBu**. Microphone combo: **2.4 kΩ**; its **+10 dBu** maximum is explicitly qualified for the **quarter-inch input**, not established for XLR. |
| I/O / output electrical limits | Main outputs: **600 Ω, maximum +16 dBu**. SEND: **510 Ω, maximum +12 dBu**. PHONES: **6 Ω, maximum +16 dBu**. Output impedance is not a recommended headphone-load rating. |
| I/O / converter ratings | ADC: **24-bit/44.1 kHz**, dynamic range **114 dB**. DAC: dynamic range **115 dB**, signal-to-noise **115 dB**. Both list **20 Hz–20 kHz, +0/−1 dB** response. The manual does not state the measurement weighting here; USB rates remain separate. |

### GS1000 — looper controls and save scope

Checked2026-10-18 against the [original manufacturer shared manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf), printedpp22,25,28–29,47,72. Standard/Li identity retained; no hardware operation ordownload.

| Field | Verified behavior / qualification |
|---|---|
| Looper / undo and deletion | FootswitchA cyclesREC/PLAY/DUB; holdUNDO,holdagainREDO after multiple layers. FootswitchB tapstops,holddeletes the entire recording. Undo is not full deletion. |
| Memory / manual save | Preset changes lose unsaved edits; CTRL assignments,SubPatch mappings andexpression edits require saving the preset. Globalpedal calibration is separate. |
| Controls / CTRL priority | GlobalPreferences selects SUBPATCH orSTOMPBOX as the mode entered onaccessingCTRL. This is entry-mode preference,not a fourthSubPatch orautomatic preset save. |
| Editor / backup scope | Backup instructions explicitly include presets,loadedGNR/GIR/IR andglobalsettings. Looperaudio is not enumerated there; do not assume this backup preserves loops. Separate loop import/export exists; format andpower-offpersistence remain unverified. |

Discovery: exact Shopee GE200Plus/GE300Lite/GS1000Li queries didnot establish a new hardware offer. Item28713236/25889306838 is a GE200preset pack; list-page GS1000amounts remain unresolved,not exact offers. No catalogue count change.

### GS1000 — regional stereo-loop and rhythm claims

Checked2026-10-18. The [Chinese manufacturer GS1000/GS1000Li page](https://cn.mooeraudio.com/product/94.html) explicitly labels **480seconds stereo recording**, unlimited overdubs,automatic detection andundo. This supports channel/duration wording for the shared series; no half-duration mono/stereo rule inferred.

The same page labels the launch library **56 drum kits +4 metronome sounds**. The [global page](https://www.mooeraudio.com/products/219.html) instead combines56-kit prose with54kits+4metronome bullets. Preserve all claims; no dated firmware inventory establishes whether these are revision changes orcopy errors. No current exact kit count certified.


### GS1000 — expression-volume audit, 2026-10-19

**Per-preset mode,not guaranteed global assignment.** [Original shared GS1000/GS1000Li manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf), printed pp30–34,66: volume is the default pedal mode,but **volume/expression choice is saved per preset**. Global calibration andPre/Post placement do not override that choice. Pre precedes effects andpreserves tails;Post follows effects anddocuments full mute at minimum. Volume min/max adjustable;OFF disables volume despite main-view icon. Exact numeric sweep,range-storage scope,held-position recall,bypass,headphone andrecorded-loop coverage remain unverified. Bank pairs A+B/C+D plusA–D select presets;general sequential down/up unverified.

The inspected97-page manufacturer body names both variants;this audit applies to standardGS1000 anddoesnot transferLi battery/mass. Text inspection only,no new image inspection ordevice test. Existing240×161mm horizontal envelope exceeds preference in either orientation. [Own firmware notes](https://www.mooeraudio.com/Downloads_xq/7.html) describeV1.2.5 pedal-curve improvements,not a global-mode override. Installed revision unverified.

**Exact Shopee offer found2026-10-19:** [Nafiri Music Store shop96878449/item25445636952](https://shopee.co.id/Mooer-GS1000-Intelligent-Amp-Profiling-Processor-Multi-Effects-Pedal-i.96878449.25445636952), **Rp6.888.000**. Cached search says29June delivery;reopened cached body saysToday. Neither establishes current stock/checkout. Title namesstandardGS1000;condition,bundle,warranty,shipping andused offer remain unknown. Late-delivery voucher uptoRp10.000 isnot deducted. Older list-page amounts remain unresolved andarenot combined into a range.

## GS1000 Li

<!-- firmware-pitch:MOOER::GS1000 Li begins -->
### Firmware and pitch audit — MOOER GS1000 Li

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025 (regional release year global first unresolved). Manufacturer regional news dates Japanese GS1000 Li sales to 2025-10-01. Year is a documented availability bound; first worldwide launch/shipment remains unresolved. The standard GS1000 Japanese date is separate. [launch 1](https://mooer.jp/pages/news) |
| Firmware / latest verification | Not verified — Unverified. Joint product/manual establish the Li edition and an editor-based device-update procedure. Current download page names GS1000, listing device 1.3.0 dated 2026-07-28, but does not explicitly establish Li compatibility; no Li-specific latest payload/version/date confirmed. Neither shared hardware documentation nor Cloud/driver versions prove firmware interchangeability. Release span therefore not calculated. [firmware 1](https://www.mooeraudio.com/Downloads_xq/7.html) [firmware 2](https://device.report/m/20328f54c51d8337935d5fb4a2ad9307be9c4b2c8e9326dd00493c888879eac6) [firmware 3](https://www.mooeraudio.com/products/219.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Shared GS1000/GS1000 Li manufacturer manual explicitly calls Poly Shift polyphonic and gives ±1 octave. Also Detune, Octave and Harmony; their presence does not extend that classification to every algorithm. [pitch 1](https://device.report/m/20328f54c51d8337935d5fb4a2ad9307be9c4b2c8e9326dd00493c888879eac6) |
| Pitch / preset recall | 200 editable slots; SAVE retains the chain, module states/parameters, I/O and expression settings. Sub-Patch grouping documented. Held-pedal recall untested. |
| Pitch / DSP resources | Fourteen chain positions, repeated modules within available DSP. A module reserves resources even bypassed, independently of parameter settings. Insufficient-capacity additions gray out; total meter may lag. No isolated Poly Shift percentage located. |
| Pitch / qualifications | Manufacturer manual names both editions; Li firmware-specific Poly Shift fixes and native NAM support remain unverified. No hardware measurements. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Japan release news](https://mooer.jp/pages/news) — GS1000 Li Japanese sales 2025-10-01; does not establish worldwide first release. (Manufacturer regional dated entries read).
- [GS1000/GS1000 Li manufacturer product](https://www.mooeraudio.com/products/219.html) — Explicitly distinguishes standard and rechargeable Li editions. (Joint manufacturer product body read).
- [GS1000 firmware and software downloads](https://www.mooeraudio.com/Downloads_xq/7.html) — GS1000 device 1.3.0 dated July 28, 2026; Li not named. Cloud and USB driver separate. (Current manufacturer changelog read).
- [GS1000/GS1000 Li Owner’s Manual](https://device.report/m/20328f54c51d8337935d5fb4a2ad9307be9c4b2c8e9326dd00493c888879eac6) — Both editions; Poly Shift ±1 octave; 200 slots; SAVE, DSP allocation and editor device update. (Manufacturer-authored shared manual body read on mirror).

<!-- firmware-pitch:MOOER::GS1000 Li ends -->

<!-- model-images:MOOER::GS1000 Li begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER GS1000 Li powered-on top view**

[![MOOER GS1000 Li powered-on top view](images/mooer-gs1000-li-top-9d07aab33e25.jpg)](images/mooer-gs1000-li-top-9d07aab33e25.jpg)

[Image source](https://mooer.jp/products/mooer-gs1000-li). Straight overhead black/orange GS1000 Li, Li badge, illuminated 50 A screen, HOME indicator and ambient strip. The pictured 40% battery and 15% whole-preset DSP readings are illustrative, not measured runtime or isolated pitch DSP cost.

**MOOER GS1000 Li rear ports**

[![MOOER GS1000 Li rear ports](images/mooer-gs1000-li-rear-984ba8c60288.jpg)](images/mooer-gs1000-li-rear-984ba8c60288.jpg)

[Image source](https://mooer.jp/products/mooer-gs1000-li). Full straight rear view: EXP, guitar input, combo MIC input, MIC GAIN, 48V switch, stereo FX LOOP SEND/RETURN, balanced L/R outputs, phones, USB-C, MIDI IN/OUT and DC 9V 3A center-negative marking. Combo XLR is an input, not an additional output.

</details>
<!-- model-images:MOOER::GS1000 Li ends -->


<!-- comparison evidence begins -->

Checked 2026-10-18. Battery edition, distinct from standard GS1000. Partial record. Shared manufacturer manual explicitly covers both and separates power/mass; not an inference from a sibling. [Shared manual][GSL-M];[manufacturer editions][GSL-P].

| Field | Exact-model evidence / gaps |
|---|---|
| Instrument / expression | Guitar/bass plus independent live microphone processing in the shared manual. No built-in pedal; external TRS EXP10–100kΩ. Separate toe functionality unknown. [Manual pp3–5][GSL-M] |
| K/F/B | **3 /4 /3**: MASTER, SELECT, rear MIC GAIN; A–D; HOME, SAVE, SAMPLING. SELECT push, power and 48V toggle separate. Text inventory; Li visual audit pending. [Manual pp3–5][GSL-M] |
| Display | **5-inch touchscreen** ; pixel resolution/color specification unverified for this record. [Manufacturer][GSL-P] |
| Dimensions / weight | **240×161×67mm L×W×H;1.37kg**. Standard 1.23 kg is not assigned here. [Manual p77][GSL-M] |
| Processing / choices | Shared architecture: 14 positions(7+7),DSP-limited, 11 categories. Dated appendix counts:DYN13,FILTER13,OD35,AMP116,POWER11,CAB88,EQ9,FXLOOP3,MOD33,DLY19,RVB14=354 listed versus 350 in the specifications. Firmware inventory reconciliation pending. [Shared library audit](#gs1000);[Manual][GSL-M] |
| Factory / user memory | **200 slots(50×4)**,editable;factory-filled/user-reserved subsets unknown. [Manual p76][GSL-M] |
| Synth / acoustic / vocal | Bass amp/cab library and mic processing documented;dedicated synth,acoustic body simulation,vocal harmony/autotune unverified. [Shared manual][GSL-M] |
| I/O | Guitar input;XLR/quarter-inch mic combo with 48V;balanced TRS L/R;stereo TRS SEND/RETURN;3.5 mm PHONES;EXP;single 3.5 mm MIDI IN-or-OUT;USB-C;DC input. No separate AUX listed; Bluetooth audio. **USB audio: 2-in/2-out, up to 192 kHz; USB MIDI and preset management** are explicitly listed on the shared GS1000/GS1000 Li [manufacturer page](https://www.mooeraudio.com/products/219.html). [Shared product][GSL-P];[Manual p5][GSL-M] |
| Power / battery / USB | **9V DC 3A center-negative supply**;battery**7.4 V, 4750 mAh, 35.15 Wh**. About 6 h at 25°C with screen and ambient brightness at 50%; about 2.5 h charging with the original adapter and unit off. Li-only charging light mode can animate the top bar while switched off and charging (manual p64). Actual draw, barrel size and USB power unknown. [Manual p77][GSL-M] |
| IR / NAM / capture | **50 user IR slots**,WAV44.1kHz24-bit≤2048points;**120 MNRS slots**,four capture types. Li-specific firmware/native NAM applicability not independently established; do not copy standard firmware claims automatically. The [GS1000 V1.3.0 notes](https://cn.mooeraudio.com/Downloads_xq/5.html), dated 2026-07-28, distinguish native A2 Lite from converted A1, but do not explicitly name Li. [Manual pp2,76][GSL-M] |
| Editor / software | Shared manual: MOOER Studio Windows10+/Mac10.11+;exact current Li version/minima unknown. The [current Chinese GS1000 support page](https://cn.mooeraudio.com/Downloads_xq/5.html) lists Windows 10+/macOS 10.13+, MOOER Studio V1.3.0 and a separate USB audio driver V5.70.0, but names GS1000 only. This is a revision/platform discrepancy and a Li applicability gap, not proof that the older shared-manual Mac 10.11 minimum still applies to current Li software. Cloud mobile exchange differs from a full parameter editor;driver/platform details pending. [Manual p69][GSL-M] |
| Looper / drums / live | **480 seconds stereo**,overdubs,undo,sync;3 SubPatches. Chinese 56 kits + 4 metronomes conflicts with global 54 + 4 bullet / 56 prose; current count unknown. [Chinese product][GSL-P];[global](https://www.mooeraudio.com/products/219.html) |
| Used IDR / new IDR | **Unknown / unknown**. Exact Shopee GS1000Li/GS1000 Li searches on 2026-10-18 produced no exact Li hardware item. Standard GS1000 list amounts/accessories excluded. Not proof of unavailability. Condition,stock,region,bundle,warranty,voucher,checkout unknown. |
| Routing / tails | Shared manual pp66–67: module bypass tails require its Trail setting; preset spillover requires global SPILL-OVER and matching effect chains and delay/reverb models. Changing those chains/models is excluded. External volume defaults to Post, where heel-down mutes the whole chain; Pre preserves downstream delay/reverb decay. [Manual][GSL-M] |
| Memory / reset retention | Shared manual p68 offers separate resets for presets, global settings, MNRS/IR data and looper recordings. Preset reset deletes custom/imported sounds; sample reset deletes imported MNRS/GIR/IR; looper reset deletes recordings. These are reset scopes, not additional memory banks. [Manual][GSL-M] |

Shared software/library/routing evidence is expanded in [standard GS1000](#gs1000); Li differences above take precedence. No software, firmware, dependency or PDF downloaded; no hardware operation performed.

<!-- comparison evidence ends -->

[GSL-M]: https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_GS1000_Manual_EN.pdf
[GSL-P]: https://cn.mooeraudio.com/product/94.html

### GS1000 Li — preset mode versus global placement

Checked2026-10-28 using the manufacturer-authored shared GS1000/GS1000 Li [manual][GSL-M],whose cover names both editions,printedpp31–34,66. Volume/expression mode and assignments must be stored per preset;calibration is global. **PER PATCH**,not a verified universal volume override. Volume minimum/maximum and enable switch are provided. Global Pre/Post sets placement,not per-preset mode:Pre preserves downstream tails;Post can mute the chain at minimum. Recall,bypass,headphone andrecorded-loop attenuation remain unverified. Dedicated phones documented separately. 161W×240Dmm fails preference in either orientation;no standard-edition mass orfirmware transferred. Onboard A–D preset selection does not by itself prove sequential down/up.

## Ocean Machine II

<!-- firmware-pitch:MOOER::Ocean Machine II begins -->
### Firmware and pitch audit — MOOER Ocean Machine II

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-09-10 (manufacturer press release availability). Manufacturer press release reproduced by Premier Guitar on September 12 explicitly states worldwide dealer/distributor availability on September 10, 2024; this is not the original 2017 Ocean Machine. Manufacturer-linked Mooer Japan release calendar independently lists September 10, 2024 for the II Japanese launch. [launch 1](https://www.premierguitar.com/news/mooer) [launch 2](https://mooer.jp/pages/news) |
| Firmware / latest verification | Not verified — Unverified. II supports USB-C firmware updates, but no exact-II current firmware version/date was located. Original Ocean Machine OM_FW1.1.1 (2018-09-20) is not II firmware. V2.7-20240417 printed in the II manual is a document revision, not an installed firmware version. Reset screen displays the installed version; updates reset presets/settings. [firmware 1](https://www.mooeraudio.com/products/206.html) [firmware 2](https://www.mooeraudio.com/companyfile/Ocean-Machine-Downloads-139.html) [firmware 3](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Rainbow and Crystal are pitch-based Delay A algorithms; reverb also offers shimmer. These ambient effects do not establish a dedicated whole-guitar transposer, selectable interval range, or chord-safe polyphonic tracking. [pitch 1](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf) [pitch 2](https://mooer.jp/products/mooer-ocean-machine-ii) |
| Pitch / preset recall | 24 writable presets in eight banks of three; STORE saves edited settings, including the selected effect configuration. |
| Pitch / DSP resources | Two independent delay engines plus one reverb engine, configurable in series/parallel; looper is serial only. Pitch delays occupy a Delay A algorithm choice. No isolated pitch DSP percentage, CPU meter reading, or independent pitch block cost is documented. |
| Pitch / qualifications | Do not treat shimmer or pitched repeats as evidence of polyphonic dry-signal transposition. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Mooer and Devin Townsend Launch the Ocean Machine II](https://www.premierguitar.com/news/mooer) — Explicit worldwide availability date September 10, 2024. (Manufacturer press release reproduced by Premier Guitar, September 12, 2024; checked 2026-11-22).
- [MOOER Ocean Machine II product](https://www.mooeraudio.com/products/206.html) — Exact II hardware, dual independent delays, reverb/shimmer, 24 presets and USB-C firmware update support; no current firmware version/date. (Manufacturer page checked 2026-11-22).
- [MOOER Ocean Machine Downloads](https://www.mooeraudio.com/companyfile/Ocean-Machine-Downloads-139.html) — Original Ocean Machine OM_FW1.1.1, dated September 20, 2018; predates II and excluded from II firmware field. (Manufacturer download page checked 2026-11-22).
- [MOOER Ocean Machine II owner manual, V2.7-20240417](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf) — Printed p6 lists Rainbow/Crystal pitch delays; 24 preset STORE procedure, serial/parallel engine routing and serial-only looper; p26 describes USB-C firmware update, Reset version screen and settings reset. Manual revision is not firmware; no polyphony or DSP percentage. (Manufacturer-authored PDF mirror; cover/body identify II despite host P2 metadata; checked 2026-11-22).
- [Mooer Japan Ocean Machine II](https://mooer.jp/products/mooer-ocean-machine-ii) — Exact II pitch-delay descriptions, reverb/shimmer, independent dual delays, routing and 24 presets corroborate manual. (Manufacturer-linked Japanese distributor product page checked 2026-11-22).
- [Mooer Japan official release calendar](https://mooer.jp/pages/news) — Ocean Machine II is listed as released September 10, 2024, corroborating the worldwide availability date in the manufacturer press release. (Manufacturer-linked Japanese distributor release list checked 2026-11-22).

<!-- firmware-pitch:MOOER::Ocean Machine II ends -->

<!-- model-images:MOOER::Ocean Machine II begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Ocean Machine II — top controls**

[![Ocean Machine II — top controls](images/mooer-ocean-machine-ii-top-0c2534c32abd.jpg)](images/mooer-ocean-machine-ii-top-0c2534c32abd.jpg)

[Image source](https://mooer.jp/products/mooer-ocean-machine-ii). Visually inspected exact-II overhead product image: LCD shows the Ocean Machine II startup logo and three illuminated footswitch rings. Manufacturer-linked promotional image; physical powered operation is not independently tested.

**Ocean Machine II — rear connections**

[![Ocean Machine II — rear connections](images/mooer-ocean-machine-ii-rear-dd8fb893f622.jpg)](images/mooer-ocean-machine-ii-rear-dd8fb893f622.jpg)

[Image source](https://mooer.jp/products/mooer-ocean-machine-ii). Visually inspected straight rear view: EXP, stereo input/output, MIDI Thru/In, USB-C and 9V 500mA center-negative DC labels are visible.

</details>
<!-- model-images:MOOER::Ocean Machine II ends -->


Checked 2026-10-18; partial active guitar multi-effects record. Original Ocean Machine is a distinct revision.

[Exact Shopee hardware offer](https://shopee.co.id/Mooer-Ocean-Machine-II-Devin-Townsend-Signature-Dual-Delay-Reverb-Pedal-i.96878449.44405143297): Nafiri Music Store, shop96878449/item44405143297, Kota Jakarta Utara; **Rp4.096.000**, two-month cached body. Condition, stock, bundle and warranty unverified. Relative delivery promise is not stock proof; Rp10.000 late-arrival compensation is not a purchase discount.

[MOOER product](https://www.mooeraudio.com/products/206.html) documents independent dual delays plus reverb and configurable serial/parallel routing: evidence for multi-effects eligibility. It advertises 12 knobs, three footswitches, external TRS expression, 24 presets/eight banks, 120-second looper, stereo I/O, MIDI In/Thru and USB-C firmware updates. Published body:215×127×56mm,1.1kg,9VDC. USB audio/power, display diagonal/color/touch, separate buttons, factory/user split, polarity/current, synth/acoustic, IR/NAM/captures and editor remain unresolved. The initial discovery gaps below are superseded where the subsequent manual audit resolves them; bass suitability remains unclassified.

### Ocean Machine II — original manual audit

[Manufacturer-authored manual, mirrored PDF](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf), 29 PDF pages, V2.7-20240417. Cover/body identify Ocean Machine II despite host metadata saying P2. Read original text, not generated FAQs. [Alternate manual specifications](https://www.manualslib.com/manual/3603090/Mooer-Ocean-Machine-Ii.html?page=26) corroborate interfaces/power. No visual panel inspection claimed.

| Field | Finding / qualification |
|---|---|
| Expression | No built-in pedal in full control inventory; external TRS EXP,10–50kΩ. Global parameter assignment with heel minimum and heel/toe calibration. Toe-switch support unverified. |
| Physical controls / K/F/B | **16 rotary /3 footswitches /4 buttons**, text-derived:12 parameter knobs+Menu+Reverb/DelayA/DelayB selectors;REV/A/B;Home/Setting/Store/Looper. Encoder press counted once. Published12-knob shorthand counts parameter knobs only. |
| Display | LCD; color indicated by manual's blue/red selection frames. Diagonal andtouch unverified. |
| Dimensions / mass | 215L×127W×56H mm;1.1kg. |
| Processing / simultaneous | Two independently switchable delay modules plus reverb,with looper/globalEQ. Reorderable serial/parallel effects;looper serial only. Nine choices per delay,15 distinct delay algorithms across both;9reverbs+shimmer. Delays0–2s. |
| Processing / category choices | Manual printed pp.6–7: **Delay A:** Digital, Analog, Tape, Echo, Liquid, Rainbow, Crystal, Low-Bit, Fuzzy. **Delay B:** Digital, Analog, Tape, Real, Dyna, Galaxy, Mod, Tri-Mod, Mod-Inv. **Reverb:** Room, Hall, Plate, Ds-Verb, FL-Verb, Filter, Reverse, Spring, Mod. Digital/Analog/Tape overlap across delays, hence 18 selections but15 distinct delay types. [Original manual](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf). |
| Memory / factory / user | **24 writable slots, 8 banks × 3**. [MOOER China](https://cn.mooeraudio.com/product/86.html) explicitly confirms included Devin Townsend presets; factory-filled count remains unresolved. Unsaved edits are lost on preset change. |
| Synth / acoustic | Pitch/modulation delay textures are not proof of dedicated synth/acoustic simulation;both unresolved. Bass membership unclassified. |
| I/O / audio | Stereo¼-inch TS inputs1MΩ/outputs100Ω;TRS EXP;5-pin MIDI In/Thru;DC;USB-C. No dedicated headphones orsend/return infull rear inventory;amplifier-loop use employs mainI/O. 24bit/44.1kHz. |
| Power / battery / USB | **9VDC center-negative,500mA adapter rating**;measured draw unresolved. Battery/USB-powered operation unverified. |
| IR / NAM / captures | Loading IR,nativeNAM,convertedNAM andproprietary captures unverified. |
| Editor / platforms | USB-C firmware updater documented;full editor,OS support,USB audio/MIDI unverified. Updates reset presets/settings. |
| Looper / drums | 120s,overdub,half-speed,reverse;movable chain position. Drums unverified. Product advertises undo/redo,but inspected manual's operation does not establish controls forit. |
| Live / routing | Play/Patch modes;Patch tap requires optionalF4. DSP-only trails;mono-in/stereo-out forcesDSPbypass. Merge preserves tails overeffect/preset changes. Scenes unverified. |
| Price / condition-unverified IDR | **Rp4.096.000** — [Nafiri Music Store,shop96878449/item44405143297](https://shopee.co.id/Mooer-Ocean-Machine-II-Devin-Townsend-Signature-Dual-Delay-Reverb-Pedal-i.96878449.44405143297),Kota Jakarta Utara;checked2026-10-18,two-month cached body. Condition/stock/bundle/warranty unverified;late-delivery compensation not purchase discount. |
| Price / new IDR | No condition-verified new offer established. |
| Price / used IDR | Unverified;no separate used offer established. |

Remaining:visual corroboration,diagonal/touch,factory fill,actual draw,battery/USB capabilities,editorOS,loading formats,undo/redo revision andfresh stock/condition. Product/manual are revision-qualified;none were run ordownloaded.

### Ocean Machine II — global expression scope and footprint

Checked 2026-10-28 against the same manufacturer-authored V2.7-20240417 [manual](https://manuals.plus/m/cf9989c8f66e3263a8a62903b0f180f428d853ad786400f9921e4b3cb47d8d83_optim.pdf), printed pp.19–21,23 and top-panel inventory. EXP target selection explicitly applies globally, independently of presets; this is stronger evidence than calibration alone. However, the readable text does not enumerate every selectable target or establish an input/output-volume target. **Global volume remains unverified.** Separate global IN/OUT level controls do not prove EXP assignment to those controls.

Heel minimum is adjustable in percent; calibration measures both endpoints. Adjustable toe maximum, volume placement, preset-position recall, bypass attenuation and recorded-loop coverage remain unknown. DSP trails and Merge settings do not establish pedal attenuation of tails. The complete rear inventory has no dedicated headphone socket. Patch mode provides onboard A=preset down and B=preset up. Published 215L×127W mm means 127W×215D; rotating gives215W×127D: neither meets200W×140D. TRS10–50kΩ compatibility does not establish tip/ring wiring for an unidentified M-VAVE pedal.

Further original-manual check (printed pp.11,15,18,25): **Master Mix is wet/dry balance; zero retains dry audio**, so it cannot establish silence at heel. Looper playback level is independent of Master Mix. MIDI separately lists Input Level CC42 and Output Level CC43 (0–100), Expression selection CC34 (0–19), and Min Value CC35 (0–100); these do not identify the analog EXP target list. Preset down/up applies specifically in **Preset Selection** screen: hold A/B to scroll; selecting also exits bypass. In **Patch Detail**, A/B toggle delays instead. No hardware tested.

## Ocean Machine original

<!-- firmware-pitch:MOOER::Ocean Machine original begins -->
### Firmware and pitch audit — MOOER Ocean Machine original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2017 (manufacturer retrospective release year). Manufacturer II introduction identifies the original as a 2017 release. Earlier trade-show prototypes do not establish retail availability; exact first shipping day unresolved. [launch 1](https://www.mooeraudio.com/products/206.html) |
| Firmware / latest verification | 1.1.1 — Latest verified. Current exact-original product/download pages offer OM_FW1.1.1. Actual initial release date unresolved: download metadata says 2018-09-20; Chinese news index associates 2018-05-08 with the same version; update instructions name a 20170721-prefixed archive. These are not interchangeable release dates. The updater uses an external USB-MIDI interface, not direct USB-C. Current news specifies Windows-only updater support. [firmware 1](https://www.mooeraudio.com/product/Ocean-Machine--53.html) [firmware 2](https://www.mooeraudio.com/companyfile/Ocean-Machine-Downloads-139.html) [firmware 3](https://cn.mooeraudio.com/news/%E9%AD%94%E8%80%B3Ocean-Machine%E7%AC%AC%E4%B8%80%E7%89%88%E5%9B%BA%E4%BB%B6%E6%9B%B4%E6%96%B0%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83%EF%BC%81-239.html) [firmware 4](https://cn.mooeraudio.com/bews/p-60-12.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Delay A Rainbow and Crystal are pitch-delay algorithms; reverb has shimmer. No dedicated dry-signal transposer, interval range or polyphonic/monophonic tracking specification verified. [pitch 1](https://medias.audiofanzine.com/files/mooer-ocean-machine-manual-480472.pdf) [pitch 2](https://www.mooeraudio.com/product/Ocean-Machine--53.html) |
| Pitch / preset recall | 24 writable preset spaces (eight banks of three). Patch mode recalls stored effects; global expression assignment is independent of the preset. |
| Pitch / DSP resources | Two independent delays plus reverb with programmable order; pitch delay replaces the selected Delay A algorithm. No measured or published isolated pitch DSP percentage, CPU cost or general arbitrary-block ceiling found. |
| Pitch / qualifications | Ambient pitch/shimmer does not establish polyphonic whole-guitar retuning. Firmware 1.1.1 adds configurable MIDI channels, custom PC mapping and MIDI freeze; this qualifies the older manual channel-1-only statement. MIDI Thru forwarding remains distinct from generated controller transmission. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Ocean Machine II introduction](https://www.mooeraudio.com/products/206.html) — Explicitly dates original Ocean Machine release to 2017; used only for original release year. (Manufacturer page checked 2026-11-22).
- [MOOER original Ocean Machine product](https://www.mooeraudio.com/product/Ocean-Machine--53.html) — Original blue hardware product links OM_FW1.1.1; two delays, reverb/shimmer and 24 presets. (Manufacturer page checked 2026-11-22).
- [MOOER original Ocean Machine firmware download](https://www.mooeraudio.com/companyfile/Ocean-Machine-Downloads-139.html) — OM_FW1.1.1 offered; 2018-09-20 creation/file metadata is not verified first release date. (Manufacturer page checked 2026-11-22).
- [MOOER China news index, page 6](https://cn.mooeraudio.com/bews/p-60-12.html) — Associates 2018-05-08 with Ocean Machine first firmware update 1.1.1, earlier than current English download metadata. (Manufacturer news index checked 2026-11-22).
- [MOOER original Ocean Machine first firmware update 1.1.1 release notes](https://cn.mooeraudio.com/news/%E9%AD%94%E8%80%B3Ocean-Machine%E7%AC%AC%E4%B8%80%E7%89%88%E5%9B%BA%E4%BB%B6%E6%9B%B4%E6%96%B0%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83%EF%BC%81-239.html) — Adds configurable MIDI channels, custom PC, MIDI freeze, operation-mode power-off memory and firmware display in Reset; Windows-only updater and external USB-MIDI directions. Archive filename begins 20170721 but filename is not a verified release date. (Manufacturer Chinese release notes checked 2026-11-22).
- [Original MOOER Ocean Machine EN_V01 manual](https://medias.audiofanzine.com/files/mooer-ocean-machine-manual-480472.pdf) — Printed pp9–10 pitch-delay Rainbow/Crystal, shimmer, pp7/17 preset recall/store, p14 global expression; p22 external USB-MIDI updater. No polyphony or DSP cost specified. (Manufacturer-authored 26-page PDF mirror; original cover/layout checked; 2026-11-22).

<!-- firmware-pitch:MOOER::Ocean Machine original ends -->

<!-- model-images:MOOER::Ocean Machine original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Original Ocean Machine — top controls**

[![Original Ocean Machine — top controls](images/mooer-ocean-machine-original-top-36c194bc8f2a.jpg)](images/mooer-ocean-machine-original-top-36c194bc8f2a.jpg)

[Image source](https://www.tammerpianojasoitin.fi/MOOER-Ocean-Machine). Visually inspected original blue Ocean Machine overhead product image; active LCD effect screen and illuminated footswitch rings are visible. Retailer-hosted promotional photo, not independent device testing; 500px image limits small-label detail.

**Original Ocean Machine — rear ports**

[![Original Ocean Machine — rear ports](images/mooer-ocean-machine-original-rear-cc6ddadadb28.jpg)](images/mooer-ocean-machine-original-rear-cc6ddadadb28.jpg)

[Image source](https://www.tammerpianojasoitin.fi/MOOER-Ocean-Machine). Visually inspected original blue model rear: EXP, stereo input/output, MIDI Thru/In and DC9V500mA connectors. No USB-C socket; original firmware updates require an external USB-MIDI interface.

</details>
<!-- model-images:MOOER::Ocean Machine original ends -->


Checked2026-10-18;partial. Original model,not Ocean Machine II. Independent delays plus reverb qualify as effects-only guitar multi-effects. Bass/vocal suitability andownership unverified.

| Field | Evidence / qualification |
|---|---|
| Expression | External expression/switch inputs; no built-in treadle documented. Toe compatibility unknown. [OM-P] |
| K/F/B | **16 rotary /3 footswitches /4 buttons**,manual-text count:12parameter controls,3type selectors,Menu;Reverb/DelayA/DelayB foot controls;Back,Setting,Store,Mode buttons. Menu push additional;visual corroboration pending. [OM-M pp1–2] |
| Display | LCD menu; ownmanualp6 describes **red selection border**,textual color-UI evidence. Diagonal,resolution,touch unknown;no visual verification. [OM-P,OM-M] |
| Processing / choices | **Two independent delays plus reverb**,programmable order;15delay types,9reverbs. Delay0–2s,ping-pong,freeze,shimmer. Original manual lists **9choices perdelay**,withDigital/Analog/Tape shared: **15distinctdelay names acrossA/B**,not15choices freely available ineachengine or15simultaneous delays. [OM-P,OM-M pp9–10] |
| Factory / user memory | **24spaces=8×3**;factory-filled/protected split unknown. [OM-P] |
| Synth / acoustic | Dedicated synth/acoustic simulation unverified. |
| Dimensions / mass | **215D×127W×56Hmm;1.1kg** global versus **1.09kg** regional. Preserve rounding/edition distinction. [OM-P,OM-C] |
| I/O | Stereo quarter-inch inputs/outputs;input1MΩ/output100Ω. **One shared EXPRESSION/EXTERNAL socket,MIDI IN/THRU,DC**. NoUSB,headphone oranalogFX-loop socket in complete manual inventory;controlsocket dimensions pending. [OM-P,OM-M p2] |
| Conversion | **44.1kHz/24-bit**;not USB audio proof. [OM-P] |
| Power / battery / USB | **9VDC500mA center-negative adapter** global;regional also explicitly lists500mA current. Actual measured draw,battery/USB operation unverified. [OM-P,OM-C] |
| IR / NAM / captures | User IR,native/convertedNAM,capture imports unknown. |
| Editor / updater | Product lists firmware1.1.1 archive;installedversion unknown. Own manual updater uses **external USB→MIDI interface**,bothDINconnections,andOM_IAP.exe;not directUSBaudio orfull-editor evidence. ExactOS support unknown;no software opened. [OM-P,OM-M p22] |
| Looper / drums / live | **32MB,up to44s**;half-speed,reverse;first-layer reverse restricted regionally. Dry/wet loop placement. Drums,scenes,power-off retention unknown. [OM-P,OM-C] |

### Separate IDR hardware evidence

| Field | Evidence / qualification |
|---|---|
| IDR verified used | Unknown. |
| IDR verified new | Unknown. |
| IDR condition-unverified exact hardware ask | **Rp2.200.000** direct three-week reader cache versus **Rp2.300.000** two-month search cache. [fahmadnaufal,shop166558154/item55057589905][OM-S],Kota Jakarta Selatan. Checked2026-10-18;original Ocean Machine title,noII. Condition,stock,working state,revision,selected variation,adapter/bundle,warranty,shipping/tax andcheckout unknown. Relative tomorrow arrival andRp10k late-delivery compensation do not establish stock ordiscount. Separate cache observations,not a verified range orcompleted sale. |

Own product pages andoriginalmanufacturer-authored manual text used;no II-specific specifications transferred. Manualmirror PDFmetadata identifiesTDL3/EN_V01;originalmodel cover,front/rear layout andMOOER firmwareinstructions corroborateidentity. No readable image inspection orhardwaretest claimed.

[OM-P]: https://www.mooeraudio.com/product/Ocean-Machine--53.html
[OM-C]: https://cn.mooeraudio.com/product/Ocean-Machine--53.html
[OM-S]: https://shopee.co.id/mooer-ocean-machine-pedal-delay-reverb-looper-devin-townsend-signature-i.166558154.55057589905

[OM-M]: https://medias.audiofanzine.com/files/mooer-ocean-machine-manual-480472.pdf

### Original Ocean Machine — expression, storage and looper view, 2026-10-18

[Own EN_V01 manual][OM-M],printedpp9–14,17. Text evidence only;noapp/device operation.

| Field | Documented behavior / qualification |
|---|---|
| Expression / wiring and recall | External pedal uses **TRS stereo cable**. One selected parameter andheel-down minimum percentage areconfigured underExp;assignment is **global andcannot change per preset**. Potentiometer resistance,polarity wiring andtoe-switch support remain unverified. |
| Memory / storing | Store a sound fromPlay orPatchControl,select destination withMenu,then confirm withthe save control;Back cancels. This establishes writable preset storage,not an additional protectedbank orfactory-filled count. Manual frontpanel calls thebuttonStore;procedure callsitSave,not anextra physicalbutton. |
| Looper / view persistence | Press DelayA+DelayB to movebetween looper andcurrentoperation screens **whiletheloop remainsrunning**. Menu adjusts loop playback level independently ofmastermix. This doesnot establish power-off retention orloop survival acrosspreset changes. |

### Original Ocean Machine — Merge, Trail and MIDI direction, 2026-10-18

[Own EN_V01 manual][OM-M],printedpp15,19;documented behavior,not a local audio/MIDI test.

| Field | Behavior / qualification |
|---|---|
| Looper / live Merge versus Trail | **Merge** blends delay/reverb tails when effecttype orpreset changes. **Trail On** selects buffered bypass andallows tails tofinish afterbypass; **Trail Off** selects manufacturer-described truebypass andcuts tails. These aredifferent settings; no measuredgapless latency ormaximum spilloverduration established. |
| I/O / MIDI direction | Manual specifies **channel1 reception**,PC forpreset recall andCC foreffect switching/parameters;it says thepedal cannot transmit MIDI. The separately labelled **THRU forwards received input**,not newlygenerated pedalcontrol messages. Firmware-update use ofTHRU remains a separate serviceworkflow. Do notpromote THRU to a programmable MIDIcontroller output. |

[Own manual p6][OM-M] explicitly describes a red selection border,providing textual color-UI evidence;display diagonal,resolution andtouch specification remain unverified. No image inspection claimed. The reset page gives confirmation/cancel controls butno factory-filled slot count oritemized reset scope;these remain unresolved.

### Original Ocean Machine — direct expression capability screen

Checked2026-10-28 against [own EN_V01 manual][OM-M],printedpp7,14, and [own dimensions][OM-P]. EXP screen lists19 targets:Shimmer,Decay,R.Tone,R.Mix,R.P1,R.P2,F.BackB,TimeB,ToneB,D.MixB,B.P1,B.P2,F.BackA,TimeA,ToneA,D.MixA,A.P1,A.P2,Master Mix. Input/output levels are absent from this displayed list. **Global volume remains unverified**;global target selection alone is insufficient. Heel minimum percent documented;toe maximum,recall,volume placement,bypass/tail/recorded-loop attenuation unknown.

Preset-selection screen:DelayB previous,DelayA next;Patch Control instead toggles effects. No dedicated headphones in own rear inventory. 127W×215Dmm fails preference;rotation215W×127D also fails. No II resistance or firmware specifications transferred.

## PE100

<!-- firmware-pitch:MOOER::PE100 begins -->
### Firmware and pitch audit — MOOER PE100

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2017-04 (retailer availability proxy; earlier exhibition preview, exact first shipment unconfirmed). Thomann lists the production PE100 as available since April 2017. This is retailer availability, not authenticated first worldwide shipment. Bax’s January 21, 2016 NAMM report already previews a PE100 among forthcoming products; that exhibition announcement is retained separately and not promoted to retail release or assumed identical final hardware. Regional Japanese 2018 coverage is later still. [launch 1](https://www.thomannmusic.com/mooer_pe_100_portable_guitar_effects.htm) [launch 2](https://www.bax-shop.co.uk/news/namm-2016-mooer-introduces-new-effects-pedals) |
| Firmware / latest verification | Not verified — Unverified. No dated device firmware or user update procedure located in the checked product, manual and four-page download catalogue. This does not prove non-updatability. The product offers a manual, not a verified firmware package; no release-to-update span can be calculated. [firmware 1](https://www.mooeraudio.com/product/PE100-166.html) [firmware 2](https://www.mooeraudio.com/Downloads.html) [firmware 3](https://medias.audiofanzine.com/files/mooer-pe100-manual-480463.pdf) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. PITCH appears in the MOD inventory. Polyphonic/monophonic tracking, interval range and wet-only transposition are not specified. [pitch 1](https://medias.audiofanzine.com/files/mooer-pe100-manual-480463.pdf) [pitch 2](https://mooer.jp/products/mooerpe100) |
| Pitch / preset recall | Edited tones save to U01–U99; P01–P99 are factory-only. A–D recall four selected presets, not four extra user memories. |
| Pitch / DSP resources | Six fixed effect categories; PITCH occupies the MOD choice, excluding another MOD selection. No isolated CPU percentage, dynamic DSP meter or resource measurement located. |
| Pitch / qualifications | No independent PE100 pitch-quality or latency measurement. The vague manual description does not establish reliable whole-chord retuning. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [PE100 manufacturer product](https://www.mooeraudio.com/product/PE100-166.html) — Six categories; analog and DC connectors; manual filename. No firmware release date shown. (Opened product and connector/download text).
- [PE100 manufacturer-authored English owner manual](https://medias.audiofanzine.com/files/mooer-pe100-manual-480463.pdf) — PE100 identity; MOD PITCH, preset saving and fixed-category chain. System settings describe output/display/reset, without an updater. (20-page PDF text read, printed pp3–7,9–10,14–15).
- [MOOER download catalogue](https://www.mooeraudio.com/Downloads.html) — No PE100 firmware entry located; absence is not proof of a non-updatable device. (All four pagination bodies checked, including /Downloads/p-8-8.html, /Downloads/p-16-8.html and /Downloads/p-24-8.html).
- [PE100 manufacturer-linked Japanese regional product](https://mooer.jp/products/mooerpe100) — Six simultaneous effects, 99 factory plus 99 user presets. (Exact model page read).
- [Thomann MOOER PE100 availability record](https://www.thomannmusic.com/mooer_pe_100_portable_guitar_effects.htm) — Available since April 2017; regional retailer availability, not certified global first shipment. (Exact-model original retailer availability field checked 2026-11-22).
- [NAMM 2016: Mooer Introduces New Effects Pedals](https://www.bax-shop.co.uk/news/namm-2016-mooer-introduces-new-effects-pedals) — Names PE100 among announced NAMM products. Earlier exhibition preview, not authenticated production-shipping date. (Contemporaneous retailer news dated January21,2016 checked 2026-11-22).

<!-- firmware-pitch:MOOER::PE100 ends -->

<!-- model-images:MOOER::PE100 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER PE100 powered-on top view**

[![MOOER PE100 powered-on top view](images/mooer-pe100-top-6bc774e4b2fb.jpg)](images/mooer-pe100-top-6bc774e4b2fb.jpg)

[Image source](https://mooer.jp/products/mooerpe100). Visually inspected powered-on face view: illuminated PREAMP OD display, effect-chain labels and touch controls. This is a slightly oblique near-overhead product photograph; a strictly perpendicular overhead photograph remains pending.

**MOOER PE100 rear ports**

[![MOOER PE100 rear ports](images/mooer-pe100-rear-b1625709b2c3.jpg)](images/mooer-pe100-rear-b1625709b2c3.jpg)

[Image source](https://mooer.jp/products/mooerpe100). Visually inspected complete rear connector view: INPUT, OUTPUT, AUX IN, PHONES and DC9V 300mA labels. No USB, MIDI or external expression connector is shown.

</details>
<!-- model-images:MOOER::PE100 ends -->


Portable desktop guitar multi-effects; first pass checked **2026-10-17**. Separate from GE100 and ordinary single-function pedals. Bass suitability is unresolved; no vocal processing claim. No ownership is inferred from discovery.

<!-- comparison evidence begins -->
| Required field | Model-specific evidence / qualification |
|---|---|
| Expression | No built-in treadle; external EXP/toe control not established in the documented connector inventory. Auto-wah does not imply a pedal input. [PE-P][pe-p], [PE-M][pe-m] |
| Controls: knobs / footswitches / buttons | **3 / 0 / 8 touch-panel controls** from manual panel inventory: MODE, VALUE and master volume rotaries; SAVE, RHYTHM, TUNER, TAP and A–D. VALUE press counted once. Eight touch controls are separate from the LCD; not eight footswitches. [PE-M][pe-m] |
| Display | LCD; numerical diagonal, pixel resolution and explicit color/monochrome specification **?**. Manual provides brightness/inversion. **Touch-panel operation is not proof of a touchscreen LCD**. [PE-M][pe-m], [PE-J][pe-j] |
| Dimensions / weight | **137 ×81 ×32 mm;230 g**, manufacturer's axis order unlabelled; battery inclusion in mass unverified. Small desktop unit. [PE-P][pe-p] |
| Simultaneous blocks / category choices | **Six simultaneous**, one selection per block: wah2,drive/distortion10,amp7,modulation11,delay5,reverb4; **39 types**, not39 simultaneous. [PE-C][pe-c], [PE-P][pe-p] |
| Factory / user memory | **99 factory +99 user =198 addressed presets** in manual and Japanese page. Global page contradicts itself: headline99 factory, subordinate bullet98. Four quick-recall assignments are shortcuts, not four extra full-memory slots. [PE-M][pe-m], [PE-P][pe-p], [PE-J][pe-j] |
| Synth / acoustic | Manual lists **ACOUSTIC** in drive category as an acoustic-guitar pedal. Acoustic simulation exists; exact algorithm detail **?**. Dedicated synth engine not established; preset names alone are insufficient. [PE-M][pe-m] |
| Audio/control ports | Mono6.35mm instrument input and output; stereo3.5mm headphones and aux input; DC input. No USB, MIDI, XLR, FX-loop or expression connector appears in the model-specific inventory. Computer connection wording describes analog output, not USB audio. [PE-P][pe-p] |
| Power / battery / USB | **9V DC,300mA,center-negative**; **two AAA batteries** supported. Battery runtime, measured draw and rechargeable-cell compatibility **?**. USB bus power not established; no USB port listed. [PE-J][pe-j], [PE-M][pe-m] |
| IR / native NAM / converted NAM / captures | User IR, native NAM, converted NAM and proprietary capture import are each **not established**. Amp modeling alone proves none of them. |
| Editor / recording | On-device editing. Desktop/mobile editor, updater and driver support **?**. Analog recording needs external equipment; USB audio not established. [PE-P][pe-p], [PE-M][pe-m] |
| Looper / drums / scenes / routing | **40 drum patterns,10 metronomes**, tap tempo and tuner; four quick recalls. Looper and scenes **?**. Six-category chain is not evidence of arbitrary parallel routing. [PE-P][pe-p], [PE-C][pe-c] |
| Used IDR evidence | **?** — no exact condition-qualified used offer established in this pass; no inferred discount. |
| Retail / historical IDR evidence | **Rp749.500**, [MICKEY MOUSE SHOP,shop19700013/item20865647747](https://shopee.co.id/Efek-Gitar-MOOER-PE100-Multi-Effects-Processors-Pedal-Guitar-PE-100-i.19700013.20865647747). **Habis**, shop on holiday, Kota Jakarta Utara. Page retrieved2026-10-17 with stale1–4Sep delivery. Condition/new status, bundle, warranty region, checkout stock, shipping/taxes and payable total unverified. Late-delivery voucher up toRp10.000 is compensation, not an extra hardware discount. Historical unclassified ask; not live stock or completed sale. |
| Additional historical IDR evidence | **Rp715.000**, [ADVENTURE MUSIC JAKARTA,shop154467850/item22920227275](https://shopee.co.id/MOOER-PE100-Portable-Multi-Efek-Gitar-Mooer-PE-100-i.154467850.22920227275), Jakarta Selatan. Checked2026-10-17 from a two-month search cache marked **Habis**; exact reopen returned cache miss. New/used condition, working state, selected variant, adapter/bundle, warranty, voucher eligibility, shipping/tax and final total unknown. Relative next-day delivery is not live-stock evidence; up-toRp10.000 late-delivery compensation is not a purchase discount. Separate seller ask, not a completed sale or verified new/used price. |

### PE100 — direct expression screening 2026-10-28

| Field | Finding / qualification |
|---|---|
| Expression / direct path | Complete [manufacturer connector list](https://www.mooeraudio.com/product/PE100-166.html) and original PE100 manual panel inventory have **no analog EXP socket**. This excludes the requested direct-expression path; a master knob is separate. |
| Controls / preset selection | Original manufacturer-authored [manual copy](https://medias.audiofanzine.com/files/mooer-pe100-manual-480463.pdf), printed pp2–4,6: MODE selects PL, then VALUE scrolls presets. A–D are hand quick-recall controls; **no onboard footswitches**. No separate foot preset down/up. Text review only. |
| Memory / write protection | Same manual p6: P01–P99 are factory-only and cannot store custom tones; U01–U99 are writable. This clarifies the existing99+99 count without erasing the global page’s98/99 conflict. |
| Dimensions / headphones | Global manufacturer page reconfirms137×81×32mm, unlabelled axes: horizontal rectangle fits200×140mm. Dedicated3.5mm stereo phones. Direct EXP position/range/bypass/tail/loop coverage is inapplicable; independent master-knob coverage remains unverified. |

<!-- comparison evidence ends -->

### PE100 sources and unresolved work

[pe-p]: https://www.mooeraudio.com/product/PE100-166.html
[pe-c]: https://cn.mooeraudio.com/product/PE100-166.html
[pe-j]: https://mooer.jp/products/mooerpe100
[pe-m]: https://manualsnet.com/mooer/pe100

- [PE-P: global manufacturer page][pe-p]; opened and read. Contains internal factory-count conflict.
- [PE-C: Chinese manufacturer page][pe-c]; indexed text confirms six simultaneous blocks, one choice each and center-negative power. Direct access returned403; indexed observation retained as such.
- [PE-J: manufacturer-linked Japanese regional page][pe-j]; global site links mooer.jp. Exact PE100 confirms battery/power and99+99 memory; no currency conversion used.
- [PE-M: manufacturer-authored PE100 manual,20-page English transcription][pe-m]; exact rear ART NO PE100, matching connector/layout, contents and specification sections establish model identity. Revision/date not printed in retrieved transcription. Only manual text used, not generated FAQs. Sections read: panel, editing/saving, system settings, batteries, effects and specifications. No local PDF download or device execution.
- Official page exposes an English-manual filename without a usable PDF link in retrieved text. [Candidate V02 mirror](https://jam.ua/files/files/PE100%20_Manual_EN_V02.pdf) returned cache miss; its revision was not used as evidence.

Remaining: published LCD size/color/touch specification, explicit negative capability statements, full model-list reconciliation, runtime/current measurement context, editor/import verification and condition/stock-qualified new/used offers. Unknown is not No. Six blocks establish eligibility without floor operation or amp-capture support.

## Prime M1

<!-- firmware-pitch:MOOER::Prime M1 begins -->
### Firmware and pitch audit — MOOER Prime M1

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024 (manufacturer presentation year proxy). Manufacturer M1 official video dated November 20, 2024 establishes presentation year. Earlier October 28 support entry already names M1 firmware; neither gives verified first shipping day, so year precision retained. [launch 1](https://www.youtube.com/watch?v=_yuvl4a7YrE) [launch 2](https://www.mooeraudio.com/Downloads_xq/2.html) |
| Firmware / latest verification | 1.1.0 — Located; latest status unverified. Historical explicitly identified device version, not confirmed current latest. January 30 Studio M1 1.1.2 notes device firmware 1.1.0/GNR import; January 13 notes also reference it. Newer Chinese MS_For_S1&M1 2.0.0 firmware-labelled entry dated September 21 adds NAM A2 loading; English packages carry September 22 but omit that changelog. Installed device-version mapping for 2.0.0 unverified, so this span uses only the older explicit device anchor. Android 4.0.0 stem separation is separate. [firmware 1](https://www.mooeraudio.com/Downloads_xq/2.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/1.html) |
| Firmware / release date | 2026-01-30 (day precision) |
| Firmware / release-to-update duration | 1.08–2.08 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Regional M1 1.0.4 inventory explicitly names MO Pitch Shift. Polyphonic/monophonic tracking, interval range, wet-only controls and current full pitch inventory remain unverified. [pitch 1](https://mooer.jp/pages/mooer-prime-s1-m1-m2) [pitch 2](https://www.cavallimusica.com/media/productattach/m/1/m1_manua_en.pdf) |
| Pitch / preset recall | 40 stored presets (10 banks ×4); Prime app edits tones. No separate additional factory bank established; independent pitch recall test not performed. |
| Pitch / DSP resources | Regional 1.0.4 table specifies eight blocks and no repeated effect-type use. Pitch Shift shares MO with other modulation choices. Current firmware concurrency, pitch-specific CPU percentage and overload rules remain unverified; eight blocks is not DSP usage. |
| Pitch / qualifications | Older regional inventory must not override later firmware additions. No independent chord-tracking/latency/DSP measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Prime M1 official presentation](https://www.youtube.com/watch?v=_yuvl4a7YrE) — November 20, 2024 presentation; first shipment unresolved. (Manufacturer-channel indexed date and description checked; direct video fetch failed).
- [Prime English firmware support](https://www.mooeraudio.com/Downloads_xq/2.html) — January explicit 1.1.0 device firmware; newer September 2.0.0 packages; app/version separation. (Current packages and dated device-version notes checked).
- [Prime Chinese firmware support](https://cn.mooeraudio.com/Downloads_xq/1.html) — September 21 S1/M1 2.0.0 NAM A2 update absent in English notes; January device 1.1.0 anchor. (Current manufacturer changelog read).
- [Manufacturer-linked Japanese Prime comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2) — Pitch Shift in MO; eight blocks without repeated types; 40 presets. Historical revision. (M1-specific 1.0.4 column and effect inventory read).
- [M1 manufacturer quick guide V02_2024.10.28](https://www.cavallimusica.com/media/productattach/m/1/m1_manua_en.pdf) — 40 presets, app editing, USB/audio connectors; no explicit pitch polyphony/resource measurement. (16-page original manual text and exact-model layout checked).

<!-- firmware-pitch:MOOER::Prime M1 ends -->

<!-- model-images:MOOER::Prime M1 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Prime M1 powered-on top view**

[![MOOER Prime M1 powered-on top view](images/mooer-prime-m1-top-57e97070c21f.jpg)](images/mooer-prime-m1-top-57e97070c21f.jpg)

[Image source](https://mooer.jp/products/mooer-prime-m1). Visually inspected exact gradient-finish Prime M1, overhead with illuminated 2-A preset, battery/Bluetooth indicators and switch/status LEDs. Battery artwork is not a runtime measurement.

**MOOER Prime M1 rear ports**

[![MOOER Prime M1 rear ports](images/mooer-prime-m1-rear-c2b9517bab6f.jpg)](images/mooer-prime-m1-rear-c2b9517bab6f.jpg)

[Image source](https://mooer.jp/products/mooer-prime-m1). Visually inspected complete rear: INPUT, OUTPUT, recessed MASTER thumbwheel, PHONES, USB-C and reset pinhole. No barrel-power, MIDI, external EXP or FX-loop connector is shown; USB functions and power requirements follow the model manual.

</details>
<!-- model-images:MOOER::Prime M1 ends -->


Checked2026-10-17; partial. Shared guitar/bass multi-effects, distinct from P1/P2/S1/M2. [Official product](https://www.mooeraudio.com/products/211.html); [manufacturer quick manual V02_2024.10.28, distributor mirror](https://www.cavallimusica.com/media/productattach/m/1/m1_manua_en.pdf), all16 pages read as text; no visual verification.

| Field | Finding |
|---|---|
| Processing / regional1.0.4 census | [Japanese MOOER comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2), checked2026-11-06, explicit M1 **1.0.4** column: **8 blocks**, no repeated effect types; **149 choices=OD19+AM62+CA35+DY4+MO15+DE6+RE5+EQ3**. Historical regional inventory, not current installed contents or all-combination concurrency test. [Exact effect names and creative limits](#prime-m1--regional104-effect-census-and-creative-boundaries). |
| Expression | No treadle/toe/EXP connector in manual layout; external MIDI/expression unverified. |
| Knobs / footswitches / buttons | 1 Master knob;2 footswitches;2 buttons(power/drum), plus recessed reset. Manual p5. |
| Screen | LED digital display; published diagonal, color classification and touch capability unresolved. [Product](https://www.mooeraudio.com/products/211.html). |
| Simultaneous blocks | Unverified;149 algorithms is not a simultaneous ceiling. |
| Category choices | Product lists149 total, including amp/cab/drive/modulation/delay/reverb/EQ/user positions. Per-category counts unresolved. Product prose20 bass models versus feature list21; manual128 guitar+21 bass=149 supports latter, conflict retained. |
| Presets / memory | Manual40 slots(10×4); factory-filled/user split unverified. Product10-bank wording does not imply149 presets. |
| Synth / acoustic | Dedicated synthesis and acoustic simulation unverified. |
| IR | WAV,44.1kHz,24bit,512 points; manual also says full sampling-rate files supported without explaining conversion. [Chinese manufacturer](https://cn.mooeraudio.com/product/84.html), checked2026-10-17:10 freely loadable third-party IRs plus40 cached positions. Cache positions are distinct from the freely loadable pool; not50 independently editable slots. Current firmware behavior still needs confirmation. |
| NAM / proprietary captures | [Prime release notes](https://www.mooeraudio.com/Downloads_xq/2.html):2026-01-13/30 adds M1 MNRS sampling/MOOER AI V2 and GNR import; Studio1.1.2 notes device firmware1.1.0. Native/converted NAM unverified: September NAM A2 notes name P2/M2, not M1. |
| I/O | 6.35mm TS input2MΩ,TRS stereo output100Ω,3.5mm TRS phones32Ω,USB-C charging/OTG; stereo breakout requiresTRS→2TS. USB channel/rate/driver details unresolved. |
| Vocal | Microphone effects/routing not established; not assigned vocal membership. |
| Dimensions / weight | 120D×70.2W×31.9H mm;190g. Manual p13. |
| Power | USB5V/2A requirement;USB-A→C charging;2000mAh. [Chinese specification](https://cn.mooeraudio.com/product/84.html) explicitly says charging only supports USB-A-to-C; USB-C-to-C charging is not supported by this published instruction. Listed5h runtime/2.5h charge. Operating draw and charging-playback behavior unresolved; barrel polarity inapplicable to listed USB connection. |
| Editor / wireless | Prime mobile editing/cloud; iOS/Android stores in manual. Bluetooth5 audio playback. [Release page](https://www.mooeraudio.com/Downloads_xq/2.html) lists M1 Studio Win/Mac management/update packages; APK Android/HarmonyOS, iOS App Store. September2026 Android4 adds M1 stem separation. Studio package2.0.0 is not independently verified device firmware2.0.0. |
| Looper / drums | 80s looper,overdub,pause/delete,signal auto-record;40 grooves+10 metronomes. Drum synchronization available. [Product](https://www.mooeraudio.com/products/211.html). |
| Controls / routing | Master excludes OTG volume; app USB mixer controls recording. A+B300ms enters looper;A record/play/dub,B pause/hold-delete. Power short=tuner,long1s=on/off. Reset hole restarts,not documented factory erase. Manual pp7–11. |
| Scenes / remaining gaps | Scenes/spillover, current full effects list/concurrency, factory split, current IR cache behavior, expression, screen details and condition-qualified asks remain open. |

| Condition / IDR evidence | Seller / item / qualifications |
|---|---|
| New | No condition-qualified Shopee hardware ask verified. |
| Used | No condition-qualified Shopee hardware ask verified. |
| Condition unresolved:Rp2,045,160 | [LOBAJET70636842/27739709523](https://shopee.co.id/MOOER-PRIME-M1-Multi-Effect-Guitar-and-Bass-Intelligent-Pedal-Effector-i.70636842.27739709523), Jakarta Barat; checked2026-10-17, newer two-week cache: Habis, Dengan Voucher, spendRp70,000/8% discount wording. Older four-month search cacheRp1,378,602. Exact voucher application, variant, bundle, working condition, warranty, shipping/tax/final total unresolved. JS-limited; neither ask establishes live stock or a completed sale. |

DM Plus Studio shop search mentionsRp1,699,000 with Produk Baru, but lacks an exact hardware item link; not accepted as a new-condition hardware quote. No downloads or software execution used.

### Prime M1 — direct analog expression audit

Checked2026-10-19. [MOOER-authored quick manual V02_2024.10.28, printed pp4–8](https://www.cavallimusica.com/media/productattach/m/1/m1_manua_en.pdf), matches M1 title, layout and specifications. Complete connector inventory lists instrument TS input, stereo output, dedicated3.5mm phones and USB-C/OTG; **no analog EXP input**. Thus direct-EXP volume across presets fails; direct-EXP position/min/max/bypass/headphone/tail/looper coverage is inapplicable. Master knob affects Output and headphones, excluding USB-OTG recording; this is not pedal assignment. Two switches cycle presets in opposite directions; wording describes A as9-D→0-A andB as0-A→9-D, so numerical direction mapping needs corroboration. Exact70.2W×120Dmm footprint fits. External digital control remains unverified; no sibling behavior, stock refresh or hardware test implied.

### Prime M1 — regional1.0.4 effect census and creative boundaries

Checked **2026-11-06** in the [Japanese MOOER comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2), whose domain is linked by the global manufacturer’s JP navigation. Its explicit **M1 version1.0.4** column reports **eight effect blocks**, without repeated use of a type. This is historical regional evidence, not unrestricted routing or current installed content. Later2026 MNRS/GNR additions remain separate; the older table’s blank MNRS field must not become a current “No.”

| Category | Count | Exact non-amp/cab choices |
|---|---:|---|
| OD | 19 | Pure Boost; Flex Boost; Tube DR; 808; Gold Clon; D-Drive; Jimmy OD; Full DR; Beebee Pre; Beebee+; Black Rat; Grey Faze; Muffy; Full DS; Shred; Riet; MTL Zone; MTL Master; Obsessive Dist |
| DY | 4 | NG(Noise Killer); Comp; Touch Wah; Auto Wah |
| MO | 15 | Q-Filter; Phaser; Step Phaser; Flanger; Jet Flanger; Tremlo; Stutter; Vibrato; Pitch Shift; Rotary; Ana Chorus; Tri Chorus; Ring; Lofi; Slow Gear |
| DE | 6 | Digital; Analog; Real Echo; Tape; Mod; Reverse |
| RE | 5 | Room; Hall; Plate; Spring; Mod |
| EQ | 3 | 3 Bands EQ; 5 Bands EQ; Bass EQ |

These **52 non-amp/cab choices**, plus **62 amps (52 guitar/10 bass)** and **35 cabinets (25 guitar/10 bass)**, reconcile the published149. The21 bass-specific count reconciles as10amps+10cabs+Bass EQ; this arithmetic does not resolve the global page’s20-versus21 prose conflict or certify all algorithms for bass. IR slots, drums and looper are not added. Original spellings “Tremlo” and “Riet” are retained. The regional descriptions call Flanger/Jet Flanger phasers; preserve that copy inconsistency without inferring their exact implementation.

**Creative distinctions:** Pitch Shift is named, but range, input-note polyphony and tracking performance are unverified. Vibrato is pitch modulation. Ring modulates audio, Lofi reduces sampling rate, Slow Gear makes automatic volume swells, and Reverse is a delay choice. Touch Wah is an envelope filter and Q-Filter a static wah/notch-style filter; neither establishes a tracking synth. Dedicated synth and electric-to-acoustic simulation remain unverified. M2-only Shimmer, Crystal, Rainbow and additional drives are not transferred. Choices share their blocks; they are not extra simultaneous positions.

The regional M1 section explicitly maps **A=preset down, B=preset up**, over40slots0A–9D. The comparison marks M1 touchscreen unsupported at1.0.4. Dimensions are labelled **120W×70.2D×31.9Hmm**, versus the earlier70.2W×120D interpretation; axis convention remains inconsistent, both footprints fit200×140mm. No physical measurements or visual panel test.

The [Chinese manufacturer page](https://cn.mooeraudio.com/product/84.html) links [a full Chinese manual](https://omo-oss-file110.thefastfile.com/portal-saas/new2022113010221179888/cms/file/m1_%E5%AE%8C%E6%95%B4%E7%89%88%E4%B8%AD%E6%96%87%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf). Web retrieval was inaccessible and local boundedHEAD returned **403**; no body or revision verification is claimed. LOBAJET’s exact Shopee search still exposes the older five-month Rp1,378,602 snapshot, not a new qualified price/stock observation. Preserve the separately recorded later Rp2,045,160 sold-out/voucher snapshot. No software, firmware or device operated/installed.

## Prime M2

<!-- firmware-pitch:MOOER::Prime M2 begins -->
### Firmware and pitch audit — MOOER Prime M2

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-03-27 (verified Japanese sales-start proxy; first worldwide shipment unresolved). MOOER Japan explicitly dates original Prime M2 sales start March27,2025 and separately dates Space Gray June12,2025. LEP International’s April2,2025 announcement corroborates regional release. This is a Japanese availability proxy, not a verified first worldwide shipment. Global introduction says it kicks off2025; December29,2024 app support is software evidence, not proof of hardware sale. Recap interval uses the qualified Japanese date, with worldwide first release still unresolved. [launch 1](https://www.mooeraudio.com/products/221.html) [launch 2](https://www.mooeraudio.com/Downloads_xq/2.html) [launch 3](https://mooer.jp/pages/news) [launch 4](https://note.com/lepintl/n/nbd9f73e3bb9d) |
| Firmware / latest verification | 1.5.0 — Latest verified. Both current manufacturer changelogs explicitly name M2 V1.5.0 firmware with NAM A2 loading. Android 4.0.0 stem separation/A2 Lite mobile import is separate. Payload not installed or independently examined. September 2025 English M2 1.2.0/date versus Chinese 1.2.9/date discrepancy retained in source trail, not used as latest. [firmware 1](https://www.mooeraudio.com/Downloads_xq/2.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/1.html) |
| Firmware / release date | 2026-09-22 (day precision) |
| Firmware / release-to-update duration | 1.49 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Regional M2 1.1.9 list names MO Pitch Shift, Crystal (shimmer/modulation delay), Rainbow (modulated pitch delay), and RE Shimmer. Neither ambience names nor generic Pitch Shift establish polyphonic/monophonic tracking, shift interval or wet-only transposition. [pitch 1](https://mooer.jp/pages/mooer-prime-s1-m1-m2) [pitch 2](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf) |
| Pitch / preset recall | 80 stored tone slots; manual SAVE stores edited parameters/name to a chosen location. Pitch recall follows general tone saving; no independent test or separate extra factory bank established. |
| Pitch / DSP resources | Regional 1.1.9 table reports nine effect blocks and repeated-type support. Manual allows adding/removing/reordering modules. Current pitch DSP percentage, repeat/overload limits and impact of pitched delays/reverb are unpublished in checked sources; nine blocks is not CPU usage. |
| Pitch / qualifications | Manual excludes Pitch from modulation tempo-rate control; this does not establish pitch range. Historical regional inventory is not a verified current firmware 1.5.0 census. No quality/latency/DSP measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Prime M2 global manufacturer product](https://www.mooeraudio.com/products/221.html) — 2025 introduction context; newer August 2025 manual filename differs from inspected mirror. (Exact product introduction and manual filenames read).
- [Prime English support changelog](https://www.mooeraudio.com/Downloads_xq/2.html) — M2 1.5.0 September 22, 2026; Android separate; December 2024 M2 app support. (Current explicit firmware and historical app sections read).
- [Prime Chinese support changelog](https://cn.mooeraudio.com/Downloads_xq/1.html) — Confirms 1.5.0 date; older September 2025 package/date wording differs from English. (Current explicit firmware and historical sections read).
- [Japanese Prime model comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2) — Pitch Shift, Crystal, Rainbow, Shimmer; nine blocks/repeated types, 80 presets. Historical revision. (Exact M2 1.1.9 column and effect-name rows read).
- [Manufacturer M2 manual on RockBoard, V2.0 filename](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf) — Module editing/reordering and saving; Pitch excluded from tempo-rate control. Not equated with newer August 2025 manual. (Exact M2 PDF editing/SAVE and tempo passages read).
- [MOOER Japan Prime M2 release entries](https://mooer.jp/pages/news) — Original Prime M2 sales March27,2025; Space Gray June12,2025 separately. Regional date, not global first shipment. (Exact original and Space Gray dated entries read2026-11-22).
- [LEP International Prime M2 regional release announcement](https://note.com/lepintl/n/nbd9f73e3bb9d) — Reports new Prime M2 released and links the Japanese brand product; corroborates regional availability, not earlier global debut. (Distributor-authored April2,2025 article read2026-11-22).

<!-- firmware-pitch:MOOER::Prime M2 ends -->

<!-- model-images:MOOER::Prime M2 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Prime M2 powered-on top view**

[![MOOER Prime M2 powered-on top view](images/mooer-prime-m2-top-b63834c0cb57.jpg)](images/mooer-prime-m2-top-b63834c0cb57.jpg)

[Image source](https://mooer.jp/products/mooer-prime-m2). Visually inspected exact satin-silver Prime M2 overhead with illuminated tools screen and RGB strip, both footswitches and power button. The 100% battery graphic is illustrative, not a runtime measurement.

**MOOER Prime M2 rear ports**

[![MOOER Prime M2 rear ports](images/mooer-prime-m2-rear-ce00463ca295.jpg)](images/mooer-prime-m2-rear-ce00463ca295.jpg)

[Image source](https://mooer.jp/products/mooer-prime-m2). Visually inspected satin-silver rear panel: MIDI, PHONES, USB-C and reset pinhole. Instrument input and separate L/R outputs are on the sides and are not shown in this rear photograph; their functions remain documented in the manual. No barrel-power or dedicated external EXP connector shown.

</details>
<!-- model-images:MOOER::Prime M2 ends -->


Checked2026-10-17;partial. Guitar/bass processor with headset vocal effects. [Product](https://www.mooeraudio.com/products/221.html); [manufacturer manual, RockBoard mirror V2.0 filename](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf),67pages; selected technical sections read, no visual verification. Product lists a newer M2_Manual_EN_V02_2025.08.26; not assumed identical.

| Field | Finding |
|---|---|
| Processing / regional1.1.9 census | Explicit M2 column reports **9 blocks**, repeated types supported. Named rows derive **OD29,AM62,CA64,DY5,FI3,MO14,DE9,RE6,EQ2=194**; its summary instead says **65CAB/67other**, versus named64CAB/68other. Historical instrument-chain inventory, not a vocal-effect or current1.5.0 census. [Names and count conflict](#prime-m2--regional119-census-and-subtotal-conflict). |
| IR / regional storage qualification | Same M2 **1.1.9** column lists **10 IR slots and10 MNRS slots**. These are separate pools, not20 simultaneous models or proof of current NAM capacities/file formats. [Regional source](https://mooer.jp/pages/mooer-prime-s1-m1-m2). |
| Expression | No built-in treadle/toe/EXP socket in manual layout; MIDI expression unverified. |
| Knobs / footswitches / buttons | Manual layout:0 rotary,2 footswitches,1 power/lock button plus recessed restart switch. |
| Display | 1.28-inch touchscreen; product also says LED digital display. Hardware color classification unverified; RGB light bar is separate. |
| Processing / category choices |194 onboard models; simultaneous ceiling unresolved. Dynamic chain supports repeated module types. Reference lists29 drives,62 preamps,65 cabs; other category counts unresolved. |
| Presets |80 user slots; factory-filled subset/separate factory memory unverified. Product sample-storage wording does not prove80 additional IR slots. |
| Synth / acoustic | Dedicated synthesis unverified. September2025 update adds Guitar Sim; exact acoustic algorithms unresolved. |
| IR / captures | MNRS and third-party IR supported; exact IR format/length/slots unresolved. Proprietary samples distinct from NAM. |
| NAM | [Official notes](https://www.mooeraudio.com/Downloads_xq/2.html):2026-09-22 M2 firmware1.5.0 adds NAM A2 loading, Android4.0.0 specifies A2 Lite/mobile import. Architecture wording differs; unrestricted native NAM and converted A1 support unverified. |
| Ports | Mono6.35mm TS input;two6.35mm TS L/R outputs;3.5mm MIDI;3.5mm headset/headphones;USB-C charging/OTG. Global feature-list singular stereo-TS wording is ambiguous; manual and [Chinese manufacturer specification](https://cn.mooeraudio.com/product/97.html) explicitly identify two TS outputs. Impedances:input2MΩ,each output100Ω,phones32Ω. |
| Vocal / bass scope | Manual tone library explicitly guitar/bass; TRRS headset mic has dedicated vocal effects/mixer. Vocal algorithm count unverified. XLR/phantom/harmony not established. |
| Dimensions / weight |74L×125W×49H mm;228g. [Global product](https://www.mooeraudio.com/products/221.html). [Chinese specification](https://cn.mooeraudio.com/product/97.html), checked2026-10-17, lists125×74×49mm without axis labels; order differs, physical measurements are not independently verified. |
| Power | USB5V/2A requirement;3000mAh;up to6h runtime/3h charging. Operating draw,USB-C-to-C compatibility and operation while charging unresolved. Barrel polarity inapplicable to listed USB supply. |
| Audio / software | Product44.1kHz/24bit;OTG recording,USB channel layout unverified. Bluetooth5 audio;F4 wireless support. Prime mobile editor and Studio desktop management. [Release notes](https://www.mooeraudio.com/Downloads_xq/2.html) list Win/Mac M2 packages,Android/HarmonyOS APK and iOS App Store; drivers unverified. |
| Audio / mixer coverage andlinked levels | [Own manual,RockBoard V2.0 copy,printedpp40–41](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf),checked2026-11-03: Master feeds **L/R outputs andheadphones**;instrument channel includes **looper/drums**;USB channel carries the **OTG recording mix**. Sync Adjustment links L/R gain bars orpermits independent adjustment. This mixer setting doesnot establish analog EXP control orUSB attenuation byMaster. |
| Looper / sync,start andsave scope | Same pp17–20: Sync gives a **four-beat count-in**,starts recording withdrums,andstops drums whenrecording pauses. Without Sync,left switch arms signal-triggered recording. Switching acts on **footswitch release**. **Write afterpause** saves audio plusSync and,whenenabled,drum type/level/tempo. This doesnot prove preset-change continuity orquantized loop endings. |
| Looper / global-tempo recall boundary | Same pp21–22: Global Tempo targets modulation,delay anddrums acrosspresets;loading a loop containing drum information updates that global tempo. Preset Tempo instead affects modulation/delay inthe current preset. Tempo scope doesnot establish global volume assignment. Manual revision isnot independently equated withthe newer2025.08.26 filename orinstalled firmware. No download/device test. |
| Looper / drums |Product80min/10slots,overdub,undo/redo,56 grooves+4 metronomes,count-in/sync. Manual8minWAV per slot; changing slot discards current recording,Write saves. |
| MIDI / routing | ManualCC-only learning;PC unsupported by that revision. Global cab bypass/EQ;separate mic/Bluetooth/instrument/OTG mixer. Reset hole restarts;factory reset overwrites settings. |
| Firmware qualifications | [September2025 notes](https://www.mooeraudio.com/Downloads_xq/2.html):Guitar Sim,Preamp/Entire Amp split,Drive MNRS,loop import/export and StudioWAV. September2026 Android4 adds stem separation. [Chinese product](https://cn.mooeraudio.com/product/97.html) describes Stemlab AI separating six parts and MOOER AI assistance; this does not establish onboard/offline six-channel processing or additional physical audio outputs. Software package versus device version must remain distinct. |
| Scenes / gaps | Scenes/spillover,concurrency,current category totals,IR/NAM limits,factory split,screen color,expression and qualified new/used offers unresolved. |

| Condition / IDR evidence | Seller / item / qualifications |
|---|---|
| New | No condition-qualified hardware ask verified. |
| Used | No condition-qualified hardware ask verified. |
| Condition unresolved:Rp3,323,330 | [LOBAJET70636842/24246319419](https://shopee.co.id/MOOER-PRIME-M2-Multi-Effect-Guitar-Intelligent-Pedal-Effector-Efek-Gitar-Terbaru-dari-MOOER-i.70636842.24246319419),Jakarta Barat;checked2026-10-17,three-month cache. Habis;2 variations unresolved. Dengan Voucher,spendRp5,000/70% discount wording; cap/eligibility/application not verified. Late-delivery compensation is not hardware discount. Condition,working state,bundle,F4 inclusion,warranty,shipping/tax/final total unknown. JS-limited;not live stock or completed sale. |

No downloads,dependencies or software execution used for this model.

### Prime M2 — direct analog expression audit

Checked2026-10-19. [Manufacturer-authored manual, RockBoard V2.0 copy, printed pp3–12](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf) matches M2 controls, connections and model-specific operation. Complete connector inventory has instrument input, L/R outputs, headset/phones, USB-C and **3.5mm MIDI**, with **no analog EXP input**. MIDI is not an interchangeable analog pedal jack. Direct-EXP volume scope/position/min/max/bypass/headphone/tail/loop coverage is inapplicable; digital expression remains unverified. Preset page documents left backward/right forward; example jumps2D→1A and1A→2D do not establish single-slot increments. Dedicated phones support TRS/TRRS; manual recommends≤32Ω. Screen output-volume adjustment is not expression assignment. Existing125W×74Lmm housing fits; axis qualifications retained. Newer manual revision remains unchecked; no firmware, stock or hardware test.

### Prime M2 — regional1.1.9 census and subtotal conflict

Checked **2026-11-06** against the [Japanese MOOER/LEP comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2), explicit **M2 version1.1.9** column. Its reported **nine blocks** allow repeated types. The80 preset locations and separate10IR/10MNRS slots are version-qualified storage figures, not simultaneous model capacity. This predates the retained Guitar Sim/Entire Amp andNAM additions; no current installed-library equivalence is claimed.

| Category | Derived named rows | Exact non-amp/cab names |
|---|---:|---|
| OD | 29 | Pure Boost; Flex Boost; Tube DR; 808; Gold Clon; D-Drive; Jimmy OD; Full DR; Beebee Pre; Beebee+; Black Rat; Grey Faze; Muffy; Full DS; Shred; Riet; MTL Zone; MTL Master; Obsessive Dist; Rumble Drive; Solo; Blues Mood; Blues Crab; Blade; TS9 Boost; ROD881; Tethys 21; TS Drive; Blackglass X8 |
| DY | 5 | NG(Noise Killer); Intel Reducer; Comp; Red Comp; Yellow Comp |
| FI | 3 | Touch Wah; Auto Wah; Q-Filter |
| MO | 14 | Phaser; Step Phaser; Flanger; Jet Flanger; Tremlo; Stutter; Vibrato; Pitch Shift; Rotary; Ana Chorus; Tri Chorus; Ring; Lofi; Slow Gear |
| DE | 9 | Digital; Analog; Real Echo; Tape; Mod; Reverse; PingPong; Crystal; Rainbow |
| RE | 6 | Room; Hall; Plate; Spring; Mod; Shimmer |
| EQ | 2 | 5 Bands EQ; Custom EQ |

**Subtotal conflict:** the source’s summary advertises62amps,65cabinets and67other effects (194total). Counting its M2-marked named rows gives **62amps,64cabinets and68other effects (also194)**. Cabinet rows are35 shared named selections plus29 **CT-** entries; their exact additional names are retained in research-state.json. Neither a missing cabinet nor an extra/unavailable effect is inferred. This is a documentation discrepancy, not a measured device library. Source spellings and Flanger/Jet Flanger descriptions calling them phasers remain qualified.

**Creative distinctions:** Pitch Shift is named, but ranges, scale intelligence, input-note polyphony and latency remain unverified. **Rainbow** is modulated pitched delay; **Crystal** combines modulation/shimmer in delay; **Shimmer** is reverb. They do not establish dry-path harmony or a tracking synth. Ring, Lofi, Stutter, Slow Gear and Reverse provide separate unusual processing choices. Touch Wah/Auto Wah/Q-Filter are inM2’s **FI**, not itsDY/MO groups; preserve the exact model’s category placement. Dedicated synth remains unverified. The later Guitar Sim module is distinct from this historical table and from acoustic-body IRs; exact acoustic/instrument targets remain unresolved. This is the instrument chain, not a verified headset-vocal algorithm inventory.

Repeated types andnine reported positions do not guarantee every arbitrary combination orevery later capture model fits. Historical10-slot MNRS/IR counts do not establish NAM A2 capacity, native versus conversion behavior, or unrestricted format compatibility. Factory fill, current complete library, display visual checks andcurrent USB host/stream support remain open. Exact LOBAJET search again exposes the retained three-month **Rp3,323,330,Habis,two variations** snapshot; no new condition/stock/bundle orcheckout certification. Older sources andoffers retained;no downloads,software installs ordevice operation.

## Prime P1

<!-- firmware-pitch:MOOER::Prime P1 begins -->
### Firmware and pitch audit — MOOER Prime P1

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2022-01-21 (manufacturer tutorial proxy). Official MOOER channel basic-use tutorial dated January 21, 2022 establishes public presentation by that date. Not verified first announcement/shipment; March 2022 press coverage is later. [launch 1](https://www.bilibili.com/video/BV1eq4y1k7ak/) |
| Firmware / latest verification | 1.3 acoustic firmware (historical tutorial label) — Located; latest status unverified. Official tutorial collection names P1 V1.3 acoustic firmware; exact payload version, release date and current latest status unresolved. Chinese P1 product explicitly documents V1.2 bass firmware, an older separate library. Current Prime APK supports P1, but Studio and September 2026 NAM/stem additions target other named models; do not transfer them or app version 4.0.0 to P1 firmware. No elapsed span calculated. [firmware 1](https://www.bilibili.com/video/BV1eq4y1k7ak/) [firmware 2](https://cn.mooeraudio.com/product/33.html) [firmware 3](https://www.mooeraudio.com/Downloads_xq/2.html) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Manufacturer-authored guitar-library appendix lists MOD Pitch Shift. Polyphonic/monophonic handling, interval range, wet-only capability and bass/acoustic firmware equivalence remain unverified. [pitch 1](https://manuals.plus/m/74886333f5e36da9aaac03cf0f48cb0ed9079e08ef0dd6aececf97a5419f50d1_optim.pdf) [pitch 2](https://images.static-thomann.de/pics/atg/atgdata/document/manual/540480_me_p1_manual_en.pdf) [pitch 3](https://cn.mooeraudio.com/product/33.html) |
| Pitch / preset recall | Four hardware-accessible A/B/C/D tones; CONTROL press cycles them. App editing/cloud support does not establish extra onboard bank capacity or independent pitch recall behavior. |
| Pitch / DSP resources | Appendix separates seven guitar effect categories. This is not a simultaneous ceiling or CPU percentage. Isolated Pitch Shift DSP allocation, repeated-block limits and current bass/acoustic chain constraints remain unverified. |
| Pitch / qualifications | Appendix extraction has consistent shifted glyphs (Pitch Shift appears as 1JUDI 4IJGU-style text); entry identity was read with that limitation. No independent audio, latency or CPU measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER official P1 basic-use tutorial and Prime tutorial collection](https://www.bilibili.com/video/BV1eq4y1k7ak/) — Early P1 public-use presentation; later P1 V1.3 acoustic firmware title is undated in collection. (Manufacturer channel identity and January 21, 2022 timestamp read; collection titles checked).
- [Chinese manufacturer P1 product](https://cn.mooeraudio.com/product/33.html) — V1.2 bass firmware and split-frequency dual chains; not a current release date. (Exact P1 body read).
- [Prime support scope](https://www.mooeraudio.com/Downloads_xq/2.html) — P1 APK support; desktop and new feature scope exclude P1 from those specific named claims. (Current supported-model lists and September 2026 named additions checked).
- [Manufacturer-authored P1 manual with Tone appendix](https://manuals.plus/m/74886333f5e36da9aaac03cf0f48cb0ed9079e08ef0dd6aececf97a5419f50d1_optim.pdf) — MOD Pitch Shift changes pitch; no explicit polyphony or CPU cost. (20-page PDF text; exact P1 imprint/layout and MOD row checked with shifted-glyph limitation).
- [P1 manual V01.2022.01.19](https://images.static-thomann.de/pics/atg/atgdata/document/manual/540480_me_p1_manual_en.pdf) — A/B/C/D cycling and model-specific connectors; manual date is not a firmware release. (Original manufacturer PDF text, exact P1 title and CONTROL instructions).

<!-- firmware-pitch:MOOER::Prime P1 ends -->

<!-- model-images:MOOER::Prime P1 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Prime P1 — physical powered-on control surface**

[![MOOER Prime P1 — physical powered-on control surface](images/mooer-prime-p1-top-0d225cc35e72.jpg)](images/mooer-prime-p1-top-0d225cc35e72.jpg)

[Image source](https://www.mercatinomusicale.com/mm/a_mooer-prime-p1-e-footswich-gwf4_id7799808.html). Actual private-seller photograph shows the complete gray Prime P1 on a dark surface with its central green control ring visibly illuminated. Nearly overhead, with slight perspective; not a strictly perpendicular image. The GWF4 underneath is a separate wireless foot controller: its four switches and red 16 display are not built into the P1, which has no display or onboard footswitches. The [previous manufacturer overhead image](https://mooer.jp/cdn/shop/products/P1-BK-01.jpg?v=1663834044&width=1445) remains available for the black colorway layout.

**MOOER Prime P1 connector view**

[![MOOER Prime P1 connector view](images/mooer-prime-p1-rear-d362bd8851ab.jpg)](images/mooer-prime-p1-rear-d362bd8851ab.jpg)

[Image source](https://mooer.jp/products/mooerprimep1). Visually inspected angled view showing both quarter-inch audio sockets, central phones socket and side USB-C/charge indicator. Also checked the [straight audio-end photograph](https://mooer.jp/cdn/shop/products/P1-BK-05.jpg?v=1663834044&width=1445). Socket roles follow the exact P1 manual; no dedicated MIDI, external EXP, effects-loop or barrel-power connector shown.

</details>
<!-- model-images:MOOER::Prime P1 ends -->


Guitar/bass multi-effects;partial,checked2026-10-18. Distinct fromP2/M1. [Own manufacturer page](https://www.mooeraudio.com/products/180.html).

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Expression | Built-in/external/toe unverified;F-series wirelessfootswitch control documented. |
| K/F/B | One clickable CONTROL knob for volume/presets and hold-to-power; no separate footswitch/button is described in the manual layout. Visual count remains unchecked. |
| Display | Diagonal/color/touch unverified. |
| Processing / categories | **126effects**;basslibrary **73effects,10amps,dualchains**. Chinese page identifies bass firmware as **V1.2**, loaded through the app; dual chains split frequency. Longer manual appendix lists **OD 17; AMP 51; CAB 22; DYNA 4; MOD 12; DELAY 6; REVERB 5**: seven categories, **117 choices by addition**, versus advertised 126. Revision reconciliation and simultaneous ceiling remain unverified. |
| Memory | **Four A/B/C/D tones** accessible;factoryfilled/user/total library separation unverified. |
| Synth / acoustic | Synth unverified;acoustic/otherinstruments described asfutureupdates,not verified installed support. |
| Dimensions / mass | English page specifies **83×42×31mm;59g**, axes unstated. Manufacturer manual specifies **99.3 D ×55 W ×21 H mm;100g**; Chinese page agrees on dimensions/mass without axes. Conflict retained, not averaged. |
| I/O | Manual: **1/4-inch input 2MΩ;1/4-inch output 100Ω;1/8-inch headphones 32Ω**. USB-C charging/OTG; Bluetooth **5.0**, wireless control **2.4G**. Balanced/stereo wiring unverified. |
| Power | **5V1A charging**,about2.5h. Internalpageconflict: **1900mAh/up-to4.5h** features versus **2000mAh/about4h** specs. Manual: **1900mAh/4.5h**; Chinese page **2000mAh/4.5h**. Manual requires **USB-C-to-A cable** for charging and OTG; phone adapter, power bank or computer USB may charge. Actual draw and charging/playback concurrency unverified; no barrel polarity established. |
| Editor / platforms | PrimeApp iOS/Android viaBluetooth;USB-OTG recording documented,format/driverlimits unverified. [Current Prime downloads](https://www.mooeraudio.com/Downloads_xq/2.html) lists P1 forAndroid/HarmonyOS APK,butdesktopStudio listsP2/S1/M1/M2,notP1;do notborrow theirdesktopeditor orNAM additions. |
| IR / NAM / capture | MNRS-basedfactory modeling;userIR/nativeNAM/convertedNAM/capture import unverified. |
| Practical features | Tuner,10metronomes,40drumpatterns,80slooper. Looperchannels/scenes unverified. |
| IDR price | ExactShopeequeries foundnoqualifiedhardwareoffer. Used/new amounts,seller/item,condition,stock,bundle,warranty,voucher unverified. |

### Prime P1 — direct analog expression audit

Checked2026-10-19. [MOOER-authored V01.2022.01.19 manual, printed pp3–6,9](https://images.static-thomann.de/pics/atg/atgdata/document/manual/540480_me_p1_manual_en.pdf), identifies P1 and publisher; complete layout/specification inventory has instrument input, main output, dedicated1/8in phones and USB charging/OTG, **no analog EXP input**. F-series wireless control is separate. The clickable CONTROL knob cycles A/B/C/D; no onboard foot-operated down/up. Manual55W×99.3Dmm and conflicting English-page83×42×31mm both fit; original dimension/mass conflict remains unresolved. Direct-EXP volume position/range/bypass/headphone/tail/loop coverage is inapplicable; wireless volume capability remains unaudited. No hardware or stock test. This supersedes earlier external-input uncertainty without transferring P2/M1 capabilities.

<!-- comparison evidence ends -->

Primary-source follow-up checked 2026-10-18: [MOOER manual, V01.2022.01.19, manufacturer-authored distributor copy](https://images.static-thomann.de/pics/atg/atgdata/document/manual/540480_me_p1_manual_en.pdf), printed pp.3–9; [MOOER Chinese P1 page](https://cn.mooeraudio.com/product/33.html). Manual identity matches P1 title, MOOER publisher and model-specific layout. CONTROL LED colors identify A/B/C/D; brightness follows volume, slow blinking warns of low battery; charge LED is red while charging and green when complete. These indicators do not establish a screen diagonal or touchscreen. Factory fill, category census, simultaneous processing ceiling and audio format remain unresolved.

Effect-library audit checked 2026-10-18: [manufacturer-authored 20-page P1 manual copy, Tone appendix, PDF pp.11–18](https://manuals.plus/m/74886333f5e36da9aaac03cf0f48cb0ed9079e08ef0dd6aececf97a5419f50d1_optim.pdf). Title, publisher address, P1 controls and electrical specifications match the shorter manufacturer manual. Extracted glyphs are shifted; category numbering was read from the PDF text, not from the mirror’s summarized “Various” rows. DYNA has four entries numbered 19–22, not evidence of 22 dynamics choices. The seven lists total 117, nine fewer than the advertised 126; no unsupported missing models were invented. These counts describe the appendix’s guitar library, not the later 73-effect bass firmware, memory slots or simultaneous blocks. MOD includes pitch and ring processing, which alone do not verify a synth engine. App bank capacity and factory-filled memory remain unresolved.

## Prime P2

<!-- firmware-pitch:MOOER::Prime P2 begins -->
### Firmware and pitch audit — MOOER Prime P2

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2023-08-15 (manufacturer announcement index proxy). Chinese manufacturer news index assigns August 15, 2023 to the exact P2 launch announcement. Linked WeChat article could not be opened; index date is an announcement proxy, not verified first worldwide shipment. Later autumn regional coverage is separate. [launch 1](https://cn.mooeraudio.com/bews/p-48-12.html) |
| Firmware / latest verification | 2.5.0 — Latest verified. Current manufacturer changelog explicitly labels P2 V2.5.0 device firmware, unlike a package-only inference. Adds NAM A2 tone-file loading. Android 4.0.0 separately adds stem separation and A2 Lite/mobile import; that app version is not device firmware. Payload not installed or independently inspected. [firmware 1](https://www.mooeraudio.com/Downloads_xq/2.html) |
| Firmware / release date | 2026-09-22 (day precision) |
| Firmware / release-to-update duration | 3.10 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Exact P2 V01 manual includes Pitch shift among MOD effects. Explicit polyphonic/monophonic classification, interval range and wet-only controls not established in this manual; generic search results labelled P2 can contain unrelated GE effect tables and were excluded. [pitch 1](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf) [pitch 2](https://cn.mooeraudio.com/product/65.html) |
| Pitch / preset recall | 80 editable factory-filled slots (20 banks ×4); SAVE stores edited tones before switching, otherwise changes are discarded. Pitch setting recall follows general preset workflow; no hardware test. |
| Pitch / DSP resources | Manufacturer confirms dynamic loading and module reuse; manual permits adding and reordering modules. Maximum simultaneous count, pitch allocation/overload rules and isolated DSP percentage remain unverified. Nine category types are not a DSP cost. |
| Pitch / qualifications | No independent chord-tracking quality, latency or CPU measurement. Current complete pitch inventory still requires exact P2 firmware/app verification. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [MOOER Chinese launch news index](https://cn.mooeraudio.com/bews/p-48-12.html) — August 15, 2023 announcement-index date, used as a qualified proxy. (Exact P2 title/date row read; linked WeChat article unavailable).
- [Prime Series manufacturer downloads and firmware changelog](https://www.mooeraudio.com/Downloads_xq/2.html) — P2 firmware 2.5.0 September 22, 2026; separate Android 4.0.0 features and version. (Current P2 package entries and explicit device-firmware section read).
- [Prime P2 original English manual V01.2023.09.21](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf) — P2 pitch shift, add/reorder workflow and 80 editable presets; no explicit polyphony or DSP cost located. (62-page manufacturer PDF text; title and editing/preset/chain sections checked).
- [Prime P2 Chinese manufacturer product](https://cn.mooeraudio.com/product/65.html) — Dynamic module loading and reuse; category counts do not establish concurrency or CPU percentage. (Exact model product body read).
- [Prime P2 manufacturer global product](https://www.mooeraudio.com/products/200.html) — Exact P2 identity and original effects/preset context; not a firmware-date source. (Current indexed product text checked against existing canonical record).

<!-- firmware-pitch:MOOER::Prime P2 ends -->

<!-- model-images:MOOER::Prime P2 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Prime P2 powered-on top view**

[![MOOER Prime P2 powered-on top view](images/mooer-prime-p2-top-e0081a201f48.png)](images/mooer-prime-p2-top-e0081a201f48.png)

[Image source](https://mooer.jp/products/mooer-prime-p2). Visually inspected exact black P2 powered-on face view with illuminated 1A Modern Hi gain preset, A–D selection and green strip. Slightly oblique near-overhead view; strictly perpendicular overhead photograph remains pending.

**MOOER Prime P2 connector views**

[![MOOER Prime P2 connector views](images/mooer-prime-p2-rear-ef2cf4436344.png)](images/mooer-prime-p2-rear-ef2cf4436344.png)

[Image source](https://mooer.jp/products/mooer-prime-p2). Visually inspected angled connector view showing audio input/output and phones at one end, plus side MIDI IN, USB-C, power/lock button and reset pinhole. Also inspected the [straight audio-end view](https://mooer.jp/cdn/shop/files/Prime-P2-Black-02.png?v=1698731645&width=1445); both views are exact black P2. Connector functions follow the model manual, not shape alone.

</details>
<!-- model-images:MOOER::Prime P2 ends -->


Checked 2026-10-17; partial. Guitar multi-effects with documented bass updates and a processed headset-microphone path. Original manufacturer manual V01.2023.09.21 is hosted by RockBoard; newer firmware changes supersede historical counts and gestures where specified.

| Field | Finding |
|---|---|
| Expression | No built-in treadle, toe switch or EXP socket in the manual layout. MIDI expression assignment remains unverified. |
| Knobs / footswitches / buttons | 0 rotary; 0 built-in footswitches; 1 power/lock button plus recessed forced-off reset. Optional F4 is separate. [Manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf). |
| Display | Touchscreen: 1.3-inch marketing versus 1.28-inch specification; hardware color/monochrome not established. [Product](https://www.mooeraudio.com/products/200.html). |
| Simultaneous blocks | Ceiling unknown; nine historical category types are not a concurrency claim. Reorderable chain. |
| Category choices | V01: OD19, Amp52, Cab25, Dyna4, Filter3, Mod14, Delay9, Reverb6, EQ2. [Manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf). |
| Memory | 80 factory-filled editable slots, 20×4; save before switching. No separate factory bank established. |
| Synth / acoustic | Dedicated synth architecture unverified. Guitar Sim added in 2025; exact acoustic algorithms unresolved. |
| IR / captures | Original 10 GNR and 10 GIR slots; third-party IR loading; MNRS proprietary files distinct from NAM. IR limits and onboard capture unverified. [Product](https://www.mooeraudio.com/products/200.html). |
| NAM | 2026-09-22 P2 firmware2.5.0 says NAM A2 loading; Android4.0.0 says A2 Lite/mobile import. Architecture wording differs; unrestricted NAM, A1 conversion and capacity unverified. [Releases](https://www.mooeraudio.com/Downloads_xq/2.html). |
| Ports | 6.35mm TS input2MΩ; TRS output100Ω; 3.5mm headset/headphones32Ω; 3.5mm MIDI; USB-C charging/audio/OTG. Stereo output needs TRS-to-two-TS breakout. MIDI wiring and USB channel/rate/driver details unverified. [Product](https://www.mooeraudio.com/products/200.html). |
| Vocal path / routing | Headset mic has compressor/EQ/reverb, separate from instrument. Mixer handles vocal/Bluetooth/USB/instrument; USB fader controls outgoing OTG. Global cab bypass/EQ. [Manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf). XLR, phantom and harmony are not established. |
| Dimensions / weight | 120L×64W×21H mm;152g. [Product](https://www.mooeraudio.com/products/200.html). |
| Power | USB5V/2A charging requirement, not measured operating draw;3000mAh. Product lab figures5h runtime/2.5h charging; manual prose6h/3h conflicts with its5h/2.5h specifications. Operation while charging documented. Barrel polarity inapplicable to listed USB power; negotiated USB behavior unverified. |
| Wireless / software | Bluetooth5 audio/app;2.4GHz F-series control. Prime iOS/Android editor; Studio management for backups/updates/IR, with Win/Mac packages. Drivers/updaters are not additional editor platforms. [Product](https://www.mooeraudio.com/products/200.html), [releases](https://www.mooeraudio.com/Downloads_xq/2.html). |
| Looper / drums | Product:10×8min=80min storage;56 grooves+4 metronomes. Manual p49 says80-second, conflicting with p40 and product. Signal-triggered recording, overdub, saved songs, synchronized count-in; factory reset deletes loops. F4 pairs singly and works without app afterward. [Product](https://www.mooeraudio.com/products/200.html), [manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf). |
| Firmware qualifications | 2024-05-16 Studio1.6.8 adds10 bass amps/10 bass cabs,10 OD and30 CT cabs; tuner430–445Hz initially435Hz after updating: set440Hz or reset after backup. 2024-08-27 adds further bass content. 2025-09-18 Studio2.3.8 notes Guitar Sim, Preamp/Entire Amp split, Drive MNRS, loop import/export and Studio WAV. 2025-01-05 revises UI/lock/tap/wireless logic. 2026 Android4 adds stem separation. Editor and device versions differ. [Releases](https://www.mooeraudio.com/Downloads_xq/2.html). |
| Scenes / remaining gaps | Scenes, spillover, maximum simultaneous blocks, current complete algorithm counts, IR specification, MIDI expression, screen color and qualified new/used asks remain unresolved. |
| Regional architecture / memory qualification | The [Chinese manufacturer page](https://cn.mooeraudio.com/product/65.html), checked2026-10-17, explicitly supports dynamic module loading and module reuse; simultaneous ceiling remains unknown. Its launch134 total equals52 amps+25 cabs+57 other effects, not134 simultaneous blocks. Prose describes10 freely loadable and80 preset-cached amp/cab GNR/GIR or third-party cabinet data positions; this does not establish80 extra independently editable IR slots. Current firmware capacity still needs verification. |
| Regional power conflict | The [Chinese manufacturer specification](https://cn.mooeraudio.com/product/65.html) gives5h runtime and3h charging; global specification gives5h/2.5h, while V01 manual prose gives6h/3h. Preserve these source-specific claims; no measured runtime or hardware revision explanation is established. |

| Condition / IDR evidence | Seller / item / qualifications |
|---|---|
| New | No condition-qualified hardware ask verified. |
| Used | No condition-qualified hardware ask verified. |
| Condition unresolved: Rp2,625,470 | [MICKEY MOUSE SHOP,19700013/25882729171](https://shopee.co.id/Efek-Gitar-MOOER-Prime-P2-Intelligent-Smart-Multi-Effects-Processors-1.3-Inch-Touchscreen-Pedal-Guitar-Elektrik-Akustik-Bass-Bluetooth-Android-IOS-Distortion-Overdrive-Looper-Cabinet-Simulator-Metronome-Drum-Machine-IR-Loader-i.19700013.25882729171); observed2026-10-17, JS-limited cached page; Toko Sedang Libur. Search cache Jakarta Pusat versus newer page Jakarta Utara; stale delivery dates. Working condition, stock, selected variant, F4/charger bundle, warranty, voucher, shipping/tax and final total unresolved. Not live-stock confirmation. |

The Rp825,000 F4 accessory item19700013/28803822643 is excluded from P2 hardware pricing. No software, firmware, dependencies or manual files were downloaded for this pass.

### Prime P2 — direct analog expression audit

Checked2026-10-19. [MOOER-authored V01.2023.09.21 manual, printed pp5–7,12](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P2_Manual_EN.pdf), matches P2 title, publisher and controls. Complete connector inventory lists instrument TS input, TRS stereo output, headset/phones, MIDI and USB-C; **no analog EXP input**. The3.5mm MIDI socket is not an analog expression jack. Direct-EXP volume scope/position/min/max/bypass/headphone/tail/looper coverage is inapplicable; MIDI expression remains unverified. Touchscreen preset selection and optional wireless F-series controller do not provide onboard foot-operated down/up. Existing64W×120Lmm chassis fits; dedicated headset/phones retained. Later firmware changes remain separately qualified; no stock refresh, downloads or hardware test.

## Prime S1

<!-- firmware-pitch:MOOER::Prime S1 begins -->
### Firmware and pitch audit — MOOER Prime S1

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-03-13 (manufacturer announcement index proxy). Exact Chinese manufacturer S1 launch row dated March 13, 2024; announcement-index proxy, not verified first worldwide shipment. Earlier late-2023 seller/distributor leads are not established as first release; March 27 official video is later presentation. [launch 1](https://cn.mooeraudio.com/bews/p-48-12.html) |
| Firmware / latest verification | 1.3.4 — Located; latest status unverified. Historical explicit S1 device-firmware anchor, not current latest: adds bass amps/cabs/presets. Newer September 21, 2026 Chinese S1/M1 2.0.0 firmware-labelled NAM A2 update and September 22 English packages exist; exact installed version mapping is unverified. January shared M1/S1 text says device 1.1.0, which is ambiguous against earlier S1 1.3.4 and is not silently treated as an S1 downgrade. Android 4.0.0 stem separation is separate; no newer package-only date used in span. [firmware 1](https://www.mooeraudio.com/Downloads_xq/2.html) [firmware 2](https://cn.mooeraudio.com/Downloads_xq/1.html) |
| Firmware / release date | 2024-08-27 (day precision) |
| Firmware / release-to-update duration | 0.46 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Regional S1 version 1.3.5 inventory explicitly names MO Pitch Shift. Polyphonic/monophonic classification, interval limits, fully wet capability and current complete pitch inventory remain unverified. [pitch 1](https://mooer.jp/pages/mooer-prime-s1-m1-m2) [pitch 2](https://mooer.jp/products/mooer-prime-s1) |
| Pitch / preset recall | 40 tone locations (10 banks ×4), selectable by A–D; Prime app edits/stores tones. Factory-filled subset and independent pitch recall test remain unverified. |
| Pitch / DSP resources | Regional 1.3.5 table reports eight effect blocks without repeated effect types. Pitch Shift occupies MO rather than an additional free block. Current firmware allocation, isolated pitch DSP percentage and overload behavior remain unresolved; block count is not CPU usage. |
| Pitch / qualifications | Historical version inventory does not invalidate later NAM/MNRS additions. No independent chord-tracking, latency or DSP measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Chinese manufacturer launch news index](https://cn.mooeraudio.com/bews/p-48-12.html) — Qualified announcement-index proxy, not shipping confirmation. (Exact S1 launch title and March 13, 2024 date checked).
- [English Prime support](https://www.mooeraudio.com/Downloads_xq/2.html) — Explicit S1 1.3.4 August 27, 2024; newer 2.0.0 packages and shared January version ambiguity. (Current packages and historical dated S1 firmware statements read).
- [Chinese Prime support](https://cn.mooeraudio.com/Downloads_xq/1.html) — September 21, 2026 S1/M1 2.0.0 NAM A2 update; August 2024 S1 device version. (Current NAM A2 and historical S1 entries read).
- [Japanese Prime comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2) — Pitch Shift, eight blocks without repeats, 40 slots. Version-qualified. (Exact S1 1.3.5 column and effect rows checked).
- [Japanese exact S1 product](https://mooer.jp/products/mooer-prime-s1) — App editing and preset selection; not a CPU or polyphony claim. (Product operation/preset context read).

<!-- firmware-pitch:MOOER::Prime S1 ends -->

<!-- model-images:MOOER::Prime S1 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Prime S1 powered-on top view**

[![MOOER Prime S1 powered-on top view](images/mooer-prime-s1-top-c03457cf473b.jpg)](images/mooer-prime-s1-top-c03457cf473b.jpg)

[Image source](https://mooer.jp/products/mooer-prime-s1). Visually inspected exact gradient Prime S1 overhead, illuminated 2-A display, four switch LEDs and battery/Bluetooth/wireless indicators. Display artwork is not a measured runtime or current-firmware claim.

**MOOER Prime S1 rear ports**

[![MOOER Prime S1 rear ports](images/mooer-prime-s1-rear-9d9e398877f8.jpg)](images/mooer-prime-s1-rear-9d9e398877f8.jpg)

[Image source](https://mooer.jp/products/mooer-prime-s1). Visually inspected complete rear: INPUT, separate OUTPUT L/R, recessed MASTER thumbwheel, PHONES, USB-C and ON/OFF POWER slider. No barrel-power, dedicated MIDI, external EXP or effects-loop connector shown; USB functions follow the exact model documentation.

</details>
<!-- model-images:MOOER::Prime S1 ends -->


Portable guitar/bass multi-effects; checked2026-10-18, partial. Distinct from P1/P2/M1/M2. Ownership andvocal processing unverified. Bass membership requires the documented later firmware,not launch-page sibling inference.

| Field | Finding / qualification | Evidence |
|---|---|---|
| Processing / regional1.3.5 census | Explicit S1 **1.3.5** column: **149=OD19+AM62+CA35+DY4+MO15+DE6+RE5+EQ3**, **8 blocks**, no repeated types; **40 preset locations**, factory fill unknown. Historical regional inventory, not current installed firmware. [Exact-model census](#prime-s1--regional135-census-and-creative-boundaries). | [Japanese MOOER comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2) |
| Memory / regional1.3.5 locations | **40 locations=10 banks×4**, explicit S1 column; factory-filled/blank split and later-firmware equivalence unknown. Supersedes earlier missing total, not the retained factory-fill uncertainty. | [Japanese MOOER comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2),checked2026-11-06 |
| Expression / toe | Built-in/external/toe expression unverified. F4 wireless foot control is not proof of EXP input. | Unresolved |
| Knobs / footswitches / buttons | Master dial and4 multifunction footswitches documented;complete rotary/button census pending visual/manual audit. | [English product][S1-EN] |
| Display | LED digital display;diagonal,color/touch unverified. | [English product][S1-EN] |
| Processing / category choices | English prose126 effects/tone presets versus feature list128;Chinese128. Preserve count discrepancy;not a patch-memory orsimultaneous-block count. Per-category census andDSP ceiling unknown. | [English][S1-EN];[Chinese][S1-CN] |
| Factory / user / total memory | Separate factory-filled,user,total preset-memory counts unverified. | Unresolved |
| Dimensions / weight |240×70.2×31.9mm,axes unlabeled;350g,mass basis unstated. | [Chinese product][S1-CN] |
| I/O |6.35mm mono input2MΩ;6.35mm stereo outputs100Ω;3.5mm stereo phones32Ω;USB-C;Bluetooth5.0 stereo playback and2.4GHz wireless control. Complete connector/balancing audit pending. | [Chinese product][S1-CN] |
| Power / battery / USB |2000mAh rechargeable lithium;up to4.5h;DC5V2A charging throughUSB-C. Mobile power-bank operation documented;charge duration andDC-barrel polarity unverified. | [Chinese product][S1-CN] |
| IR / loading |Third-party IR through MOOER STUDIO:10 loading positions+40 cache positions,not50 simultaneous IRs. File format/length unverified. | [Chinese product][S1-CN] |
| Synth / acoustic | Dedicated synth/acoustic simulation unverified;later MNRS support is not proof of either. | Unresolved |
| Editor / software | MOOER STUDIO MS_For_S1_V2.0.0 Windows/Mac listed2026-09-22;Prime Android4.0.0 also listed. Manufacturer directs Apple users toAppStore;minimum OS andiOS version unknown. | [Exact S1 release notes][S1-FW] |
| Bass / firmware |Studio1.6.9 notes2024-08-27 explicitly name **S1 firmware1.3.4**,adding bass amp/cabinet modules andbass presets. App2.0.0 notes2024-12-29 also addS1 Bass. Launch Chinese guitar-only statement is historical. | [Manufacturer notes][S1-FW] |
| NAM / proprietary capture |2026-09-21 S1/M1 Studio2.0.0 notes say **NAM A2 loading**;arbitrary native .nam versus conversion,model restrictions andmobileS1 import remain unverified. January2026 notes addMNRS andGNR import. Do not borrow P2/M2-only NAM-A2 lite claims. | [Manufacturer notes][S1-FW] |
| Looper / drums / live |80s looper withoverdub/undo,40 drum grooves,10 metronomes,tuner,USB/OTG mobile recording. F4 can extend4 onboard switches to8;buffering/routing/recording formats unverified. | [English][S1-EN];[Chinese][S1-CN] |

### Separate IDR hardware asks

| Condition / access | Amount / qualification | Source |
|---|---|---|
| Used | Unknown;no condition-qualified ask. | — |
| New | Unknown;no condition-qualified ask. | — |
| Condition-unverified voucher ask |**Rp1,964,375**,LOBAJET,Jakarta Barat,shop70636842/item44112348973;four-month opened cache. Body saysDengan Voucher,BelanjaRp500RB/Diskon50%;eligibility andfinal total unknown,do not apply a further50% reduction. May29 search versusJun9 opened delivery text stale. Condition,stock,selected variant,bundle,warranty unknown. | [Exact item](https://shopee.co.id/MOOER-PRIME-S1-Multi-Effect-Guitar-Intelligent-Pedal-Effector-Efek-Gitar-Terbaru-dari-MOOER-i.70636842.44112348973) |
| Condition-unverified indexed ask |**Rp1,700,000**,Biefa collection,Kab.Sukabumi,shop219366644/item51457976087;four-month index,direct cache miss. Condition,working state,stock,variant,bundle,warranty,voucher anddelivered total unknown;small seller inventory is not proof of used condition. | [Exact item](https://shopee.co.id/mooer-prime-s1-i.219366644.51457976087) |

Checked2026-10-18. Not completed sales,current stock orqualified new/used range. Late-delivery compensation is not a purchase discount. No downloads,installations orfirmware execution.

English page lists S1_Manual_EN.pdf;original manual/panel,complete library,memories,editor minimum OS,exact NAM format andfirmware-dependent features require further verification. The directly opened release index now listsSeptember2026 versions,where search cache retainedJanuary2026packages;newer direct text used without erasing historical release distinctions.

[S1-EN]: https://www.mooeraudio.com/products/201.html
[S1-CN]: https://cn.mooeraudio.com/product/72.html
[S1-FW]: https://cn.mooeraudio.com/Downloads_xq/1.html

### Prime S1 — original-manual controls and recording

Checked2026-10-18: [manufacturer-authored owner's manual mirror](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P_S1_BK_Manual_EN.pdf),15PDFpages/12printed,exact S1 layout andinstructions. Revision/date not printed in retrieved text;not assumed identical to current S1_Manual_EN.pdf. Full text read;no visual inspection ordownloads. This older126-effect manual does not certifySeptember2026 NAM features.

| Field | Manual finding / qualification |
|---|---|
| Knobs / footswitches / buttons | Text-derived **1 MASTER rotary,4 A/B/C/D footswitches,0 separate buttons**;power switch additional. Visual confirmation pending. |
| Expression / toe | No treadle/EXP socket in complete layout inventory;external expression/toe support still unverified. |
| Display / conflict | Preset-selection prose calls screen **LCD**,versus product **LED digital display**. Retain technology conflict;diagonal,color,touch unknown. |
| Dimensions / weight | Explicit **D240×W70.2×H31.9mm,350g**;resolves axes only,not mass basis. |
| I/O / output clarification | Layout has **two main L/R outputs**;specification calls6.35mm jack mono. Stereo pair,not proof each socket isTRS stereo/balanced. |
| Factory / user memory | Four patches perselected bank viaA–D;total bank count andfactory/user split remain unknown.128 advertised effects is not patch-memory capacity. |
| Looper / synchronization | SyncON gives4-beat count-in andlinked drum/looper start/stop;tempo/groove cannot change during recording. Drums may mute butnotstop. SyncOFF recording triggers oninput. |
| Editor / USB recording | App MIXER adjustsOTG recording,playback andinstrument levels. Monitor viaOUTPUT/phones;USB-C→A cable recommended. Channel count,format anddryreamping unverified. |

Remaining:original-host revision,visual panel,full effect/memory census,NAM A2 restrictions andqualified prices. Product126/128 andLCD/LED conflicts remain open.

### Prime S1 — Japan-site library and operating qualifications

Checked2026-10-18 against [MOOER Japan/LEP's exact S1 tutorial](https://mooer.jp/pages/prime-s1),linked from the manufacturer's Japanese regional site. Tutorial has no visible publication date orfirmware baseline;do not promote its current-as-written counts to a completeSeptember2026 library audit.

| Field | Regional primary evidence / qualification |
|---|---|
| Processing / category choices | Tutorial gives **52 amp choices and19 drive choices**. Other categories andsimultaneous ceiling unresolved;these choices do not establish52preset memories orresolve126/128 advertised totals. |
| Power / charging operation | Explicitly usable **while charging**. Does not establish charging duration,USB audio format orbarrel operation. |
| Editor / mobile setup | Prime app fromGooglePlay/AppleAppStore;select StompSeries→S1 andscan unit QR toconnect. Fine editing happens inapp;on-unit control is volume/footswitches. Minimum OS andcurrent iOS version unverified. |
| Live / bank-direction conflict | Japan tutorial says **A+B bank up,C+D bank down**;English original manual p7 says **A+B down,C+D up**. Preserve reversed instructions;actual firmware behavior untested. Both useB+C fordrum/looper mode. |
| Live / tuner exit | Japan tutorial:any footswitch exits tuner. English manual says hold any switch1s toenter butdoes not specify exit ininspected section. No conflicting entry behavior inferred. |

NAM followup found explicit native/converted distinctions for other MOOER families,butnotS1. Do not transfer GE1000/GS1000 nativeA2Lite orGE300 conversion claims. The existing Chinese S1/M1 NAM A2 announcement remains qualified;its exact architecture,conversion andfile constraints are unresolved. No software,files orfirmware downloaded orrun.

### Prime S1 — manual live controls and charging indicators

[Exact S1 original-manual mirror](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P_S1_BK_Manual_EN.pdf),printedpp7–9;checked2026-10-19. Earlier126-effect document;firmware revision unprinted. No device operated.

| Field | Evidence / qualification |
|---|---|
| Looper / physical operations | In looper mode,A arms input-triggered recording andcontrols play/overdub;B stops,holdB deletes recordedtrack(displayLD). D starts/stops drums. C enters tapmode;manual specifies morethanthree taps,then3secondsidle exits. HoldC2seconds entersgroove selection,C/D changegroove,3secondsidle exits. These are mode-dependent assignments,notextrafoot controls. |
| Power / indicator meanings | Lowbattery blinksred;charging indicator lightswithsupply andturnsgreen whencomplete. No charge-duration specification established. |


### Prime S1 — release-note scope and live-control delay

[Manufacturer Prime release notes](https://cn.mooeraudio.com/Downloads_xq/1.html),checked2026-10-19;no packages downloaded orfirmware operated.

| Field | Evidence / qualification |
|---|---|
| Firmware / B+C protection delay | Studio1.6.9 notes2024-08-27 explicitly assignS1firmware1.3.4 andaddB+C dual-press accidental-trigger delay. Duration unspecified forS1. The0.3second requirement appears under earlierP2-only1.6.8 notes;do nottransfer it. |
| Editor / track separation scope | Prime4.0.0 notes2026-09-22 explicitly nameS1/M1/P2/M2 fortrack separation. Algorithm,stems,local/cloudexecution andexportformats unverified;notproof ofmultitrackUSBchannelcount. |
| NAM / mobile restriction | Same release assigns mobileNAM-A2lite fileimport specifically toP2/M2. S1’s separate2026-09-21 desktopA2-loading announcement doesnotestablish mobileimport,arbitrary.nativeNAMcompatibility orconversionworkflow. |


### Prime S1 — direct analog expression screen

Checked2026-10-19. [Manufacturer-authored S1 manual, printed pp4–7,12](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_P_S1_BK_Manual_EN.pdf), exact model/layout; revision remains unprinted. Complete connector inventory has instrument input, L/R outputs, dedicated3.5mm phones and USB; **no analog EXP input**. Direct-pedal volume across presets fails; direct-EXP position/min/max/bypass/headphone/tail/loop coverage is inapplicable. Wireless expression remains unverified. Manual70.2W×240Dmm exceeds preferred depth; rotating the housing still leaves240mm beyond preferred width. Preset workflow is bank pairs thenA–D, not documented sequential patch down/up. Previously preserved English/Japan bank-direction conflict remains unresolved. Master knob and app mixer are not direct expression assignment. No hardware test, firmware installation or stock refresh.

### Prime S1 — regional1.3.5 census and creative boundaries

Checked **2026-11-06** against [MOOER Japan/LEP’s comparison](https://mooer.jp/pages/mooer-prime-s1-m1-m2), explicitly labelled **S1 version1.3.5**. The S1 column itself was checked, rather than inheriting M1/M2 specifications. It reports **eight effect blocks**, no repeated types, and **40 locations (10 banks×4)**. Factory-filled/blank split and unrestricted concurrency remain unverified. The earlier126/128 launch figures remain historical;149 is the regional version-qualified total, not a correction retroactively applied to launch firmware.

| Category | Count | Exact non-amp/cab choices |
|---|---:|---|
| OD | 19 | Pure Boost; Flex Boost; Tube DR; 808; Gold Clon; D-Drive; Jimmy OD; Full DR; Beebee Pre; Beebee+; Black Rat; Grey Faze; Muffy; Full DS; Shred; Riet; MTL Zone; MTL Master; Obsessive Dist |
| DY | 4 | NG(Noise Killer); Comp; Touch Wah; Auto Wah |
| MO | 15 | Q-Filter; Phaser; Step Phaser; Flanger; Jet Flanger; Tremlo; Stutter; Vibrato; Pitch Shift; Rotary; Ana Chorus; Tri Chorus; Ring; Lofi; Slow Gear |
| DE | 6 | Digital; Analog; Real Echo; Tape; Mod; Reverse |
| RE | 5 | Room; Hall; Plate; Spring; Mod |
| EQ | 3 | 3 Bands EQ; 5 Bands EQ; Bass EQ |

The **52 non-amp/cab choices +62 amps (52 guitar/10 bass) +35 cabinets (25 guitar/10 bass) =149**. This count excludes external IR locations, drums and looper. Source spellings such as Tremlo/Riet are retained; Flanger/Jet Flanger descriptions call them phasers, a regional copy inconsistency rather than verified signal topology. The table’s absent MNRS field is historical: later manufacturer notes already document MNRS/GNR and NAM A2 loading. Architecture, file limits, conversion and current mobile support remain qualified separately.

**Creative distinctions:** Pitch Shift is named; ranges, scale harmony, input-note polyphony and tracking quality are unverified. Ring, Lofi, Stutter, Slow Gear and Reverse delay provide unusual processing. Touch Wah follows an envelope and Q-Filter is static filter processing; neither establishes a tracking synth. Dedicated synth and electric-to-acoustic simulation remain unverified. M2-only Shimmer/Crystal/Rainbow and additional drives are excluded. These choices share the reported blocks, not extra simultaneous positions.

The regional S1 section labels **240W×70.2D×31.9Hmm**, conflicting with the original manual’s D240×W70.2 labels; both orientations fail the preferred200×140mm rectangle. It marks S1 touchscreen unsupported at1.3.5 and supports wireless switching; this does not establish analog EXP. The comparison’s S1 instructions agree with the English manual on **A+B bank down, C+D bank up**, whereas the older Japan tutorial reverses them. Preserve all sources; no hardware test resolves installed behavior.

**Additional exact Shopee hardware lead:** [budi.toinc, shop52168887/item54354404589](https://shopee.co.id/Mooer-Prime-S1-inteligent-Efek-Multiefek-gitar-i.52168887.54354404589), **Kota Depok, Rp1,750,000**, five-month search snapshot. Direct reopening returned cache miss. New/used condition, working state, installed firmware, selected variant, stock, accessories/adapter, regional warranty, vouchers, shipping/tax and checkout total remain unknown. No condition inference from seller size or activity; not a current sale/stock guarantee. Older offers retained separately. No downloads, installs, seller contact or device operation.

## Red Truck

<!-- firmware-pitch:MOOER::Red Truck begins -->
### Firmware and pitch audit — MOOER Red Truck

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2017 (manufacturer stated release year). MOOER explicitly states in its Black Truck introduction that Red Truck was released in 2017. Exact first announcement/shipping day is unresolved; the later Black Truck date is not transferred. [launch 1](https://cn.mooeraudio.com/product/11.html) |
| Firmware / latest verification | Not verified — Unverified. No dated Red Truck firmware package or update procedure located in the checked product/manual. Product downloads list manuals in several languages. Analog/DC connector inventory without USB/MIDI does not by itself prove non-updatability. No elapsed firmware-support span calculated. [firmware 1](https://www.mooeraudio.com/product/Red-Truck-163.html) [firmware 2](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf) |
| Firmware / release date | Not verified (unknown precision) |
| Firmware / release-to-update duration | Not calculable from verified dates; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. REVERB SHIMMER adds high-pitched harmony to the reverb. This documents a pitched ambience component, not a dedicated whole-guitar transposer. Exact interval, chord tracking and polyphonic/monophonic classification are unverified. [pitch 1](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf) [pitch 2](https://www.mooeraudio.com/product/Red-Truck-163.html) |
| Pitch / preset recall | Five presets save module on/off combinations only, not effect parameters. The physical SHIMMER setting is not stored as a per-preset value; fully counter-clockwise turns it off. |
| Pitch / DSP resources | Six fixed sections: analog BOOST/DRIVE/DIST and digital MOD/DELAY/REVERB. Shimmer belongs to REVERB; no isolated shimmer DSP percentage, dynamic allocation figure or CPU meter located. |
| Pitch / qualifications | No documented wet-only drop-tuning range or independent pitch/latency/DSP measurement. Modulation and tuner functions do not establish polyphonic transposition. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Red Truck manufacturer product](https://www.mooeraudio.com/product/Red-Truck-163.html) — Analog drive sections, digital ambience, manual downloads. No firmware release shown. (Exact product, feature/specification and download body read).
- [Red Truck manufacturer-authored English manual, part 620010668](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf) — Five bypass-only presets; reverb SHIMMER; six-section chain. No updater documented. Manual revision/date not printed. (12-page original PDF text read; exact model and manufacturer imprint).
- [MOOER Chinese Black Truck product introduction](https://cn.mooeraudio.com/product/11.html) — Explicit retrospective statement that RED TRUCK was released in 2017; no exact first date supplied. (Manufacturer indexed text checked).

<!-- firmware-pitch:MOOER::Red Truck ends -->

<!-- model-images:MOOER::Red Truck begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**MOOER Red Truck powered-on top view**

[![MOOER Red Truck powered-on top view](images/mooer-red-truck-top-b4385d761987.jpg)](images/mooer-red-truck-top-b4385d761987.jpg)

[Image source](https://mooer.jp/products/redrtuck). Visually inspected exact Red Truck powered on, with illuminated tuner, knob indicators and footswitch rings. Slightly oblique near-overhead face view; a strictly perpendicular overhead photograph remains pending.

**MOOER Red Truck rear ports**

[![MOOER Red Truck rear ports](images/mooer-red-truck-rear-083e1d7416f4.jpg)](images/mooer-red-truck-rear-083e1d7416f4.jpg)

[Image source](https://mooer.jp/products/redrtuck). Visually inspected complete rear connector row: INPUT, FX LOOP RETURN/SEND, headphone-symbol cabinet-simulated output, OUTPUT L(MONO)/R, DC IN 9V 1A and cable restraint. The photo’s 1A marking supports the current product guidance; the older manual’s 300mA supply minimum remains recorded separately.

</details>
<!-- model-images:MOOER::Red Truck ends -->


Checked **2026-10-17**. Partial guitar multi-effects record, distinct from Black Truck. Bass/vocal suitability unverified.

| Field | Evidence / remaining limits |
|---|---|
| Processing / choices | Six sections: analog Boost/Overdrive/Distortion, digital Modulation/Delay/Reverb. Exact concurrent ceiling unverified. Japanese page: Mod4 (Tremolo/Phaser/Chorus/Flanger),Delay3 (Digital/Echo/Analog). Reverb alternatives unverified; PDF describes stereo reverb with adjustable shimmer and modulation,not separate named algorithms. |
| Presets | Japanese page describes **five module-on/off combinations**; Manual p4 explicitly says **effect parameters cannot be stored; only module on/off states**. Factory/user split and other memory unknown. |
| Expression | No analog EXP input in the complete own-manual connector inventory; fails direct analog expression path. Integrated treadle/toe not listed. [Original manual part620010668](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf). |
| Controls | Manual p3 lists **six footswitches: TAP plus1–5**. **25 rotary controls =23 parameter knobs+2 rhythm/subdivision selectors**, derived from complete textual module inventories (Boost3,Drive3,Dist5,Mod3+selector,Delay3+selector,Reverb6). **Four toggles**:Boost on/off,MidBoost,ModType,DelayType. Separate pushbutton count unverified; no visual panel audit claimed. |
| Display | Tuner documented; display diagonal,color,touch unverified. |
| Dimensions / weight | **370(D) ×96(W) ×51(H) mm;1200g**, exactly as both pages label axes. Do not silently transpose into presumed physical width; axis interpretation remains open. |
| I/O | ¼-inch input2MΩ;two¼-inch outputs100Ω;effects loop;dedicated speaker-simulated direct output for mixer/headphones. Manual p10: **CAB SIM OUT accepts mono/stereo¼-inch cable**;main L-only mono,L/R stereo;DC9V1A input. FX loop send/return documented;other connector claims remain unverified. Global page calls loop parallel;Japanese page locates it between Dist/Mod. Detailed topology unresolved. |
| Power | Global: **9VDC center-negative,adapter≥1A recommended**. Japanese page: **300mA consumption,no batteries**. PDF part620010668 specifies **9V±10%,supply≥300mA**; the current global≥1A recommendation remains current guidance. Older supply minimum,Japanese consumption andcurrent supplycapacity are distinct claims,not interchangeable device-draw values. USB-powered operation unknown. |
| Synth / acoustic | Specific synthesis/acoustic-simulation algorithms unverified. |
| IR / NAM / captures | UserIR,native/convertedNAM,proprietarycapture import unverified;fixed speaker simulation is separate. |
| Software / USB | Editor platforms,drivers,updaters andUSB audio/MIDI unverified. Global specification44.1kHz/24bit concerns processing,not USB-interface proof. |
| Looper / drums / live | Looper/drums/scenes unknown. Tuner mutes output; tap controls delay/mod separately or together. Carry case advertised;Indonesian bundle unverified. |

Sources: [manufacturer global Red Truck](https://www.mooeraudio.com/product/Red-Truck-163.html); [Japanese brand Red Truck page](https://mooer.jp/products/redrtuck). Japanese page’s Black Truck related-product paragraph is excluded from Red Truck specifications. Manual link exists; no complete manual or visual panel inspection claimed, and no files downloaded.

### Red Truck — separate IDR evidence

| Condition/channel | Observation and qualification | Source |
|---|---|---|
| New/used unverified;Indonesian retailer,notShopee | Melodia Musik,SKU Red-Truck: search cache **Rp3.689.000** (two-week crawl),opened body **Rp3.472.000** (ten-month crawl),both versusRp4.340.000. Conflicting snapshots,not a current price range. Both say Tersedia;search shows Jakarta/Bali/BSD available,Yogyakarta/Surabaya unavailable,while opened body uses warehouse codes. Checkoutstock,condition,edition,bundle,warranty,shipping,tax,voucher andwarehouse allocation unverified. | [Exact retailer hardware](https://www.melodiamusik.com/product/mooer-red-truck/) |

Separate confirmed new/used ShopeeID offers remain unknown; foreign listings are not converted to IDR.

### Red Truck — manufacturer manual text on mirror

[12-page owner manual transcription](https://manualsnet.com/mooer/red-truck), checked2026-10-17: exact Red Truck title,MOOER AUDIO CO.,LTD publisher,p11 specifications matching own product page. No revision/date printed in retrieved text; metadata year0 is not a publication year. Only document text used,not generated FAQs or visual interpretation. Original PDF bytes not inspected.

Manual pp3–4: LIVE/PRESET modes toggle with TAP+footswitch1;five stored bypass combinations recall with1–5. On p7 the loop is buffered between DIST/MOD,with SEND described as Dist output and RETURN as Mod input. Global parallel-loop wording remains unresolved rather than silently replaced. No files downloaded.

### Red Truck — control-count derivation and remaining source limit

Checked2026-10-17: [Japanese brand control inventory](https://mooer.jp/products/redrtuck) plus [manufacturer manual text on mirror](https://manualsnet.com/mooer/red-truck), pp5–6, distinguish parameter knobs from rotary tempo selectors and toggles. Six footswitches were already documented; toggles are not six additional stomp switches. The [brand-linked Japanese manual](https://cdn.shopify.com/s/files/1/0612/8477/8152/files/CPT1_Red_Truck_Manual_JP_V01_0.pdf?v=1758268886) failed web retrieval; its filename V01 does not establish revision equivalence to the undated English mirror. Dimensions and parallel-loop wording remain unresolved. No files downloaded.

### Red Truck — readable original manufacturer PDF on mirror

[Manufacturer manual PDF,part620010668](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf),12pages,checked2026-10-17 through web text. Exact product,company imprint andpartnumber verified;printed publication/revision date absent. Unlike the other mirror’s9V1A wording,this copy gives9V±10% and≥300mA on pp2/10/11. Do not flatten these versions into one timeless specification. Current own global product’s≥1A supply recommendation takes precedence for present supply guidance. PDF text also corroborates bypass-onlypresets,connectionlabels andsixfootswitches. No visual diagram inspection or local file download claimed.

### Red Truck — signal order and tap-control shortcuts

Checked2026-10-18 against [manufacturer PDF part620010668](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf),printedpp3,5–7. No device operation or visual panel inspection.

| Field | Manufacturer evidence / qualification |
|---|---|
| Routing / internal order | Text diagram specifies **input→Boost→Drive→Dist→Send/Return→Mod→Delay→Reverb→output**. This fixes the serial module order; it does not resolve the global page’s separate “parallel loop” wording or establish arbitrary reordering. |
| Live / tap-control shortcuts | Manual p7 assigns **3+4 to Delay+Mod**, **1+2 to Delay only**, **2+3 to Mod only**. TAP indicator: purple for both (default),red for delay,blue for modulation. These are simultaneous-switch shortcut commands; they are separate from the individual LIVE-mode effect-toggle assignments. No contradiction is established by the different numbers; physical operation remains untested. |
| Effects / boost range | Pure Boost offers **up to+20dB**; its Bass andTreble each±15dB. These are boost-section controls,not overall output-headroom specifications. |
| Effects / reverb additions | Shimmer fully counterclockwise removes shimmer; MOD DEPTH fully counterclockwise removes reverb modulation. Independent wet/dry,decay,tone andmodulation-rate controls remain; these adjustable additions are not separate named reverb algorithms. |

### Red Truck — direct-expression screening (2026-10-28)

[Exact manufacturer manual part620010668](https://medias.audiofanzine.com/files/mooer-red-truck-manual-480465.pdf), printed pp3–4,10–11, lists input, FX loop, CAB SIM output, L/R outputs and DC, with no EXP socket. Direct analog volume assignment therefore fails on this inventory. Five direct preset switches recall bypass combinations, not sequential up/down or stored parameter values. CAB SIM OUT serves headphones/direct use. Existing370D×96Wmm labels remain; the370mm side exceeds the preferred rectangle in either orientation. Pedal position/endpoints N/A; separate digital/bypass/tail/recorded-loop scope unknown. No hardware test.
