# GFI System

Source-backed guitar multi-effects; all records retain verification gaps.

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [Solis Ventus](#solis-ventus)
- [Synesthesia](#synesthesia)
<!-- brand-index ends -->

## Solis Ventus

<!-- firmware-pitch:GFI System::Solis Ventus begins -->
### Firmware and pitch audit — GFI System Solis Ventus

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-12 (retailer availability month). Thomann reports available since December 2024. Retailer availability proxy, not a proven worldwide first shipment day or prototype date. [launch 1](https://www.thomann.nl/gfi_system_solis_ventus_reverb_delay.htm) |
| Firmware / latest verification | 1.8.22 — Latest verified. Version 1.8.22 fixes incomplete saving of some settings before a restart and a 3-Heads Delay tone control bug. Version 1.8.21 added global switches for MIDI PC and CC, Dual Mono channel swapping and more stable MIDI clock reception. Firmware 1.8.0 and later requires SV Studio 1.6.0 or later. [firmware 1](https://gfisystem.com/downloads/solis-ventus) |
| Firmware / release date | 2026-12-21 (day precision) |
| Firmware / release-to-update duration | 1.97–2.05 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Dual (Digital/Pitch) combines pitched and digital delay; Ambiental and Spatium include pitched voices. Shimmer has two voice slots with upward/downward octave or other intervals. These are pitched delay/reverb processes; explicit polyphonic clean-transpose tracking guarantee not located. [pitch 1](https://storage.mixwave.co.jp/files/pro_audio/manual/gfi/SV-Algorithms-Reference-jp.pdf) [pitch 2](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J) [pitch 3](https://gfisystem.com/pedals/solis-ventus) [pitch 4](https://gfisystem.com/blog/solis-ventus-algorithm-faq) |
| Pitch / preset recall | 96 writable locations, 32×3. Engine choices/settings and expression setups save per preset; first 24 factory-filled locations are overwriteable. No hardware recall test. |
| Pitch / DSP resources | Two simultaneous delay/reverb algorithms in series, parallel or dual mono, plus separate dynamics/crossover. No pitch CPU percentage located; two engines do not imply 50% CPU per algorithm. Rev J memory allocation trades delay/looper time: 2.2s/40s, 4.4s/26s, 8.6s/disabled; this is audio-memory allocation, not pitch CPU cost. |
| Pitch / qualifications | Algorithm specifics read in manufacturer/distributor Rev C December 2024 reference and current FAQ; Rev E is now listed but its full body not read. Manual Rev J is March 2026; newer Rev N listed separately. No tracking/latency/resource measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-21 review date and original revision limits.

Earlier firmware evidence as of 2026-11-21 · Current exact-model manufacturer history lists 1.8.20 November 18, 2026: Firefly/Sweeper delays added; DSP-Y 3-Heads and LR Slapback timing fixed. Supersedes older 1.8.18/19 observations. Firmware 1.8.0+ requires SV Studio 1.6.0+; editor version is separate. No update installed.

Sources checked:

- [GFI System Solis Ventus downloads and release history](https://gfisystem.com/downloads/solis-ventus) — Firmware 1.8.22 is dated December 21, 2026, above 1.8.21 on December 11 and 1.8.20 on November 18. The editor requirement and manual revision are separate. (checked 2027-01-01).
- [Thomann Solis Ventus availability](https://www.thomann.nl/gfi_system_solis_ventus_reverb_delay.htm) — Available since December 2024; not exact worldwide shipment date. (Retailer exact-product page read).
- [GFI Solis Ventus firmware history](https://gfisystem.com/downloads/solis-ventus) — 1.8.20 November 18, 2026; two added delays and two fixes; SV Studio compatibility boundary. (Current manufacturer page read).
- [Solis Ventus Algorithms Reference Rev C, Japanese distributor edition](https://storage.mixwave.co.jp/files/pro_audio/manual/gfi/SV-Algorithms-Reference-jp.pdf) — Dual Digital/Pitch, Ambiental and Spatium pitch controls; no explicit polyphony guarantee. (Manufacturer-authored 27-page PDF read on official distributor).
- [Solis Ventus User Manual Rev J, March 2026](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J) — 96 presets, per-preset expression and settings, memory-allocation delay/looper tradeoff. (Manufacturer-authored original body read in reproduction; host summary excluded).
- [GFI Solis Ventus exact product](https://gfisystem.com/pedals/solis-ventus) — Two algorithms concurrently, arbitrary delay/reverb pairs and flexible routing. (Manufacturer page read).
- [GFI Solis Ventus Algorithm FAQ](https://gfisystem.com/blog/solis-ventus-algorithm-faq) — Shimmer combines two pitched voices including upward/downward octaves and other intervals. (Manufacturer FAQ read).

<!-- firmware-pitch:GFI System::Solis Ventus ends -->

<!-- model-images:GFI System::Solis Ventus begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Solis Ventus powered-on top-down view**

[![Solis Ventus powered-on top-down view](images/gfi-system-solis-ventus-top-821d6f26b25c.webp)](images/gfi-system-solis-ventus-top-821d6f26b25c.webp)

[Image source](https://gfisystem.com/pedals/solis-ventus). Official cream Solis Ventus photograph; Solar Wind preset text, coloured sliders and LEDs visibly lit. Full control surface shown.

**Solis Ventus rear connection edge**

[![Solis Ventus rear connection edge](images/gfi-system-solis-ventus-rear-cc2cbb748753.webp)](images/gfi-system-solis-ventus-rear-cc2cbb748753.webp)

[Image source](https://gfisystem.com/pedals/solis-ventus). Official rear edge with stereo inputs/outputs, AUX/EXP1, EXP2, USB-C, MIDI In/Thru-Clock and power visible. Photo label reads 9VDC/400mA; printed supply figure is not measured draw and does not replace the manual draw qualification.

</details>
<!-- model-images:GFI System::Solis Ventus ends -->


Checked 2026-10-28; **partial active guitar multi-effects**, not fully verified. Instrument-level quarter-inch audio and independent dual engines with separate dynamics/crossover processing support inclusion; ordinary-guitar use is the intended application, not a specialized-pickup system. Bass/vocal suitability and ownership unverified. Discovery-stage wording retained below is historical; this summary governs current admission.

<!-- comparison evidence begins -->
| Field | Evidence / qualification |
|---|---|
| Expression | No treadle in Rev J text controls inventory; EXP1¼-inch shared with Aux, optimized10kΩ tip-to-wiper; EXP2⅛-inch any pot resistance tip-to-wiper or5V/10V CV. Older quickstart says10kΩ for both. Assignments/endpoints save per preset; global volume and external toe unknown. [Rev J](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J),pp1–4/19–21. |
| Knobs / footswitches / buttons | Derived8 push-rotaries,3 footswitches,2 touch sliders; separate buttons/visual corroboration pending. |
| Display | Explicit OLED; menu says LCD Brightness1–10. Diagonal,resolution,color/monochrome,touchscreen unknown; sliders are separate. |
| Processing / category choices | Two simultaneous algorithms with arbitrary delay-delay,reverb-reverb,delay-reverb pairs; series/parallel/dual mono. Current product16delay/11reverb; historical Rev C15/9 named census below. Current full menu unresolved. Separate X/Y dynamics and crossover. [Product](https://gfisystem.com/pedals/solis-ventus). |
| Factory / user memory | Rev J:96 writable=32banks×3; first24 factory-filled,remaining72 effectively empty; not24 additional protected slots. |
| Synth / acoustic | Dedicated synthesis/acoustic simulation unverified; pitched delay/reverb and captured Infinity audio are not NAM or amp capture. |
| Dimensions / mass | Published17×12cm,axes/height/mass unknown;170W×120D preferred fit remains conditional on orientation. |
| I/O | Unbalanced¼-inchTS audio,stereo/mono processing;¼-inchTRS MIDIIn/Thru/Clock,USB-C;EXP1/Aux andEXP2/CV. Complete physical socket census,headphones andUSB audio roles unknown. |
| Power / battery / USB | 9VDC centre-negative,2.1mm inner diameter; draw<350mA,manual supply capacity>340mA. Slow-ramp startup issue specifically names Pedal Power X8; no blanket compatibility claim. Supply excluded;outer barrel,battery/USB operation unknown. |
| IR / NAM / capture | IR import,native/convertedNAM,amp/cab capture unverified. Infinity audio capture is an effect operation. |
| Editor / software | SV Studio Windows/macOS;firmware1.8.0+ requires editor1.6.0+. CurrentOS/architecture/mobile/Linux anddrivers unknown. The earlier 1.8.18 and 1.8.19 listings and unread Rev N manual are historical. The [download page](https://gfisystem.com/downloads/solis-ventus) now lists firmware 1.8.22 and manual Rev O. The new manual body was not reviewed. |
| Looper / drums / live | Rev J allocation:2.2sdelay/40sstereoloop,4.4s/26s,8.6s/looperdisabled. Pre/Post,exitSTOP/PLAY;global playback level1.0–10.0,notdB. Preset trail caps andbypass override below. Drums/scenes/poweroffretention,EXP output/tail/loop coverage unknown. Onboard bankupB+C/downA+B; independent single-preset foot down/up unknown. |
| IDR verified used | Unknown. |
| IDR verified new | Unknown. |
| IDR condition-unverified hardware ask | Rp7,899,000;[SevenStereo16879370/28719878539](https://shopee.co.id/GFI-System-SOLISVENTUS-Solis-Ventus-Delay-And-Reverb-Pedal-i.16879370.28719878539),Bandung,direct2month/search4monthcache. StaleAugust13–15delivery;condition,variant,bundle,warranty,workingstate,stock,totalunknown. Late-deliveryvoucher≤Rp10k notupfrontsaving. Secondary1408254222/25989553157 price/seller unknown,not assigned this ask. |
| Processing / Infinity Reverb | Rev J p10: hold the engine switch for one second to begin continuous sampling; release loops the **last 0.25 seconds** for sustained playback. Document marks introduction **1.7.1**. This is an audio-buffer effect, separate from the phrase looper, tracking synthesis and amp capture. |
| Processing / dynamics and crossover | Rev J pp11–12: separate post-X/Y dynamics offer Ducker/Gate, Attack **1–30 ms**, Release **100–620 ms**, Threshold **−10 to −44 dB**, Intensity **0–100%**. The input crossover splits low/high bands at **400–2500 Hz** between engines. Settings require preset save; these are not extra selectable delay/reverb algorithms. |
| MIDI / physical wiring | Rev J p18 specifies **Type-A TRS-to-DIN**: tip→pin5, ring→pin4, shield→pin2. This is MIDI wiring, not the separate expression-input wiper connection or M-VAVE pedal compatibility. |

<!-- comparison evidence ends -->

### Solis Ventus — partial discovery lead

Historical discovery-stage status, superseded by the active partial summary above.

Checked 2026-10-28. Exact Shopee hardware lead; outside active counts pending manual/profile review. Ownership, normal-pickup details, bass/vocal membership and no-treadle layout remain unverified.

| Field | Manufacturer evidence / qualification |
|---|---|
| Processing | Two simultaneous algorithms, arbitrary pairings/order; series, parallel or dual mono. Advertised16 delays/11 reverbs; named census pending. Independent post-X/Y ducking/gating and crossover documented. [SV-P] |
| Memory / live | 96 presets; factory/user split unknown. Independent40-second stereo looper, Pre/Post, speed/reverse/pitch playback; spillover advertised, conditions unknown. [SV-P] |
| Expression | Two EXP/CV inputs; auxiliary switches and MIDI. Global volume, placement, min/max, recall, bypass/phones/tail/loop coverage unknown. ±3dB trim is not pedal assignment. [SV-P] |
| Ports / electronics | Audio¼-inchTS; MIDIIn/Thru¼-inchTRS;USB-C. Input1MΩ/output500Ω;24bit/40kHz;selectable buffered/true bypass. Complete socket count, headphones and USB roles unknown. [SV-P] |
| Size / power | 17×12cm; axes/height/mass unknown. Preferred170W×120D fit not certified without orientation. 9V DC centre-negative,<350mA;supply excluded. Battery/USB operation unknown. [SV-P] |
| Editor / other gaps | SV Studio Windows/macOS. Exact OS, controls, display, synth/acoustic, IR/nativeNAM/conversion/capture remain unverified. [SV-P] |

### Software revision boundary

[SV-P]: https://gfisystem.com/pedals/solis-ventus

[Manufacturer download page](https://gfisystem.com/downloads/solis-ventus), direct three-day cache: firmware1.8.0+ requires **SV Studio1.6.0+**. Manual RevN listed2026-09-16; MIDI RevF2026-03-04; Algorithm RevD2025-05-01. Bodies not retrieved. Visible history ends1.8.18,2026-09-16 (Tempo Lock and FILTER Lowpass improvement), while [downloads catalogue](https://www.gfisystem.com/downloads) indexes1.8.19. Preserve differing page freshness; no asserted newest installed firmware. Neither tempo lock nor display-update inhibition is global volume assignment.

### Exact Indonesian hardware ask

[Seven Stereo Music & Audio Store, Shopee16879370/28719878539](https://shopee.co.id/GFI-System-SOLISVENTUS-Solis-Ventus-Delay-And-Reverb-Pedal-i.16879370.28719878539), Bandung: **Rp7,899,000**. Direct two-month cache versus four-month search; August13–15 delivery stale. Condition, variant, bundle, warranty, working state, stock, shipping/tax and checkout total unknown. Late-delivery voucher up toRp10,000 is not upfront saving. No verified used/new range.

[Second exact-title item1408254222/25989553157](https://shopee.co.id/GFI-System-SOLISVENTUS-Solis-Ventus-Delay-And-Reverb-Pedal-i.1408254222.25989553157) indexed two months ago; direct cache miss. Seller/price/condition unknown; not assigned Seven Stereo’s price. No foreign-currency conversion, software/document download or device operation.

### Rev J expression scope and memory/navigation evidence

Checked 2026-10-28: [manufacturer-authored Rev J, March2026, pp6/19–21](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J). Exact model/revision matches the official index; original body read, not generated summary. Rev N not retrieved.

- **EXP1¼-inch**, shared with auxiliary switches; globally select socket mode. Optimized for **10kΩ, tip-to-wiper**. **EXP2⅛-inch** accepts any potentiometer resistance, tip-to-wiper, or selectable **5V/10V CV**. Disable unused EXP2 to avoid false sensing.
- Expression target/endpoints are **per-preset Options**; default heel/toe0%/100%. Targets include algorithm Time/Wet/Dry/parameters. Global socket configuration does not establish global volume assignment. **Volume Trim−3…+3dB affects wet and dry**, also per preset. Position recall/output coverage remain unknown.
- **96 writable locations**,32banks×3; first24 factory-filled, remaining72 described as effectively empty. Factory tones are overwriteable, not extra protected slots. Bank up=B+C, down=A+B, short simultaneous presses.

An [older manufacturer quickstart reproduction](https://manuals.plus/m/5c4af74a3dc8eea0d40651d04bf882fbae3b0ee8a748817a6fe8e3df79afe235_optim.pdf) instead labels both expression connections10kΩ. Undated revision; do not normalize EXP2’s differing requirement or transfer Synesthesia’s10–25kΩ range. No current Rev N, hardware wiring, firmware or output-attenuation test. No download.

### Rev J bypass, dry path and looper-memory restrictions

Checked 2026-10-28 in [manufacturer-authored Rev J, March2026, pp21–26](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J), matching original model/revision above. Selected complete setting descriptions read; Rev N applicability unverified.

| Setting | Documented behavior / qualification |
|---|---|
| Bypass trails | Per-preset On fades wet audio after bypass and **overrides global true bypass with buffered bypass** for that preset. Off cuts wet audio immediately. DSP-X/Y trails are separately set. |
| Spillover | Per-preset maximum tail cap: Off,0.5,1,2,4,8(default),16 seconds,or unbounded. This caps existing decay; it does not create that duration. |
| Dry signal | Global Off disables dry audio even during bypass; On enables it. This is a global path switch, not continuous pedal-volume assignment. |
| Memory allocation | From1.8.0: **2.2s delay/40s looper(default);4.4s/26s;8.6s/0s**. The longest-delay allocation disables the looper. Per-preset Options setting; do not advertise simultaneous8.6s delay and40s recording. |
| Looper settings | Global playback Volume1.0–10.0; Pre FX or Post FX(default). Exit STOP(default) halts playback; PLAY continues after leaving looper mode. The numerical volume scale is not labelled dB. |

None establishes EXP attenuation of bypass audio, existing tails or recorded loops. Expression assignments remain preset-stored under the earlier evidence; position recall and global master-volume mapping remain unknown. No download, update or hardware test.

### Rev J controls, display and startup-power qualification

Checked 2026-10-28 against [original Rev J manual reproduction, pp1–4/25/28/31](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J), exact model and March2026 revision.

| Field | Documented evidence / qualification |
|---|---|
| Controls | Derived **8 push-rotaries,3 footswitches,2 touch sliders**: ALGO,TIME,PARAM,MIX for each engine; A/Y,B/X,C/TAP. Rotary push actions are not separate buttons. No treadle in this text inventory; separate-button count/visual corroboration pending. |
| Display | Feature list explicitly specifies **high-contrast OLED**; global brightness menu instead says LCD Brightness,range1–10. Preserve terminology mismatch. Diagonal,resolution,color/monochrome and touchscreen unverified; touch sliders do not prove touchscreen. |
| Power / connector | Stable **9V DC,>340mA supply capacity**,2.1mm inner diameter,centre-negative. Requirement is distinct from published **<350mA draw**; not a measured value. Barrel outer diameter,battery/USB operation remain unknown. |
| Startup compatibility | Manual reports failure with slowly ramping supply voltage, specifically identifies **Voodoo Lab Pedal Power X8**, and describes powering the supply before connection or reconnecting DC as a workaround. Broader product-line applicability is only the manufacturer’s assumption; not established. No tested compatibility claim. |

Rev N applicability and axis-labelled size remain unverified. Text evidence only; no power cycling,rewiring,download,firmware operation or hardware test.

### Algorithm census by revision and recovered primary reference

Checked 2026-10-28: [manufacturer-authored Japanese reference, Rev C, December2024](https://storage.mixwave.co.jp/files/pro_audio/manual/gfi/SV-Algorithms-Reference-jp.pdf),27PDFpages, exact Solis Ventus title. Opening contents table read directly.

| Rev C category | Count | Entries |
|---|---:|---|
| Delay | 15 | Analog, Tape, Digital, LoFi, Modulated, Filter, 3-Heads, Ping-Pong, Android, Ambiental, Dual(Digital-Digital), Dual(Digital-Analog), Dual(Digital-Pitch), Diffuse, Reverse |
| Reverb | 9 | Aether, Chamber, Spring, Plate, Spatium, Shimmer, Marble, Modulated, Tremble |

These are historical named entries, not current16/11 reconciliation, subtype totals or simultaneous capacity. Page numbers/ranges are not extra algorithms.

The [manufacturer Algorithm FAQ](https://gfisystem.com/blog/solis-ventus-algorithm-faq) explains that Shimmer merges earlier Shimmer/Anti-shimmer; Diffusive consolidates six hybrid variations. Three parallel variants use Spatium alongside delay; three series variants reverberate only delay tails, leaving dry audio outside that reverb. These are variations, not six additional selectable slots. Spectral maps to Modulated and MultiTap3 to Triple Heads; MultiTap4 and Formant did not carry over from Specular Tempus. Model names/menus must not be copied between units.

FAQ’s original link establishes the [manufacturer Rev D asset](https://github.com/gfisystem/downloads/releases/download/solis-ventus-newest/solis-ventus-algorithm-reference-rev-d.pdf). Web reader failed on its expired signed redirect; body remains unread, not a local download. Release-page reader also missed cache. This is a primary-hosting lead, not successful Rev D inspection or current-library verification. No software or GitHub Actions used.

### Solis Ventus — Infinity sustain, dynamics and control boundaries

Checked **2026-11-04** in the manufacturer-authored [Rev J manual, March2026, pp9–12 and18](https://www.scribd.com/document/1072569196/Solis-Ventus-User-Manual-rev-J). Exact model/revision and original table bodies match the retained record; host summaries are excluded.

The Infinity Reverb buffer and independent dynamics ranges are summarized above. **Auto-ramping**, introduced1.2.0, instead moves an assigned algorithm parameter to its maximum while held, then returns it on release. Mapping delay Repeats or reverb Decay can create hold-like behavior; Analog/Tape delay can self-oscillate. These mechanisms do not establish a tracking synthesizer, a new phrase-looper memory or universal tails across presets.

The current [manufacturer download index](https://gfisystem.com/downloads/solis-ventus) still lists manual **Rev N, September16,2026** and algorithm reference **Rev D, May1,2025**. The [official Rev D asset](https://github.com/gfisystem/downloads/releases/download/solis-ventus-newest/solis-ventus-algorithm-reference-rev-d.pdf) remains blocked by its expired signed redirect. Current16-delay/11-reverb inventory and later-firmware equivalence are not certified from Rev J. Direct analog EXP attenuation of sustained buffers, phrase loops, bypass and tails remains unverified.

Fresh Shopee searches produced no new qualified exact offer; the dated existing asks remain unchanged. This existing active model is now included in the additional creative index. No ownership change, local download, MIDI transmission or device operation.

## Synesthesia

<!-- firmware-pitch:GFI System::Synesthesia begins -->
### Firmware and pitch audit — GFI System Synesthesia

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2019-12-04 (contemporary launch report proxy). Dated contemporary new-product report; reporting-date proxy, not proven manufacturer announcement or first shipment. Earlier NAMM prototype exposure does not establish retail release. Later 2023 article dates must not be treated as first launch. [launch 1](https://www.guitarristas.info/amp/noticias/synesthesia-nuevo-pedal-doble-modulacion-gfi-system/8605) |
| Firmware / latest verification | 2.5.1 — Latest verified. Current exact-model manufacturer downloads page lists 2.5.1 dated September 18, 2026, fixing intermittent lockups. Firmware, SymmLab editor and algorithm library are distinct update components. No update installed. [firmware 1](https://gfisystem.com/downloads/synesthesia) |
| Firmware / release date | 2026-09-18 (day precision) |
| Firmware / release-to-update duration | 6.79 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Octave Shifter explicitly provides polyphonic octave-up/down with independent dry blend and accompanying reverb. Detune offers separate upward/downward cents; Arpeggiator sequences pitch steps. Polyphony claim applies to Octave Shifter, not an inferred guarantee for every algorithm or arbitrary semitone retuning. [pitch 1](https://www.scribd.com/document/1075834567/Synesthesia-Algorithms-v2x-x) [pitch 2](https://www.gfisystem.com/_files/ugd/9deb14_0d772418fba9421bbc7750e4ee86dbec.pdf) [pitch 3](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e) [pitch 4](https://gfisystem.com/pedals/synesthesia) |
| Pitch / preset recall | 32 onboard presets store engine choices, settings and routing; primary parameters support preset-specific expression mapping. No physical recall test. |
| Pitch / DSP resources | Two engines, one algorithm per X/Y engine, with Cascade/Mixture/Split routing. Octave Shifter includes reverb within its algorithm. No numeric pitch CPU percentage or measured free-DSP budget published in the reviewed sources; one of two engine slots is not evidence of 50% CPU. |
| Pitch / qualifications | Manufacturer-authored algorithm/manual bodies read in reproductions; legacy official algorithm PDF now returns 404, indexed original wording corroborates octave polyphony. No tracking/latency/resource measurement. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Contemporary Synesthesia new-product report, December 4, 2019](https://www.guitarristas.info/amp/noticias/synesthesia-nuevo-pedal-doble-modulacion-gfi-system/8605) — Describes new Synesthesia in December 2019; does not prove first shipment day. (Dated report read; launch timing proxy only).
- [GFI Synesthesia manufacturer downloads](https://gfisystem.com/downloads/synesthesia) — 2.5.1, September 18, 2026; intermittent lockup fix. (Current exact-model manufacturer page read).
- [GFI Synesthesia Algorithms Reference V2.x.x reproduction](https://www.scribd.com/document/1075834567/Synesthesia-Algorithms-v2x-x) — Octave Shifter explicitly polyphonic; Detune cents and Arpeggiator sequence pitch; octave algorithm includes reverb. (Manufacturer-authored original body read on Scribd; generated summary excluded).
- [Legacy official Synesthesia algorithm reference URL](https://www.gfisystem.com/_files/ugd/9deb14_0d772418fba9421bbc7750e4ee86dbec.pdf) — Indexed Octave Shifter description corroborates polyphonic octave-up/down; URL failure qualified. (Indexed original text read; direct retrieval 404).
- [Synesthesia User Manual firmware 2.3.0+ reproduction](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e) — 32 presets, per-preset routing, X/Y algorithm selection and expression mapping. (Manufacturer-authored 19-page document text read; generated FAQ excluded).
- [GFI Synesthesia exact product](https://gfisystem.com/pedals/synesthesia) — Two simultaneous engines, 38 choices, three DSP routing schemes; no CPU percentage. (Manufacturer page read).

<!-- firmware-pitch:GFI System::Synesthesia ends -->

<!-- model-images:GFI System::Synesthesia begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Synesthesia powered-on top-down view**

[![Synesthesia powered-on top-down view](images/gfi-system-synesthesia-top-2b4560a42102.webp)](images/gfi-system-synesthesia-top-2b4560a42102.webp)

[Image source](https://gfisystem.com/pedals/synesthesia). Official grey Synesthesia product photograph. LCD text, blue tempo LED and red engine LEDs visibly lit; full control surface shown.

**Synesthesia rear/top-edge connections**

[![Synesthesia rear/top-edge connections](images/gfi-system-synesthesia-rear-fd0d5b8e8a03.webp)](images/gfi-system-synesthesia-rear-fd0d5b8e8a03.webp)

[Image source](https://gfisystem.com/pedals/synesthesia). Official rear/top edge: Input, ACE expression/CV/aux, USB-B, 9VDC, Out-L, Out-R/Send and Stereo Out/Pre-Post switch visible. MIDI side sockets are outside this view; official side photo: https://cms.gfisystem.com/uploads/Left_side_1_fb225486b5.webp .

</details>
<!-- model-images:GFI System::Synesthesia ends -->


Checked 2026-10-28; **partial active guitar multi-effects record**, not fully verified. Dual-engine filtering, octave, EQ, echo and modulation plus explicit guitar-pickup guidance establish eligibility; no specialized pickup required by the inspected instructions. Bass/vocal suitability and ownership unverified. Earlier discovery wording below is retained as dated research history; this summary governs current admission.

<!-- comparison evidence begins -->
| Field | Evidence / qualification |
|---|---|
| Expression | No built-in treadle in text inventory; external EXP 10–25 kΩ, wiper-to-tip. External toe switch unverified. Primary algorithm targets/endpoints saved per preset; global volume unknown. [Manual](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), 2.3+ pp2–5,11. |
| Expression / shared-input detection | **Manual p10:** ACE detects expression, CV or auxiliary switches at power-up and retains that mode until the next power-up. Changing controller type requires a power cycle. This is input-mode detection, not global assignment persistence or simultaneous EXP/aux operation. [Manufacturer-authored 2.3+ manual](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), checked 2026-11-01; current 2.5.1 behavior untested. |
| Knobs / footswitches / buttons | Eight push-rotaries / two footswitches, derived from manual text; separate buttons unknown, visual corroboration pending. |
| Display | LCD; diagonal, resolution, color/monochrome and touch unknown. |
| Processing / category choices | Two simultaneous algorithms. V2.x.x reference: 38 choices = Amplitude 5, Filters 5, Swirls & Shimmers 7, Phase 4, Miscellaneous 10, Sequencer 7; full names below. Wah Filter was inserted in2.3.0, shifting later IDs; this does not resolve MIDI0–36 mapping. Installed 2.5.1 library unverified. Cascade/Mixture/Split routing. [Product](https://gfisystem.com/pedals/synesthesia);[reference](https://www.scribd.com/document/1075834567/Synesthesia-Algorithms-v2x-x). |
| Routing / parallel dry balance | **Manual p7:** Mixture sums both engine outputs, potentially including two dry contributions. Adjust algorithm wet/dry controls to compensate. Split requires both output jacks. Routing remains preset-stored; this does not establish a master-volume pedal target. [Manufacturer-authored 2.3+ manual](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), checked 2026-11-01. |
| Factory / user memory | 32 onboard locations; factory-filled/protected/writable split unknown. Computer offline files do not enlarge hardware memory. |
| Synth / acoustic | Octave/arpeggiator/filter processing documented; dedicated synthesis/acoustic simulation and polyphony unverified. |
| Dimensions / mass | 120×120×55 mm; fits 200 W×140 D preference in either horizontal orientation. Manufacturer 800 g versus 1.6 lb mismatch preserved. |
| I/O | Mono-in/stereo-out or mono-in/mono-out + send/return; external processing cannot sit between X/Y. Audio ¼-inch TS; USB-B; shared ACE accepts EXP/CV/aux switches; MIDI In/Thru. MIDI Expression default CC42/0–127 emulates the pedal; Patch Down/Up default CC43 uses values 0/127, added in2.4.6. [MIDI reference](https://www.gfisystem.com/_files/ugd/9deb14_139bd5982c704feda5895c78677ab0f8.pdf). Complete physical port count/sizes and dedicated headphones unknown. |
| Power / battery / USB | 9 V DC centre-negative; 240 mA requirement, approximately240 mA draw; supply excluded. Manual 2.1 mm DC connector; barrel outer diameter, battery/USB power unknown. |
| IR / NAM / capture | User IR, native NAM, converted NAM and proprietary capture unverified. |
| Editor / software | SymmLab Windows/Mac: real-time editing, preset backup/restore/offline, library/firmware updates, reset. Modern OS/architecture, mobile/Linux, USB audio/drivers unknown. Current download index: 2.5.1, Sep18,2026, fixes intermittent lockups; no installation test. Firmware2.3 auto-migrates onboard algorithm IDs but not offline preset files; see release-note qualification below. |
| Looper / drums / live | Preset/Stompbox modes, ramping, tap/MIDI clock documented. Looper, drums, scenes, trails, power-off retention unknown. Onboard combined press: Bank Up; independent preset down/up unknown. Master −3…+3 dB per preset; EXP bypass/phones/tails/loop coverage unknown. |
| Live / tap-tempo tradeoff | **Manual p12:** assigning B/X as tap tempo removes its patch-B recall, halving directly accessible presets. External tap or MIDI are separate alternatives. This does not reduce the 32-location storage capacity or provide onboard sequential preset down/up. [Manufacturer-authored 2.3+ manual](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), checked 2026-11-01. |
| IDR verified used | Unknown. |
| IDR verified new | Unknown. |
| IDR condition-unverified hardware ask | Rp5,599,000; [Seven Stereo Shopee16879370/15064144120](https://shopee.co.id/GFI-system-Synesthesia-Dual-Channel-Modulation-i.16879370.15064144120), Bandung, direct three-month/search five-month cache. Stale July15–16 delivery; condition, variant, bundle, warranty, stock, shipping/tax unknown. Late-delivery voucher ≤Rp10k is not an upfront discount. |
<!-- comparison evidence ends -->

### Synesthesia — partial no-treadle discovery lead

Historical discovery-stage status; superseded by the active partial summary above.

Checked 2026-10-28. Fresh exact Shopee hardware lead; outside active inventory and main comparison tables pending complete profile and eligibility review. Ownership and bass/vocal suitability unverified.

| Field | Evidence / qualification |
|---|---|
| Architecture | Manufacturer advertises two simultaneous modulation algorithms, 38 onboard choices, Cascade/Mixture/Split routing; 38-name revision-qualified census below; current installed library pending. Effects-only lead, no amp requirement inferred. [P] |
| Size / mass | 120×120×55 mm, fits either horizontal orientation. Published 800 g versus parenthetical 1.6 lb are inconsistent; retain original ratings. [P] |
| Electrical / ports | 1 MΩ input, 500 Ω output; audio quarter-inch TS, USB-B. 24-bit ADC/DAC. 9 V DC centre-negative, 240 mA requirement, approximately240 mA draw; supply excluded. Battery/USB operation unknown. [P] |
| External controls | EXP with adjustable endpoints; CV0–2.5 V; up to three auxiliary switches, MIDI In/Thru. Complete connector roles/sizes pending. [P] |
| Editor | SymmLab Windows/Mac editor documented in2.3+manual; current OS/architecture support unverified. [M,D] |
| Current listed firmware | 2.5.1, 2026-09-18, fixes intermittent lockups. Listing is not installed-device verification. [D] |

### Expression-volume and navigation screen

Manufacturer-authored **firmware2.3.0+ User Manual**, nineteen-page reproduction, pp2–5/11: text inventory derives eight push-rotary controls and two footswitches; no built-in treadle, separate-button count pending visual corroboration. Thirty-two presets; factory-filled/user split unverified. Both footswitches together advance banks; independent onboard down/up unverified. [M]

EXP requires **10–25 kΩ, wiper-to-tip**; ring-wiper pedals are explicitly unsupported. Up to six primary algorithm parameters can be mapped; heel/toe values autosave in the current preset. Master Volume is instead a per-preset **−3…+3 dB** control. No global analog master-volume assignment established; current2.5.1 applicability, position recall, bypass/headphone/tail/loop attenuation remain unknown. All-preset unmapping is not global volume mapping. Headphones, full display specifications, synth/acoustic distinctions, IR/NAM/capture and looper/drums remain unverified. [M]

### Exact Indonesian hardware asking price

[Seven Stereo Music & Audio Store, Shopee16879370/15064144120](https://shopee.co.id/GFI-system-Synesthesia-Dual-Channel-Modulation-i.16879370.15064144120), Kota Bandung: **Rp5,599,000**. Direct reader three-month cache, search five-month cache; July15–16 delivery is stale. Condition, working state, selected variant, bundle, warranty, checkout stock/shipping/tax unknown; not verified new or used. Late-delivery voucher up toRp10,000 is compensation, not an upfront discount. No currency conversion.

[P] [Exact manufacturer product](https://gfisystem.com/pedals/synesthesia).

[D] [Manufacturer model downloads index](https://gfisystem.com/downloads/synesthesia), separately lists manualv2.3.x, MIDIv2.4.x, algorithms and current firmware.

[M] [Manufacturer-authored manual reproduction](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), matching title/model/revision and sections; original body, not generated FAQ. [Juno original PDF reproduction](https://imagescdn.juno.co.uk/manual/860850-01U.pdf) indexes the same revision. Earlier [official2.0+ manual URL](https://www.gfisystem.com/_files/ugd/9deb14_ac20b916e988434c9eed5919354108bc.pdf) now404; no current full PDF visual inspection claimed. No file/software/firmware/dependency downloaded or device operated.

### Revision-qualified algorithm census and guitar eligibility

Checked 2026-10-28. [Manufacturer-authored Algorithms Reference, firmware V2.x.x, opening table](https://www.scribd.com/document/1075834567/Synesthesia-Algorithms-v2x-x), matching exact Synesthesia title and [indexed official reference](https://www.gfisystem.com/_files/ugd/9deb14_0d772418fba9421bbc7750e4ee86dbec.pdf). Official URL now404; original reproduced body inspected, not Scribd’s generated summary.

| Group | Count | Named algorithms |
|---|---:|---|
| Amplitude | 5 | Tremolo, Harmonic Tremolo, Chopper, Dynamic Tremolo, Slow Volume |
| Filters | 5 | Filter, Envelope Filter, S&H Filter, Formant, Wah Filter |
| Swirls & Shimmers | 7 | Dimension C, Chorus, Tri-Chorus, Detune, Dyna Flanger, Tape Flanger, S&H Flanger |
| Phase | 4 | Phaser, Envelope Phaser, S&H Phaser, UniVibe |
| Miscellaneous | 10 | Octave, Vibrato, Ring Modulator, Parametric EQ, Bit Crusher, Pressed Junk, Record Antics, Phono Filters, Horn (Rotary), Drum (Rotary) |
| Sequencer | 7 | Arp Tremolo, Arp Filter, Arp Formant, Arp Flanger, Arp Phaser, Arp RingMod, Arpeggiator |

Derived total **38 choices**, not simultaneous capacity. Slow Volume includes echo, independently usable with Swell Time zero. Dynamic Tremolo explicitly references guitar pickup output. This supports normal-pickup multi-effects eligibility; current installed library, full profile and active admission remain pending. Slow Volume’s automatic onset swell is not global pedal-volume assignment. No download or device test.

### Audio-mode, display and editor qualifications

Checked 2026-10-28 against [own manufacturer-authored2.3+ manual](https://manuals.plus/m/c645c453677b834bfe7cb54a03a4d1057c3bc8b25e640efe6e906a59ba5c232e), pp13–19.

| Field | Finding / qualification |
|---|---|
| Audio modes | **Stereo Out: mono input/stereo output. Pre/Post: mono input/mono output plus send/return**; top selector and per-preset Pre/Post setting. These are alternative configurations. |
| Loop placement | External processing goes before or after the combined X/Y engines; **cannot insert between engines**. External loop processing remains functional during Synesthesia bypass. Standalone guitar→pedal→amp requires Stereo Out mode. This does not establish EXP bypass attenuation. |
| Display | Manual specifies **LCD** and separate LEDs. Diagonal, resolution, monochrome/color and touch remain unverified; no OLED claim or image-derived measurement. |
| Editor / platforms | **SymmLab for Windows and Mac**: real-time algorithm/parameter edits, preset management, backup/restore, offline presets, firmware/library update and factory reset. Modern OS versions, Apple silicon, Linux/mobile editing and USB audio remain unverified. |
| Offline versus hardware memory | Computer preset files do not enlarge the **32 onboard locations**. Manual warns moving/deleting/renaming those files manually breaks its preset database; use editor management. Factory-fill split still unknown. |

Text-only manual evidence; no complete visual port audit, headphone absence claim, installation or device operation. Older qualifications retained. Partial lead remains outside active counts.

### MIDI expression, navigation and algorithm-range qualification

Checked 2026-10-28: [official four-page MIDI Implementation PDF](https://www.gfisystem.com/_files/ugd/9deb14_139bd5982c704feda5895c78677ab0f8.pdf), filename title v2.4.x; body header firmware2.3.0+. Direct original text read.

- **Expression default CC42, values0–127**, introduced2.3.0, simulates the pedal. This does not establish a master-volume target or bypass preset assignments.
- **Patch Down/Up default CC43, values0/127**, explicitly introduced2.4.6 despite the general2.3+ header. Remote navigation does not prove onboard down/up.
- CC numbers are remappable to0–99 in SymmLab. MIDI channel defaults1, selectable1–16 globally.
- Program Changes0–31 select32 stored patches. Bypass-on-PC is configured individually for each preset from2.3.0; it is not global volume control.
- X/Y algorithm selectors defaultCC20/21 list **0–36**, thirty-seven numerical values. This does not directly reconcile the38-choice algorithm reference; mapping/current-library basis remains unresolved. Do not infer a removed algorithm or substitute37 for the documented38-name census.

No MIDI messages sent or software/firmware downloaded. Current2.5.1 behavior, direct analog global volume, recall and output/tail/loop attenuation remain unverified.

### Synesthesia — Wah Filter insertion and offline-preset migration

Checked 2026-10-28 against [official firmware2.3.0 release note](https://www.gfisystem.com/_files/ugd/9deb14_714ac5b2495541a185cefa64bf8bd65a.pdf), two-page PDF read directly. First page explicitly dates2.3.0 **November2020**.

Wah Filter was added within the Filter group, shifting every following algorithm ID up one; the manufacturer example is **Chorus11→12**. The firmware update migrates existing onboard presets, but **offline computer preset files are unversioned and not automatically corrected**. The documented SymmLab remedy is to load the old preset, select the intended algorithms and resave it. This describes the historical migration procedure, not a file operation performed here or guaranteed current support service.

This establishes a real one-entry library change and a preset-import hazard. It provides context for the38-name reference versus MIDI selector0–36 discrepancy, **not a verified current selector map or proof which row is stale**. Keep the discrepancy open. Wah-frequency control is not global volume assignment.

The second page retains a2.0.0/April2020 heading while its Bypass-on-PC body explicitly says2.3.0; do not use that heading alone to change the already documented feature-introduction version. No update, preset import, email or download performed.
