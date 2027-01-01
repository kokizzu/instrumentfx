# Neural DSP multi-effects

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [Incoming capability evidence, 2026-10-18](#incoming-capability-evidence-2026-10-18)
- [Nano Cortex](#nano-cortex)
- [Quad Cortex](#quad-cortex)
- [Quad Cortex mini — partial discovery](#quad-cortex-mini--partial-discovery)
<!-- brand-index ends -->

## Incoming capability evidence, 2026-10-18

Preserved from origin/main87c7d38. References to older inventory counts or incomplete consolidation describe that branch checkpoint; current root profiles and ledger take precedence. Technical conflicts remain qualified.


[Expression-volume comparison](../EXPRESSION-VOLUME.md) · [Guitar inventory](../all-guitar.md)

### Nano Cortex — incoming capability supplement

**Expression-volume capability supplement, checked 2026-10-18 against the official NanOS 2.2.0 HTML manual.** Nano Cortex already exists in the catalogue: this is not a new inventory item. Its earlier full technical record remains in [advanced modelers](../MULTI-EFFECTS.md)<!-- historical-link:neural-dsp-002 -->; no legacy content is deleted or represented as fully consolidated.

| Capability field | Verified finding / explicit uncertainty |
|---|---|
| Built-in expression | No treadle; the complete Overview shows external control rather than a built-in pedal. |
| External analog EXP | Yes, shared EXP/MIDI input. In app Settings, select EXPRESSION PEDAL; use a compatible TRS controller and calibrate heel/toe. The manual explicitly distinguishes a TRS expression output from audio wah/volume outputs, which are not supported. |
| Volume-related target | Expression Parameter Range section lists GAIN, BASS, MID, TREBLE, AMOUNT and **LEVEL**. The Global Controls section separately identifies the LEVEL knob as main-output master volume; the headphone level has a separate rear control. These statements establish a documented level-control lead, not an all-output/all-preset guarantee. |
| Assignment scope | **UNVERIFIED global assignment.** The inspected Expression Pedal Configuration section explains assignments and calibration persistence but does not explicitly establish a single level assignment applying to every preset without individual setup. Do not turn global calibration or the section title Global Controls into proof of global mapping. |
| Headphone behavior | Dedicated HP output is documented. Whether expression-mapped LEVEL controls HP level as well as main outputs is **unverified**; separate HP OUT knob is documented. |
| Size / weight | **144 × 103 × 62 mm; 620 g**. Chassis fits 200 × 140 mm; connected plugs add clearance. |
| Normal guitar pickup | Yes, normal instrument INPUT; no divided pickup required. |
| Preset switching | Manual describes 2-Preset and 4-Preset operation. Do not automatically describe its default two-switch behavior as unrestricted preset-down/up. |
| Power relevant to compact use | **9–12 V DC, center-negative, at least 600 mA**, or **USB-C 5 V / 1.5 A**. These are manufacturer supply requirements, not measured consumption. |
| Research verdict | **Not a confirmed buy for global pedal volume.** Direct EXP and a level target are documented, but cross-preset assignment persistence, exact target behavior and headphone coverage require model/firmware-specific confirmation. |

### Sources

[Official Nano Cortex User Manual 2.2.0](https://neuraldsp.com/manual/nano-cortex): Overview; Connecting your Gear; Global Controls; Performance Mode; Expression Pedal Configuration; Device Settings; Hardware Specifications. This is an accessible manufacturer HTML manual, not an inferred feature from forum complaints or a retailer.

### Remaining tasks

Verify on NanOS 2.2.0 whether LEVEL in the expression target list refers to final main-output gain, establish assignment storage scope explicitly, test changing at least three presets with the pedal held at heel/middle/toe, and separately verify HP behavior. No hands-on test is claimed. Refresh exact Shopee hardware offers, separate used/new IDR, condition and stock. Existing broader specification/price gaps in the legacy record remain unresolved.

### Nano Cortex — lock and bypass distinctions

Checked2026-10-19 against [official NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Parameter Lock and Expression Pedal Configuration. **Parameter Lock disables physical rotary operation temporarily**; it does not document locking an expression assignment across presets. Calibration persists until recalibration; assignment persistence remains unspecified in these sections.

Expression **slot bypass** is a separate assignment: SWITCH uses toe switching, STOP bypasses after stillness, HEEL-TOE bypasses at heel with delay up to2000ms. These describe Capture/IR/effect-slot states, **not whether expression LEVEL attenuates audio when slots are bypassed**. LEVEL range is adjustable/reversible0–100%; no final-output mute, headphone coverage orcross-preset guarantee follows from that normalized range. Prior official target-list discrepancy remains unresolved. No downloads orhardware test.

### Nano Cortex — trails and physical LEVEL boundary

Checked2026-10-19 in [ownNanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex),Device Settings/Global Controls/Expression Pedal Configuration. **Trails enables delay/reverb decay ondevice bypass,but hasnoeffect in4-Preset Mode**. This isnotproof expressionLEVEL attenuates tails orpersists acrosspresets. PhysicalLEVEL islabelled masterforOUTPUT1L/2R;HP OUT separatelycontrols headphones. Latching behavior described forphysicalLEVEL inCaptureVolume/InputGate context isnotexpressionheld-position recall. TRS expression output required;audioWah/Volume outputs unsupported. Linear/logarithmic curves accepted aftercalibration;optionalrange/polaritycontrols supported. Resistance/pinout compatibility foractualM-VAVE controller remainsunverified. Globalassignment,headphoneattenuation andbypassLEVELcoverage remainunknown;no hardwaretest ordownloads.

### Nano Cortex — three distinct volume references

Checked 2026-10-19. [Official device list](https://neuraldsp.com/nano-cortex-device-list) lists **Volume** as a utility added in NanOS2.0.0, available in **any pre-effects slot**. It consumes a selectable slot; it is not documented as a fixed final-output volume block. Its presence does not establish global insertion or assignment across presets. Do not conflate this utility with LEVEL or Neural Capture Volume.

The [NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Capture Volume & Input Gate and Capture Library Workflow, gives **Capture Volume −24dB to+12dB, default0dB**, located at the capture’s output. The physical LEVEL knob edits that parameter only in the stated mode; app capture-volume controls refer to the active capture slot. These decibel endpoints are not the normalized expression0–100% range and do not promise heel-down silence. Existing LEVEL target-list conflict, global assignment, headphone/bypass/tail coverage and held-pedal recall remain unresolved. No software or hardware operation.

## Nano Cortex

<!-- firmware-pitch:Neural DSP::Nano Cortex begins -->
### Firmware and pitch audit — Neural DSP Nano Cortex

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-09-18 (manufacturer launch announcement). Dated manufacturer announcement explicitly launches Nano Cortex September 18, 2024. Exact announcement-to-update span, not continuous-support guarantee. [launch 1](https://neuraldsp.com/nano-cortex-updates/neural-dsp-technologies-introduces-nano-cortex) |
| Firmware / latest verification | NanOS 2.3.0 — Latest verified. Current manufacturer Nano updates index and release note identify 2.3.0 as latest. Adds Poly Octaver, Wham, Chief OC2, Shimmer and Blossom(ST), plus metronome and app improvements. Latest Cortex Cloud mobile app also required; app version is not device firmware. Supersedes old 2.2.0 product snapshot. Capture/player version announcements are separate from NanOS release numbering. [firmware 1](https://neuraldsp.com/nano-cortex-updates/nanos-2-3-0-is-now-available) [firmware 2](https://neuraldsp.com/nano-cortex-updates) |
| Firmware / release date | 2026-11-11 (day precision) |
| Firmware / release-to-update duration | 2.15 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-22; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Current official list: Transpose since1.0.0; Poly Octaver (POG-inspired), Wham (Whammy-inspired) and Chief OC2 (OC-2-inspired) since2.3.0, all pre-effects slot1 only. Manufacturer explicitly names Poly Octaver, but inspected sources do not state note-count/chord limits; do not generalize its name to polyphonic Transpose/Wham/Chief OC2. New Shimmer is a reverb pitch effect, not a second dry-signal transpose block. 2.0 adds Pitch Fine to Transpose. Exact new-algorithm ranges/tracking modes and measured latency remain unverified. [pitch 1](https://neuraldsp.com/nano-cortex-device-list) [pitch 2](https://neuraldsp.com/manual/nano-cortex) [pitch 3](https://neuraldsp.com/nano-cortex-updates/nanos-2-3-0-is-now-available) [pitch 4](https://neuraldsp.com/nano-cortex-updates/nanos-2-0-0-is-now-available) |
| Pitch / preset recall | 64 presets with two/four quick hardware recall assignments depending mode. Five selectable effects slots alongside Capture/IR and fixed input gate; slot restrictions apply. Pitch choices all compete for pre1, so Transpose plus Wham/Poly Octaver cannot be assumed simultaneous. Device Trails preserves delay/reverb on bypass but has no effect in4-Preset Mode; not guaranteed pitch spillover. EXP assignments/calibration do not establish global cross-preset targets or all-output volume behavior. |
| Pitch / DSP resources | Documented resource restriction is one pre-effects-slot1 pitch choice at a time, not a published DSP percentage. No isolated per-algorithm DSP cost or tracking-latency measurement found. Five FX slots are not five arbitrary pitch slots. No Quad Cortex CPU percentages/processor capacity or sibling pitch behavior transferred. |
| Pitch / qualifications | Official current HTML manual identifies NanOS2.3.0; Effects Library workflow, presets/modes and trails checked. New device-list entries confirm slot allocation beyond older Transpose-only snapshot. Poly Octaver name is recorded as manufacturer nomenclature; explicit chord-handling evidence still needed before a blanket polyphonic pitch designation. Community claims about Transpose are not manufacturer verification. No app/device/firmware installation, audio benchmark or hands-on preset/EXP test; older expression-volume qualifications retained. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Manufacturer Nano Cortex launch announcement](https://neuraldsp.com/nano-cortex-updates/neural-dsp-technologies-introduces-nano-cortex) — September18,2024 launch. (Dated primary announcement opened).
- [NanOS2.3.0 release notes](https://neuraldsp.com/nano-cortex-updates/nanos-2-3-0-is-now-available) — November11,2026; three new pitch devices, two reverbs and metronome; latest app required. (Dated primary changelog opened).
- [Current Nano Cortex updates index](https://neuraldsp.com/nano-cortex-updates) — 2.3.0 newest device update; older2.2.1/2.2.0 listed separately. (Primary index opened).
- [Official Nano Cortex virtual device list](https://neuraldsp.com/nano-cortex-device-list) — All four pitch choices pre-effects slot1; version-qualified additions. (Current primary table read).
- [Official Nano Cortex NanOS2.3.0 manual](https://neuraldsp.com/manual/nano-cortex) — Five FX slots,64presets, recall modes, expression configuration and bypass-trails restriction. (Current manufacturer HTML manual read).
- [NanOS2.0.0 release notes](https://neuraldsp.com/nano-cortex-updates/nanos-2-0-0-is-now-available) — April23,2025 Pitch Fine addition and Transpose restricted to pre1. (Dated manufacturer changelog read).

<!-- firmware-pitch:Neural DSP::Nano Cortex ends -->

<!-- model-images:Neural DSP::Nano Cortex begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Nano Cortex powered-on overhead product image**

[![Nano Cortex powered-on overhead product image](images/neural-dsp-nano-cortex-top-7499bdd31c87.png)](images/neural-dsp-nano-cortex-top-7499bdd31c87.png)

[Image source](https://www.altomusic.com/products/neural-dsp-nano-cortex-pedal-modeler). Straight overhead Nano Cortex product photograph shows illuminated control/footswitch-status LEDs, seven rotary controls including rear-edge headphone level, five small buttons and two rotary footswitches. Exact NANOCORTEX identity checked; lit imagery does not prove current NanOS version or pitch processing state.

**Nano Cortex rear ports**

[![Nano Cortex rear ports](images/neural-dsp-nano-cortex-rear-7d022110953f.jpg)](images/neural-dsp-nano-cortex-rear-7d022110953f.jpg)

[Image source](https://www.stars-music.fr/neural-dsp-nano-cortex_214715.html). Full rear plus left-side view checked: ordinary INPUT, OUTPUT1L, OUTPUT2R/CAPTURE OUT, GND lift, shared EXP/MIDI, headphones with separate level knob, USB-C and center-negative9–12V600mA labeling. Side combo CAPTURE INPUT and BOOST visible and separate from instrument INPUT. Picture does not establish live vocal processing, expression assignment or USB specifications beyond manufacturer manual. Rear powered state unknown.

</details>
<!-- model-images:Neural DSP::Nano Cortex ends -->


Complete original model fields consolidated and partially refreshed **2026-10-17**. Standard Nano Cortex; no Quad Cortex specifications substituted.

### Preserved historical evidence

Checked **2026-10-14**. **Partial records**: `?` means unverified, not No. Native NAM, architecture-limited NAM, converted NAM, proprietary captures and cabinet IRs are different capabilities. An effects-only unit is not necessarily an amp modeler.

K/F/B = rotary controls / footswitches / separate buttons. Push-encoders are counted once. Nano Cortex's rotary footswitches are explicitly called out rather than hidden in the knob count. Dimensions are **W×D×H, mm**. Prices are separate **USD** new and used observations; missing used prices have not been invented.

USB audio input/output counts use the manufacturer's interface convention. A capture microphone connector does not establish a dedicated live vocal-effects path. Do not connect an amplifier's speaker output directly to an instrument/capture input; the appropriate load/interface is required.

- [Nano Cortex current product page](https://neuraldsp.com/nano-cortex); manual sections Hardware Specifications, Effects, Capture Mode, Presets Library, USB Channels and Expression Pedal Configuration.

- **External expression** (No built-in expression pedal): **One shared EXP/MIDI input**
- **K/F/B** (No built-in expression pedal): **7 knobs +2 rotary footswitch encoders /2 FS /5 buttons**; 2 analog switches additional
- **W×D×H; weight** (No built-in expression pedal): **144×103×62**, 620 g
- **Size class** (No built-in expression pedal): Compact
- **Used USD** (No built-in expression pedal): ?
- **New USD observation** (No built-in expression pedal): ?
- **Simultaneous processing / available choices** (Processing, presets, IR and capture formats): **5 FX slots + Neural Capture + IR**, plus input-gate functionality; **50+ effects/utilities** with NanOS 2; per-category counts pending
- **Preset storage** (Processing, presets, IR and capture formats): **64 presets**, four directly assigned hardware quick-access positions; **25 factory +256 user captures** are separate storage
- **Synth / acoustic functions** (Processing, presets, IR and capture formats): Specific synth/acoustic algorithms ?
- **Third-party IR** (Processing, presets, IR and capture formats): **256 user IRs**, 10 factory IRs; five hardware quick-access IR slots
- **NAM / proprietary capture** (Processing, presets, IR and capture formats): **Proprietary Neural Capture**, including onboard capture; NAM compatibility not established
- **Audio/control ports** (Connections, power, software and live use): ¼″ instrument in; XLR/¼″ combo capture in; 2×¼″ balanced out; 3.5 mm phones; shared ¼″ TRS EXP/MIDI Type A; USB-C; DC; remaining capture-routing connector detail pending
- **Power; battery/USB-powered?** (Connections, power, software and live use): **9–12 V centre-negative ≥600 mA OR USB-C 5 V/1.5 A**; no internal battery established
- **Configuration apps and USB functions** (Connections, power, software and live use): **Cortex Cloud iOS/Android** via Bluetooth; desktop full editor not established; USB audio **4-in/3-out**, fixed 48 kHz; Windows driver /macOS class-compliant
- **Other important differences** (Connections, power, software and live use): Onboard capture; **no phantom power for condenser capture mic**; ordinary USB-A power is insufficient for full operation

Retained original source URLs: https://neuraldsp.com/manual/nano-cortex, https://neuraldsp.com/nano-cortex

The [complete original comparison](../MULTI-EFFECTS.md)<!-- historical-link:neural-dsp-001 --> remains available; no source or incoming link removed.

### Current comparison fields

| Field | Evidence and qualification |
|---|---|
| Expression | No built-in pedal; one external EXP/MIDI Type A socket, mutually exclusive modes. Latching/momentary documented; momentary needs Latching Emulation. Setup-article conflict retained below. [M] |
| Expression / all-preset volume scope | **Unverified**,not No. [Current NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex) lists LEVEL with adjustable/reversible0–100% range;[manufacturer setup article](https://neuraldsp.com/getting-started/using-midi-on-nano-cortex) lists GAIN/BASS/MID/TREBLE/AMOUNT without LEVEL. Neither states universal assignment across presets. Calibration persistence is separate. Physical LEVEL controls mains;HP has its own knob. EXP target identity,held-position recall,bypass/phones/tail/loop coverage remain unresolved. Rechecked2026-10-31;no app/device test. |
| K/F/B | 7 knobs **plus2 rotary footswitch encoders /2 footswitches /5 digital buttons**; two analog switches additional. [M] |
| W×D×H; weight | **144×103×62mm;620g**. [M] |
| Size class | Compact. |
| Blocks / category choices | **Five effects slots**, two pre/three post, plus capture/IR and separate input gate. Slots have placement restrictions; not54 simultaneous effects. [M,D] |
| Processing / named inventory | [Complete manufacturer names and placement](#nano-cortex--complete-named-effects-and-placement-inventory); current-library and concurrency qualifications retained. |
| Controls / preset recall timing | NanOS2.2.0 manual: preset recall occurs on **footswitch release**, not initial press; holding invokes secondary functions. This is not measured switching latency or general next/previous browsing. [Save/undo scope](#nano-cortex--release-triggered-recall-and-unsaved-edits). |
| Memory / save and undo | NanOS2.2.0 manual: hold SAVE2s to overwrite the current preset;[undated manufacturer guide instead says3s](#nano-cortex--conflicting-manufacturer-save-hold-times). Slowly blinking SAVE indicates unsaved changes. EXIT undoes unsaved preset changes in the documented performance workflow. This does not establish global expression assignment. |
| Preset storage | **64 presets**, four hardware assignments. [M] Capture storage separate: **25 factory plus up to256 additional**; cloud library is not internal memory. [P] |
| Synth / acoustic functions | Transpose documented; exact synth/acoustic simulation algorithms unverified. [D] |
| Third-party IR | **256 user IRs**. Product specifies **10 cabinet models ×30 mic/position variations =300 factory IRs**; older source/manual calls these10 factory IRs. Retain terminology difference; five quick-access slots are not total library capacity. [P,M] |
| NAM / proprietary capture | **Proprietary Neural Capture**, onboard V1 creation; NanOS2.2.0 adds **V2 playback**. That release explicitly restricts V2 creation to Quad Cortex and describes Nano creation as future development; not an available Nano feature. Native/converted NAM compatibility unverified. [R] |
| Audio/control ports | ¼-inch instrument in; XLR/¼-inch combo capture in; two balanced ¼-inch outs; 3.5mm phones; shared TRS EXP/MIDI Type A; USB-C; DC. **Output2R doubles as capture send**,1L monitors; no separate capture-out jack. [M] |
| Power / battery / USB | **9–12V DC≥600mA,center-negative,2.1/5.5mm**, or **USB-C5V/1.5A**. USB-A supports data but insufficient operating power. Internal battery unverified; external USB battery-pack support is not an internal battery. [M,P] |
| Editors / additional unofficial desktop lead | [AJs-Creations Mac/Windows/Linux claims](#nano-cortex--additional-community-editor-platform-and-test-boundaries):nativeMac14+ orElectron Mac12+/Win10–11/64-bitLinux;author says Windows/Linux not pedal-tested. Expression remains per-preset;no manufacturer support orglobal-volume proof. |
| Configuration apps and USB functions | **Cortex Cloud iOS/Android**, Bluetooth editing/update workflow;manufacturer2.8.1 release dated2026-07-22. **Unofficial community Mac/Web-Bluetooth editor identified**,not manufacturer-supported or locally tested;[scope andlimits](#nano-cortex--official-mobile-app-and-community-desktop-editor). Official desktop full editor remains unverified. **USB4-in/3-out,24-bit/48kHz**; Windows driver, macOS class-compliant. [M] |
| Display | LED interface; published graphical-screen diagonal, color technology and touch specifications unverified. |
| Other relevant features | Tuner. Capture mic connector does not prove live vocal processing. **Own2.2.0 Capture Mode text supports dynamic microphones andrequires an external powered preamp for condensers**;[capture-input qualification](#nano-cortex--capture-microphone-and-gain-boundaries). [M] **2-Preset Mode:** FS I recalls A/B; FS II global bypass. **4-Preset Mode:** both switches recall four assignments. Delay/reverb bypass Trails works outside 4-Preset Mode; not preset spillover or EXP tail coverage. NanOS2.2 adds Tremolo, optional mono summing, offline app mode, five cloud backups and capture auditioning. [R] Looper, drums, scenes and parallel routing remain unverified. |
| Routing / mono summing and IR bypass | NanOS2.2.0 Device Settings: **Auto-Sum to Mono** sums when only one cable is in **either1L or2R**,affecting stereo effects,panning andtime-effect trails. **IR Bypass** selects1L,2R orGlobal Bypass;this is cabinet-loader bypass,not whole-device bypass orglobal pedal-volume assignment. Headphone/USB application unverified. [Own manual](https://neuraldsp.com/manual/nano-cortex). |
| USB / complete channel matrix | [Manufacturer SVG visually inspected](#nano-cortex--manufacturer-usb-matrix-visually-resolved), NanOS2.2.0: DAW Input1=dry instrument,Input2=dry Capture Input,Inputs3/4=processed1L/2R. DAW Outputs1/2 play through mains andHP OUT;Output3 feeds input for reamping. No expression-coverage orsimultaneous live-vocal-processing claim. |
| USB / mobile audio and MIDI forwarding | [NanOS 2.2.0 manual](#nano-cortex--mobile-audio-and-midi-source-details) documents iPhone/iPad USB recording separately from Bluetooth editing; MIDI Thru forwards TRS input to USB output. Clock source: Off, USB or TRS MIDI. Adapter/power compatibility and global pedal coverage remain qualified. |
| USB / separate playback level | Same manual lists **USB Playback Volume default−6.0dB**. Slider endpoints andEXP assignment are unspecified here;it is not the Capture Volume−24…+12dB range orproof ofall-source mute. [Own manual](https://neuraldsp.com/manual/nano-cortex). |
| Used IDR | ? — no dependable condition-qualified used offer established. |
| New / retail IDR | **Rp11.900.000,Habis**: [Seven Stereo Music & Audio Store exact hardware](https://shopee.co.id/Neural-DSP-Nano-Cortex-Digital-Effects-Processor-i.16879370.51902266280),shop16879370/item51902266280,Kota Bandung; indexed reopening checked2026-10-17. Historical retail ask, not checkout-confirmed stock or completed sale. Condition grade, warranty region, accessory bundle, shipping/tax and voucher eligibility unverified. |

### Nano Cortex — USB routing and current driver listing

Checked **2026-11-03**. [Manufacturer audio-interface guide](https://neuraldsp.com/getting-started/using-nano-cortex-as-an-audio-interface) specifies **DAW Input1=dry instrument;Inputs3/4=processed stereo;DAW Output3=reamp to device input**. Dry and processed tracks can record together. Direct monitoring precedes DAW routing;the guide recommends disabling DAW track monitoring for that workflow. These routes do not prove expression attenuation of dry recordings,USB playback orheadphones.

The same guide explicitly says **Neural DSP plugin compatibility (PCOM) will not be implemented on Nano Cortex**;computer-hosted plugins can instead use it as an audio interface. This does not establish NAM-file compatibility ortransfer Quad Cortex plugin processing toNano.

[Current downloads index](https://neuraldsp.com/downloads) lists the exact Nano Windows installer **5.74.0,July24,2025**,separately from CortexControl4.1.0 andotherhardware listings. The [own manual](https://neuraldsp.com/manual/nano-cortex) identifies the required Windows USB package as the Nano ASIO driver;Mac needs no driver installation. Installer version is not NanOS firmware or a full desktop editor. OS-version/architecture certification remains open. No installer,template ormanual downloaded locally;no app ordevice operated.

### Category counts and firmware qualifications

[D] [Official device list](https://neuraldsp.com/nano-cortex-device-list), checked2026-10-17: counting named rows gives **54 effects/utilities including the fixed input gate**, or53 slot-selectable entries. Mono/stereo compressor variants count separately. Capture/cabinet rows are excluded from that sum. Category counts: **9 guitar drives,2 bass drives,6 delays,6 reverbs,8 compressors (4 mono/4 stereo),1 pitch,8 modulation,2 filters,3 EQ,4 wah,5 utilities**. Utilities include the fixed input gate. Placement: drives/wah/filter and mono compression any pre; stereo compression any post; pitch pre1; modulation/doubler post1; delay post2; reverb post3; EQ any pre/post. Other utility entries occupy pre slots. Factory capture rows comprise20 guitar amps,4 bass amps and1 bass drive; cabinet list contains8 guitar and2 bass types. These counts are derived from the published rows, not an additional manufacturer headline or simultaneous-block count.

[P] [Official product page](https://neuraldsp.com/nano-cortex), checked2026-10-17, explicitly supports **guitar and bass**. This is the basis for shared bass membership, corroborated by the model-specific bass library; not a sibling-model inference. The page's50+ headline and NanOS2.0 effects list predate the Tremolo row added in2.2. No new unique model is created by adding bass membership.

[M] [Official HTML manual for NanOS2.2.0](https://neuraldsp.com/manual/nano-cortex), checked2026-10-17. Model-specific hardware, power, routing, control and USB sections reviewed; no downloaded manual or executable was used. The complete original15 fields, uncertainty and historical dates remain above. Capture a speaker-level amplifier only through the appropriate load/interface, as the original source warns.

[R] [NanOS2.2.0 release,2025-11-26](https://neuraldsp.com/nano-cortex-updates/nanos-2-2-0-is-now-available): V2 player versus creation distinction applies to that documented release. Its669 downloadable V2 captures across41 device types are cloud content, not factory on-device capacity. [NanOS2.2.1 hotfix,2025-12-10](https://neuraldsp.com/nano-cortex-updates/nanos-2-2-1-is-now-available) fixes a boot failure with an expression or MIDI pedal connected. This later hotfix supersedes any claim that2.2.0 alone is the newest checked release; no complete future-release audit is claimed.

### Remaining verification

Exact external controller wiring/behavior, precise live-vocal/capture-mic limitations, internal battery, published graphical-screen attributes, native/converted NAM, synth/acoustic algorithms and looper/drum/scene support remain open. Source absence is not proof of absence. Price condition, regional warranty, accessories, discounts and current availability require direct seller/checkout confirmation. All model records remain partial.

### Nano Cortex — global expression-volume audit, 2026-10-19

[Manual 2.2.0](https://neuraldsp.com/manual/nano-cortex) lists LEVEL as an expression target, 0–100% adjustable/reversible range, persistent calibration and a shared TRS EXP/MIDI socket. **Across-preset assignment scope is not established.** LEVEL controls main outputs; headphones have a separate knob. Onboard switches recall assigned A/B pairs, not documented general previous/next browsing. Expression attenuation during bypass, headphones, tails or looper use remains unknown.

[Official setup article](https://neuraldsp.com/getting-started/using-midi-on-nano-cortex) lists GAIN/BASS/MID/TREBLE/AMOUNT but omits LEVEL. Preserve this documentation conflict; do not substitute Capture Volume or calibration for global output assignment. See [audit comparison](../EXPRESSION-VOLUME.md). Existing dimensions, offers and revision qualifications remain above; no download or hardware test.

### Nano Cortex — toe switches and control boundaries, rechecked 2026-10-22

[Official NanOS 2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Expression Pedal Configuration and Incoming MIDI CC List:

| Field | Evidence / qualification |
|---|---|
| External expression / toe switches | **Latching and momentary supported; momentary requires Latching Emulation.** Slot bypass offers toe-switch, stationary-pedal and heel/toe modes; delay reaches 2000 ms. This resolves the earlier toe-support gap for documented compatible pedals. |
| External expression / MIDI distinction | **CC1 conveys pedal position**, 0 heel/127 toe; it is not an independent globally assigned volume controller. Analog EXP and TRS MIDI remain alternative socket modes. |
| External expression / unresolved volume scope | LEVEL still appears in the manual target list but not the setup article. Preset-wide assignment, headphone attenuation and bypass/tail coverage remain unverified. Knob Parameter Lock only prevents accidental rotary adjustment; it is not volume-assignment persistence. |

Manual and [setup article](https://neuraldsp.com/getting-started/using-midi-on-nano-cortex) rechecked; preserve their disagreement and the separate capture-volume/main-output/headphone paths. No hardware operation or local downloads.

### Nano Cortex — calibration context and conflicting toe instructions, rechecked 2026-10-28

The [official NanOS 2.2.0 manual](https://neuraldsp.com/manual/nano-cortex) places its explicit OUTPUT 1L/headphone **OUTPUT LEVEL** control in **New Neural Capture → Calibration Settings**. That capture-monitoring context does not prove expression attenuation of headphones during performance. Its expression section still lists LEVEL without stating across-preset assignment persistence.

The [official MIDI setup article](https://neuraldsp.com/getting-started/using-midi-on-nano-cortex) instead ties momentary toe operation to Cortex Control’s knob-latching setting. This conflicts with the manual’s explicit **Latching Emulation** instruction; preserve the discrepancy rather than treating physical-knob latching as toe-switch configuration. Earlier toe support is documented, but exact controller wiring and actual behavior remain untested.

[Exact Shopee hardware offer](https://shopee.co.id/Neural-DSP-Nano-Cortex-Digital-Effects-Processor-i.16879370.51902266280), seller16879370/item51902266280, Seven Stereo Music & Audio Store, Kota Bandung: reader reopened 2026-10-28 returns a month-old **Rp11.900.000 / Habis** snapshot. This refresh does not establish live stock, condition, bundle, voucher eligibility or checkout price; used IDR remains unknown. Earlier dated observations remain above.

### Nano Cortex — MIDI direction and preset-location boundaries, 2026-10-28

| Field | Evidence / qualification |
|---|---|
| Control / MIDI routing | [Own NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex),USB MIDI Out/Incoming MIDI Support: receives over USB-C or TRS Type-A;documented outbound messages use USB. Up to **12 simultaneous CC/PC messages per preset load**,or **12 per footswitch press**,with channel1–16 andCCnumber/value orPCbank/program. These are outbound automation,not global analog volume assignments. |
| Preset / MIDI addressing | Preset slots map to **PC0–63**. Dragging a preset to another slot inherits the destination slot’s address;the manual’s reorder paragraph calls these CC assignments despite its PC-view instructions. Preserve that wording inconsistency;do not infer expression assignments move or persist from it. |

Parameter Lock still describes temporary rotary inhibition,not across-preset expression assignment. Global volume/headphone/bypass/tail coverage remains unverified. [Manufacturer MIDI guide](https://neuraldsp.com/getting-started/using-midi-on-nano-cortex) independently confirms message limits and direction. No hardware operation or downloads.

### Nano Cortex — exact HAWILA cache conflict,2026-10-28

| Field | Exact hardware offer / qualification |
|---|---|
| IDR / condition-unverified sold-out asks | [HAWILA MUSIK INDONESIA,shop130137603/item24641337425](https://shopee.co.id/Multi-Effect-Pedal-Neural-DSP-Nano-Cortex-Neural-Nano-Cortex-Original-i.130137603.24641337425),KotaSurabaya:directreader month-old cache **Rp12,635,999,Habis**,stale11–12September delivery. Five-month search snapshot **Rp11,599,999,Habis,Dengan Voucher**,withRp5million spend/Rp100,000 discount text andstale29May–1June delivery. Preserve both;voucher eligibility/base-price arithmetic unresolved. No silent subtraction orrange. |

Exact title identifies Nano Cortex hardware. Condition declaration,working state,selected variant,adapter/cables/bundle,regional warranty,authenticity,shipping/tax andcheckout total unknown;not a completed sale orlive-stock proof. Direct late-arrival compensation up toRp10,000 isnot an upfrontdiscount. Earlier SevenStereo offer retained separately. Adapter-only item266947303/27013727938 isexcluded fromprocessor pricing.

### Nano Cortex — expression recall fixes and firmware boundary (2026-10-28)

[Manufacturer NanOS2.2.0 release notes,2025-11-26](https://neuraldsp.com/nano-cortex-updates/nanos-2-2-0-is-now-available),Hardware/expression/MIDI fixes:

| Field | Documented correction / limit |
|---|---|
| Expression / preset reload | Fixes an **unexpected volume increase when reloading a preset with expression assignments**. This establishes a historical recall defect and a documented2.2.0 correction,not guaranteed held-pedal behavior across all presets orscope ofassignment storage. |
| Expression / knob interaction | Assigned parameters **no longer revert to maximum after physical knob adjustment**. Keep separate from knob-latching/ParameterLock and globalvolume assignment. Exact LEVEL/headphone/bypass/tail coverage is not specified by this fix. |

Retain the already recorded2.2.1 connected-pedal boot hotfix;2.2.0 is not asserted newest orinstalled on an offered unit. No bug reproduction,update,download or hardware operation. All-preset volume assignment and actual M-VAVE wiring remain unresolved.

### Nano Cortex — additional indexed hardware ask

Checked 2026-10-28: [behaviouristy, seller1435419712/item27275381109](https://shopee.co.id/Neural-Dsp-Nano-Cortex-Digital-Effects-Processor-Profiling-Pedal-%28Not-Quad-Cortex%29-i.1435419712.27275381109), Kab. Banyuwangi, **Rp16.303.000**, five-month indexed cache. Exact title identifies Nano Cortex hardware and explicitly excludes Quad Cortex. Direct item returns cache miss. No Habis in index is not stock proof.

Condition, working state, selected variant, firmware, adapter/cables/bundle, seller authenticity, warranty/import region, shipping/tax and checkout total remain unknown. Index displays Dengan Voucher and Rp100RB spend/Rp1RB discount; eligibility, cap and base-price arithmetic are unresolved, so no discount is subtracted. Seller rating shown as N/A does not establish fraud or reliability. This is an isolated historical ask, not a verified used/new range, completed sale or purchasing recommendation. Existing Seven Stereo and HAWILA observations remain separate. Global analog expression-volume scope is unchanged.

### Nano Cortex — preset-associated expression evidence

Checked2026-10-28: [manufacturer NanOS2.1.0 notes,2025-07-24](https://neuraldsp.com/nano-cortex-updates/nanos-2-1-0-is-now-available), Preset management, fix expression assignments being deleted from an **unsaved preset** after entering/exiting the Capture menu. This explicitly associates assignment state with a preset; it does **not** document a separate global override or prove one absent. Across-every-preset volume therefore remains unverified. Preserve the later2.2.0 reload/knob-interaction corrections and2.2.1 boot hotfix above. The same2.1.0 notes separately introduce USB playback level, analog-input direct-monitor mute and analog-output mute; those functions do not establish analog EXP control of all audio paths. No firmware/software downloaded or hardware tested.


### Nano Cortex — external expression LEVEL-menu discrepancy reports

Checked **2026-10-28**. [Manufacturer-hosted discussion](https://unity.neuraldsp.com/t/can-the-expression-pedal-be-assigned-to-global-output-level/21384): user rkkk reports missing expression **LEVEL** on2026-02-24 andasks whether Capture Volume replaced it;gleighsd reports the same issue on2026-05-09. The retrieved thread has **no manufacturer staff answer**,andneither report establishes installed firmware/app version. These are firsthand user reports,not manufacturer-certified removal orglobal-scope specifications.

The [current official manual2.2.0](https://neuraldsp.com/manual/nano-cortex),Expression Pedal Assignments,still lists LEVEL. Preserve the conflict andearlier setup-article omission. Do not label LEVEL available on every current unit,removed universally,orCapture Volume equivalent to final master. The precise next evidence needed is firmware/app-qualified manufacturer clarification ordevice observation. Across-preset assignment andheadphone/bypass/tail coverage remain **unverified**. No software downloaded ordevice operated.

### Nano Cortex — reported per-preset MIDI expression workaround

Checked **2026-10-28**: [firsthand manufacturer-community post](https://unity.neuraldsp.com/t/to-use-an-expression-pedal-through-a-midi-foot-controller-connected-to-the-trs-midi-in-of-the-nano-cortex-nc/19858),user **mhlkman,18October2025**, reports using a Blackstar Live Logic controller and Dunlop expression pedal,CC1 range0–127. Their procedure temporarily selects expression mode to edit assignments,saves the preset,then restores MIDI mode;they explicitly say the setup must be repeated per preset. This is a dated user report,not staff confirmation,an official supported workaround orproof about current direct analog mode. Firmware/app versions andexact Dunlop model are unspecified.

The [official NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex),Incoming MIDI CC List,independently identifies CC1 as **pedal position**,not a separate master-volume target. Thus this report does not provide a global-MIDI-volume escape from patch assignments. Keep the direct-analog every-preset verdict **unverified**,with this additional preset-scope evidence;retain the documented LEVEL/setup-article conflict andseparate headphone/bypass/tail uncertainties. No controller wiring oractual-M-VAVE compatibility inferred,andno hardware test.

### Nano Cortex — earlier reported support response and post-EQ workaround

Checked 2026-10-28. In the [manufacturer-hosted LEVEL discussion](https://unity.neuraldsp.com/t/no-level-control-via-expression-pedal/19257), Bryceboulie reports on **2025-08-18** that Neural support said expression LEVEL control was unavailable, despite the manual listing it. This is a user’s account of a support reply: the original correspondence, installed firmware/app versions and a direct staff response are not published. It is stronger historical context for the discrepancy, **not manufacturer-authored confirmation of present firmware behavior**. The later February/May2026 reports remain separately retained.

On **2025-12-30**, Anxel reports using the level of a post-EQ block as a workaround. This consumes an effect slot and does not establish one setup across all presets, final-output mute, headphone coverage or tail attenuation. Do not promote that workaround to a verified global volume feature. Capture Volume’s documented −24dB minimum remains distinct from silence and from master LEVEL.

The [separate after-amp-volume thread](https://unity.neuraldsp.com/t/expression-pedal-volume-control-after-amp-and-before-post-amp-effects/20603), December2025–January2026, leaves the explicit global preset-recall question unanswered. Its suggested capture-output route and perceived tone changes are user observations,not calibrated measurements or manufacturer routing specifications. The [official device list](https://neuraldsp.com/nano-cortex-device-list) remains the primary basis for the Volume utility’s pre-slot restriction. Across-every-preset direct analog volume stays **unverified**;no download orhardwaretest.

### Nano Cortex — expression connector requirements and bypass-mode tails

Checked 2026-10-28 against the [official NanOS 2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Expression Pedal Support and Device Settings.

| Field | Manufacturer evidence / boundary |
|---|---|
| Expression / controller requirements | Requires a **single TRS expression output**; audio wah/volume outputs are unsupported. **Linear and logarithmic curves** work after calibration; optional range controls and polarity switches are supported. This is not a published potentiometer-resistance range or tip/ring wiper pinout, nor certification of a particular M-VAVE controller. |
| Looper / live bypass modes | In **2-Preset Mode**, footswitch I recalls A/B and footswitch II is **global bypass**. In **4-Preset Mode**, both switches recall IA/IB/IIA/IIB. The **Trails setting enables delay/reverb decay when bypassing** and has **no effect in 4-Preset Mode**. It does not establish preset-change spillover or expression attenuation of existing tails. |

These mode-specific findings do not resolve the conflicting LEVEL target lists or all-preset assignment. Headphone, tail and recorded-loop expression coverage remain unverified. Text inspected without a local download or device operation.
### Nano Cortex — electrical limits and headphone rating

Checked **2026-10-31**, [manufacturer HTML manual,NanOS2.2.0](https://neuraldsp.com/manual/nano-cortex),Hardware Specifications. Published ratings,not measurements;no sibling-model transfer.

| Field | Specification / boundary |
|---|---|
| I/O / instrument and capture inputs | Instrument **1MΩ,+10dBu maximum**,¼-inch TRS connector specified;connector type alone does not prove balanced instrument input. Capture combo: **1MΩ TS,45kΩ XLR,+10dBu maximum,+26dB boost gain**. Capture ratings do not establish a live vocal-effects path orphantom power. |
| I/O / output and headphone limits | Main outputs **560Ω**,maximum **+10dBu unbalanced/+16dBu balanced**. Dedicated3.5mm TRS phones: **55mW into20Ω**;source does not specify per-channel power orminimum headphone impedance here. Separate HP OUT knob remains documented;these ratings do not prove expression attenuation. |
| Editor / separate Windows driver | [Own downloads index](https://neuraldsp.com/downloads) lists **Nano Cortex Windows driver5.74.0,2025-07-24**. This is a USB audio driver,not a desktop Nano preset editor orfirmware version. Minimum Windows version/architecture for this package remains unverified. |

Global LEVEL assignment across presets,held-pedal recall,andbypass/headphone/tail coverage remain unresolved. No download,installation ordevice test.

### Nano Cortex — USB channel directions and output-mute exception

Checked **2026-11-01**, [official NanOS2.2.0 HTML manual](https://neuraldsp.com/manual/nano-cortex), Host Monitoring and Device Settings. Channel numbers below use the **DAW viewpoint**.

| Field | Documented route / boundary |
|---|---|
| USB / recording and reamp | DAW **Input1 records dry instrument;Input3/4 records processed stereo**. DAW **Output3 feeds Nano INPUT for reamping**. The inspected prose does not identify recording channel2;no capture-input route inferred. |
| USB / analog monitoring mute | **Mute Guitar Input** removes analog input from the processing chain while USB dry recording remains active. **Mute Guitar Output** suppresses processed guitar at1L/2R but **DAW playback still passes through**. This is not an all-audio output mute. |

Neither route establishes expression attenuation of computer playback orheadphones. The conflicting LEVEL lists andacross-preset assignment verdict remain unresolved. No download ordevice operation.

### Nano Cortex — official mobile app and community desktop editor

Checked **2026-11-01**. [Neural DSP’s Cortex Cloud2.8.1 release,July22,2026](https://neuraldsp.com/news/cortex-cloud-2-8-1-is-now-available),covers iOS/Android,branding changes andminor fixes;it does not announce a global expression-volume role ordesktop editor. NanOS firmware is a separate version.

[WienerDogStudios’s October2–15,2026 community thread](https://unity.neuraldsp.com/t/nano-cortex-desktop-editor-with-full-functionality-over-bluetooth/23480) introduces **DrD85/nano-cortex-editor**. Its [author README](https://github.com/DrD85/nano-cortex-editor) explicitly disclaims Neural DSP affiliation/support anddescribes a Mac app plus Chrome/Edge Web Bluetooth editing. It describes **per-preset expression mappings**,while device masterLEVEL is separate from saved Capture Volume. These author claims are not manufacturer verification ofhardware behavior,global analog assignment orthe disputed official LEVEL menu. No project cloned,app downloaded,code run ordevice connected.

The README’s eight-USB-channel claim conflicts with the manufacturer’s seven(4IN/3OUT);retain official channel evidence. Its optional computer jam player/controller modes are not proof ofan onboard Nano looper. Exact software/firmware compatibility andactual behavior remain untested;all-preset analog volume remains **unknown**.

### Nano Cortex — cloud-backup scope and replacement restore

Checked **2026-11-03** against the [manufacturer NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Cloud Backups section. Cortex Cloud supports **up to five backups** of device items andsettings, explicitly including presets, Neural Captures andimpulse responses. Existing backups can be renamed,updated ordeleted; updating replaces the backup with current device items/settings.

The menu action **Download restores the selected backup to Nano Cortex**, overwriting **all content andsettings currently onthe device**. It is not documented here as a non-destructive merge or a computer-file download. The section doesnot establish automatic backups,firmware rollback,offline restore,orretention ofevery expression calibration/assignment detail. No backup,restore,download,app operation ordevice connection performed. Across-preset expression-volume assignment androute coverage remain unresolved.


### Nano Cortex — capture microphone and gain boundaries

Checked **2026-11-03** in the [official NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex),Capture Mode andNeural Capture Calibration Settings. This narrows the earlier unreverified condenser-power assertion with exact-model manufacturer text.

| Field | Documented capture behavior / boundary |
|---|---|
| I/O / microphone capture return | Dynamic microphones are supported;condenser microphones require an **external preamp to power them**. This is capture-return evidence,not a live vocal-processing input orproof of48V phantom onthe unit. No vocal membership is added. |
| I/O / capture gain controls | Capture-mode GAIN provides **up to+24dB** adjustment;the separate BOOST switch adds a documented **+26dB analog boost**. The manual requires GAIN at0% before enabling BOOST. Do not sum these into a verified50dB preamp specification,maximum clean headroom ormeasured total gain. |

The LEVEL andHP controls in calibration retain their mode-specific qualifications;capture monitoring doesnot resolve performance-mode expression attenuation. Official expression target lists still disagree,andneither establishes an all-preset global override. No microphone connected,voltage supplied,capture performed orfile downloaded.

### Nano Cortex — creative slot limits and knob-pickup scope

Checked **2026-11-04** against the [manufacturer device list](https://neuraldsp.com/nano-cortex-device-list) and [NanOS2.2.0 HTML manual](https://neuraldsp.com/manual/nano-cortex). Listed introduction versions are not installed-version evidence;this is a focused check,not a new complete-profile audit.

| Field | Exact-model finding / qualification |
|---|---|
| Pitch / Transpose placement | Device list: **Transpose,from1.0.0,pre-effects slot1 only**. The checked listing does not specify its numeric range,input polyphony orlatency;do not borrow Quad Cortex pitch/synth specifications. |
| Processing / creative alternatives | **Dual Reverse Delay** uses post slot2; **Envelope Filter/Love Meat** use either pre slot; **Doubler** uses post slot1,all listed from2.0.0. **Tremolo**,from2.2.0,also uses post1,so it cannot occupy that same slot simultaneously with Doubler. Reverse delay,filters anddoubling are distinct from a tracking synth;dedicated synth/instrument simulation remain unverified. |
| Expression / physical-knob pickup boundary | **NanOS2.2.0 manual,Capture Volume & Input Gate:** LEVEL waits until its position matches the LED-indicated value before changing Capture Volume. The separate **Knob Operation Mode** defaults to immediate changes;disabling it enables pickup for knob parameters. Neither is expression-pedal position recall,a persistent all-preset assignment orfinal-output mute. Keep the disputed expression LEVEL list separate. |
| IDR / existing exact hardware cache | [Seven Stereo,16879370/51902266280](https://shopee.co.id/Neural-DSP-Nano-Cortex-Digital-Effects-Processor-i.16879370.51902266280) again shows **Rp11.900.000,Habis**,last-month crawl. Condition,bundle,warranty andcheckout remain unverified;not current availability. |

The seven selected creative records remain separate from this additional catalogue match. Five effect slots andtheir placement restrictions remain;no active-model orinstrument-membership change. Global analog volume,held-pedal recall,bypass/phones/tails/loops andrecording channel2 remain unresolved. No download,app operation ordevice connection.

### Nano Cortex — mobile audio and MIDI source details

Checked **2026-11-04** in the [manufacturer NanOS 2.2.0 HTML manual](https://neuraldsp.com/manual/nano-cortex), Host Monitoring and Device Settings. These are documented features of that revision, not introduction-version claims or device tests.

- **iPhone/iPad USB recording:** the manual names class-compliant audio and GarageBand, with USB-C connection (its example says iPhone15 or later). For older iPhones it names an Apple “Lightning to USB-C Camera Adapter”; exact accessory SKU, power budget and host/OS compatibility are not independently established. This is separate from Cortex Cloud Bluetooth editing, desktop editing and USB-powered-operation requirements.
- **MIDI Thru** forwards incoming **TRS MIDI to USB MIDI output**, not a second physical TRS output or USB-host capability. The shared socket still requires MIDI mode rather than direct analog expression.
- **MIDI Clock Source** selects Off, USB or TRS MIDI. Clock routing does not establish pedal-volume assignment or MIDI-note synthesis.

Across-preset analog volume, the conflicting LEVEL target lists and recording channel2 remain unresolved. The linked USB-matrix SVG was not inspectable with available web tools; no channel assignment inferred. No local download, app operation or device connection.

### Nano Cortex — factory reset content boundary

Checked **2026-11-04**, [manufacturer NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Factory Reset and Device Settings sections. This is documented maintenance behavior,not a reset test orlatest-firmware certification.

| Field | Documented scope / qualification |
|---|---|
| Memory / factory reset | **NanOS2.2.0 reference:** factory reset removes all user content, explicitly **Neural Captures,presets andimpulse responses**, andcannot be undone. It is not simply a global-settings reset orselective preset cleanup. Exact post-reset factory filling,cloud-backup/account deletion andfirmware rollback are not established by this section. The separately recorded cloud restore overwrites device content/settings;backup existence andsuccessful restoration were not tested. No reset,restore,download ordevice operation performed. |


### Nano Cortex — release-triggered recall and unsaved edits

Checked **2026-11-04** in the [manufacturer NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex), Performance Mode → Switching & Saving Presets. Presets recall when the switch is **released**; a hold invokes a secondary function. This explains gesture timing, not a numerical switching delay or gapless audio. The existing four-assignment/two-preset-plus-bypass modes remain distinct from next/previous preset browsing.

A slowly blinking SAVE ring marks an edited preset. **Holding SAVE for2seconds overwrites the current preset; EXIT undoes unsaved changes** in this documented workflow. The separate Capture Volume & Input Gate mode uses EXIT to leave that mode; do not generalize every EXIT press as deleting edits. Preset editing does not establish autosave, persistent expression position or a device-wide volume assignment.

Installed behavior and current factory filling remain untested. No device setting changed, MIDI sent, software installed or manual downloaded locally.

### Nano Cortex — conflicting manufacturer SAVE hold times

Checked **2026-11-05**. The [NanOS2.2.0 manual](https://neuraldsp.com/manual/nano-cortex),Switching & Saving Presets, specifies **two seconds** holding SAVE to overwrite the current preset. The separate [manufacturer preset-management guide](https://neuraldsp.com/getting-started/creating-and-managing-presets-nano-cortex),Creating a Preset step4, instead specifies **three seconds**. That article has no displayed firmware revision; neither source establishes an intentional revision change or measured threshold. Preserve the discrepancy rather than replace the versioned manual with the undated guide.

Both describe saving over the loaded preset; the guide separately uses an empty slot/Create New Preset for a new record. Neither resolves global expression-volume assignment,held-pedal recall or headphone/tail coverage. No save,device operation ordownload performed.

### Nano Cortex — 2.0 pitch and expression-fix scope

Checked **2026-11-04** against the [manufacturer NanOS2.0.0 release notes,April23,2025](https://neuraldsp.com/nano-cortex-updates/nanos-2-0-0-is-now-available). This historical release is not the latest orinstalled firmware.

- **Transpose** gains **Pitch Fine**,while its placement is restricted to **pre-effects slot1**. Fine-control units/range andinput-note polyphony are not established bythese notes. This dates the control/placement change without adding another simultaneous pitch slot.
- A fix addresses **AMOUNT ring dimming immediately attoe** when expression-bypass assignment should respect Switch Delay. Another addresses incorrect enabled-state indication with **momentary switches andLatch Emulation**. These are reported indication/timing fixes,not proof ofglobalLEVEL assignment,output attenuation orcompatibility withan unidentified controller.
- The release also fixes **physical LEVEL pickup inCapture Volume mode afterapp adjustment**,andreported delayed LEDs/multi-parameter expression response while audio ispresent. These are manufacturer fix claims,not measured latency,universal defect resolution orheld-pedal recall acrosspresets.

The existing2.2manual/setup-article target discrepancy remains. Bypass,headphone,tail andrecorded-loop volume coverage remain unresolved. No firmware downloaded,installed ordevice tested;active inventory unchanged.

### Nano Cortex — additional community editor platform and test boundaries

<a id="nano-cortex--additional-community-editor-platform-and-test-boundaries"></a>

Checked **2026-11-05**, author-maintained [Electron editor README](https://github.com/AJs-Creations/nano-cortex-editor) and [nativeMac README](https://github.com/AJs-Creations/nano-cortex-editor-mac). Separate from the previously recorded DrD85 project. **Unofficial,not affiliated with orendorsed byNeural DSP**;source reading only,no clone,download,installation orBluetooth connection.

| Edition | Author-stated compatibility and limits |
|---|---|
| Native SwiftUI | **macOS14+**,Intel/AppleSilicon;author lists Nano firmware2.2.1 testing. This doesnot certify other firmware ormacOS releases. |
| Electron | **macOS12+,Windows10/11 64bit,Linux x86-64/ARM64 withBlueZ andBLE4.0+**. Author explicitly says **Windows/Linux builds have not been tested with a pedal**. Build availability isnot verified hardware compatibility. |
| Editing / connection | Author describes64-preset editing,four footswitch-slot assignments and **per-preset expression** heel/toe/bypass controls. Only one pedal Bluetooth connection atatime;official phone app must release it. This doesnot establish global analog volume orresolve the disputed LEVEL menu. |

The retrieved [Electron v1.2.1 release](https://github.com/AJs-Creations/nano-cortex-editor/releases/tag/v1.2.1),displayed **October24,commit35fa72c**,reports preview/audition cleanup andBluetooth disconnect/reconnect fixes. README observations above aredated current-main claims,not verified asidentical tothat tag. No package integrity,code security orsave/restore behavior was tested. Official Cortex Cloud mobile editing remains a separate supported path.

### Nano Cortex — complete named effects and placement inventory

Checked **2026-11-05**, [manufacturer device list](https://neuraldsp.com/nano-cortex-device-list), including NanOS2.2.0 Tremolo. M/ST compressor pairs each represent two entries.

| Category | Count | Slots | Complete names |
|---|---:|---|---|
| Guitar drive | 9 | pre | Chief BD2; Chief OD1; Exotic; Exotic Z Boost; Facial Fuzz; Green 808; Obsessive Drive; OD250; Rodent Drive |
| Bass drive | 2 | pre | Exotic Bass Z Boost; Microtubes B3K |
| Delay | 6 | post2 | Analog Delay (ST); Circular Delay; Digital Delay (ST); Dual Delay; Dual Reverse Delay; Tape Delay (ST) |
| Reverb | 6 | post3 | Ambience; Cave; Hall; Mind Hall; Modulated; Room |
| Compressor | 8 | M:pre; ST:post | Legendary 87 (M)/(ST); Opto Comp (M)/(ST); Solid State Comp (M)/(ST); VCA Comp (M)/(ST) |
| Pitch | 1 | pre1 | Transpose |
| Modulation | 8 | post1 | Chief CE2W (ST); Chief DC2W (ST); Chorus 229T; Dream Chorus (ST); MX Flanger; MX Phase 95; MX Vibes; Tremolo |
| Filter | 2 | pre | Envelope Filter; Love Meat |
| EQ | 3 | pre/post | Graphic-9; Low-High Cut; Parametric-3 |
| Wah | 4 | pre | Bass Wah; Bubba Wah; Crying Clyde Wah; Crying Wah |
| Utility | 5 | mixed | Adaptive Gate; Doubler; Input Gate; Utility Gate; Volume |

**54 entries;53 selectable.** Input Gate is fixed;Doubler uses post1;remaining utilities use pre slots. Pre/post compressor variants count separately. Five slots remain the concurrency boundary; named availability does not prove installed contents, synthesis or global volume. Earlier source/release qualifications remain.

### Nano Cortex — manufacturer USB matrix visually resolved

Checked **2026-11-06**, [NanOS2.2.0 manual,Computer Integration→USB Channels](https://neuraldsp.com/manual/nano-cortex) and its [USB MATRIX V4 SVG](https://images.ctfassets.net/8puu65w27ud0/4ZPV99X3f0yEWl6PgJrwQ9/31b0707cae5bd6d54300a55db4b88464/usb-matrix-v4.svg). Static local rendering succeeded after the web reader rejected SVG. Source385530bytes,SHA-256 `c22ca4392439280b3380f4199a302c0bc06f066ff189d85b1ac208e66f257e2e`;rendered1600×1509 andactually inspected.

The diagram expressly identifies **DAW Input2 as dry Capture Input**;Input1 is dry instrument,3/4 processed1L/2R. **Host playback1/2 reaches1L,2R andHP OUT**;Output3 feeds the processing input for reamping. Channel names use the host perspective. This resolves the previously uninspected matrix andchannel2 gap,not a stereo instrument-input claim orproof ofindependent live vocal processing.

These routes do not prove global expression assignment,LEVEL availability,headphone attenuation,bypass/tail/loop coverage oractual-device behavior. Older inaccessible-diagram notes remain historical;no device connection,driver installation orfirmware update. Existing instrument membership and402-model total unchanged.

## Quad Cortex

<!-- firmware-pitch:Neural DSP::Quad Cortex begins -->
### Firmware and pitch audit — Neural DSP Quad Cortex

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2021-03-18 (manufacturer shipping announcement). Manufacturer confirms customers are already receiving units. January 2020 preorders and the delayed planned November 2020 launch are not actual shipping dates. [launch 1](https://neuraldsp.com/quad-cortex-updates/quad-cortex-is-here) |
| Firmware / latest verification | CorOS 4.2.0 — Latest verified. Neural DSP released CorOS 4.2.0 for Quad Cortex and Quad Cortex mini on December 16, 2026. It adds 18 virtual devices and expands MIDI control. The separate desktop editor is now called Quad Cortex Control and also reached 4.2.0. [firmware 1](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) [firmware 2](https://neuraldsp.com/quad-cortex-updates) [firmware 3](https://neuraldsp.com/device-list) |
| Firmware / release date | 2026-12-16 (day precision) |
| Firmware / release-to-update duration | 5.75 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Poly Octaver Ensemble in CorOS 4.2.0 is polyphonic, with independently mixed −2, −1, +1 and +2 octave voices. Chord tracking for Transpose, Pitch Shifter and Wham remains unverified. The other ten Pitch devices are Aggi Sub Octaver, Chief OC2, Minivoicer, Multivoicer, Pitch Correction, Pitch Shifter, Poly Octaver, Subharmonic Synth, Transpose and Wham. [pitch 1](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) [pitch 2](https://neuraldsp.com/quad-cortex-updates/coros-4-1-1-is-now-available) [pitch 3](https://neuraldsp.com/device-list) [pitch 4](https://neuraldsp.com/manual/quad-cortex) |
| Pitch / preset recall | CorOS 4.2.0 supports previous and next preset selection with MIDI CC 63, values 0 and 1 respectively. Pitch blocks belong to the preset grid; 256 presets per setlist and eight scenes. CorOS 4.1.1 specifically fixes Multivoicer MIDI-channel recall when reloading a preset. Expression assignments remain subject to the existing per-preset documentation. |
| Pitch / DSP resources | No isolated pitch CPU percentage verified. The 4.1.1 manual reports that CPU Monitor shows the active preset and Cortex Control can display usage per device block. Bypassing or disabling blocks does not free CPU; Global EQ and input gates may be disabled automatically when resources are exceeded. Grid capacity is not a pitch DSP benchmark. |
| Pitch / qualifications | Factory Pitch category and separately licensed plugin devices must not be conflated. No physical-unit latency or chord-tracking test performed. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware and the new pitch algorithm checked on 2027-01-01. Earlier preset and CPU limits retain their 4.1.1 manual basis. The documented octave effect does not establish general-purpose polyphonic transposition.

Earlier firmware evidence as of 2026-11-22 · Latest entry checked in the manufacturer update index. Fixes erroneous resource warnings, preset artifacts, Minivoicer level and Multivoicer MIDI-channel recall. Cloud-side Capture changes are not device firmware releases.

Sources checked:

- [Neural DSP release notes for CorOS and Quad Cortex Control 4.2.0](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) — December 16, 2026. Both hardware models are named. The additions include Poly Octaver Ensemble, Drawbar Organ Synth and Harmony Reverb. MIDI CC 63 steps through presets and CC 65–68 address the four Grid rows. (checked 2027-01-01).
- [Quad Cortex update history](https://neuraldsp.com/quad-cortex-updates) — The latest firmware entry is 4.2.0, following 4.1.1. (checked 2027-01-01).
- [Quad Cortex device list for CorOS 4.2.0](https://neuraldsp.com/device-list) — The standard Pitch table has 11 rows and Synth has two. Harmony Reverb is listed under Reverb. The plugin and announced-device tables are separate. (checked 2027-01-01).
- [Quad Cortex is here](https://neuraldsp.com/quad-cortex-updates/quad-cortex-is-here) — March 18 2021 shipping confirmed; January 2020 preorders distinguished. (Manufacturer HTML checked 2026-11-22).
- [CorOS 4.1.1 release](https://neuraldsp.com/quad-cortex-updates/coros-4-1-1-is-now-available) — September 16 2026 release; four fixes including Multivoicer recall. (Manufacturer HTML checked 2026-11-22).
- [Quad Cortex update index](https://neuraldsp.com/quad-cortex-updates) — Newest listed release is CorOS 4.1.1. (Manufacturer HTML checked 2026-11-22).
- [Quad Cortex device list](https://neuraldsp.com/device-list) — Ten factory Pitch entries, model inspirations and introduction versions. (Manufacturer HTML checked 2026-11-22).
- [Quad Cortex manual 4.1.1](https://neuraldsp.com/manual/quad-cortex) — Preset/scenes, CPU monitor, per-block display and bypass resource behavior. (Manufacturer HTML checked 2026-11-22).

<!-- firmware-pitch:Neural DSP::Quad Cortex ends -->

<!-- model-images:Neural DSP::Quad Cortex begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Quad Cortex powered top panel**

[![Quad Cortex powered top panel](images/neural-dsp-quad-cortex-top-eb954c758247.jpg)](images/neural-dsp-quad-cortex-top-eb954c758247.jpg)

[Image source](https://motorcityguitar.com/products/neural-dsp-quad-cortex-quad-core-digital-multi-effects-modeler-profiling-pedalboard). Visually inspected exact overhead retail image: illuminated touchscreen and footswitch LEDs; eleven rotary footswitches, separate master-volume knob and power control. Marketing image, not a hardware test.

**Quad Cortex rear connectors**

[![Quad Cortex rear connectors](images/neural-dsp-quad-cortex-rear-fc9c9da0721a.jpg)](images/neural-dsp-quad-cortex-rear-fc9c9da0721a.jpg)

[Image source](https://www.gearmusic.com/store/product/neural-dsp-quad-cortex-quad-core-digital-effects-modeler-profiling-floorboard?sku=QUAD-CORTEX). Visually inspected rear angle: two combo inputs; sends/returns 1/2, OUT3/L and OUT4/R, separate capture out and headphones, XLR OUT1/L and OUT2/R, MIDI IN and THRU/OUT, EXP1/2, USB-B and 12V DC. Full Quad Cortex, not Nano or mini. Retail rendering does not establish hardware revision or test operation.

</details>
<!-- model-images:Neural DSP::Quad Cortex ends -->


Partial record checked **2026-10-17**. Full Quad Cortex,distinct from Nano Cortex andQuad Cortex mini. At that check the product page advertised CorOS 4.1.0 and the manual covered 4.1.1. See the firmware audit above for 4.2.0. Seller firmware unverified.

| Required field | Evidence / qualification |
|---|---|
| Built-in / external / toe expression | **Two external expression inputs** [qc-p]. Manual4.1.1 supports TRS sweep pedals anddualTRS sweep/toe outputs;latching toe supported,momentary requires Latch Emulation. Wah/volume audio outputs unsupported. Global calibration persists;expression-assigned values excluded fromScene data. Built-in pedal unverified [qc-m]. |
| Knobs / footswitches / buttons | **12 rotary /11 footswitches /1 power button**,derived:11 combined stomp/rotary actuators plusMaster Volume;A–H,BankUp, BankDown,Tempo. Hardware table confirms one capacitive power button;power separate from footswitches;encoder presses counted once [qc-p] [qc-m]. |
| Display | **7-inch multitouch** main display [qc-m]; published color specification not yet checked. **Gig View labels footswitch assignments on this shared display**, not separate physical scribble-strip screens. Manufacturer manual 4.1.1, checked 2026-10-31, describes full-display Preset/Scene/Stomp/Hybrid views; swipe up or optionally hold BANK DOWN+TEMPO to access. [Current manual](https://neuraldsp.com/manual/quad-cortex) |
| Dimensions / weight | **290×195×69 mm;1.95kg**,manufacturer dimensions;axis labels not explicit in retrieved prose [qc-p]. |
| Simultaneous blocks / category choices | Manufacturer demonstrates four amp models plus stereo reverbs andother effects;not a universal maximum. Headline90+amps,100+effects,1000+IRs;exact category census unresolved [qc-p]. Manual4.1.1: **4rows×8slots=32 grid slots**,subject to CPU availability;not32arbitrary simultaneous algorithms. Bypassing blocks does not reduce CPU;GlobalEQ/InputGate automatically disable when resources exceeded. Maximum2side-chain devices per row pair [qc-m]. |
| Processing / inspected category choices | Earlier device list through CorOS 4.1.0: **GuitarAmps83,BassAmps13,GuitarCabinets62,BassCabinets8,GuitarOverdrive24,BassOverdrive5,Delay12,Reverb18,Compressor15;Pitch10,Modulation23,Morph6,Filter4,EQ6,IRLoader8,Wah7,Looper1,Synth1,Utility12**. Counts include separately named mono/stereo/Lite/side-chain variants;not simultaneous limits orunique underlying algorithms. Counts are source-table entries,including amp channels/modes,not distinct physical amps,cabIR files orfactoryRig occupancy. Capture andlicenced-plugin totals still unaudited. Separate Plugin devices table explicitly requires corresponding licences;not included in these standard counts. This earlier count includes 4.1.0 additions and does not establish seller firmware [qc-d]. |
| Processing / standard devices in CorOS 4.2.0 | [Neural DSP device list](https://neuraldsp.com/device-list), checked 2027-01-01. Guitar amps 83, Bass amps 13, Guitar cabinets 62, Bass cabinets 8, Guitar overdrive 24, Bass overdrive 6, Delay 12, Reverb 20, Compressor 19, Pitch 11, Modulation 25, Morph 6, Filter 4, EQ 7, IR loader 8, Wah 8, Looper 1, Synth 2, Utility 13. These are named rows, excluding captures, separately licensed plugins and unreleased devices. Four US Tweed Basslad entries became modes of one Reissue device. The 18 additions listed in the [release notes](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) therefore do not imply 18 more rows. |
| Preset / factory / user memory | Manual4.1.1: **256 full presets per setlist**;Factory/MyPresets setlists cannot be deleted. Setlist maximum,combined capacity andfactory occupancy unresolved. SceneA–H recall anddesktop shortcuts1–8 document **eight Scene selections** [qc-m]. Separate libraries: **2048 user captures alongside factory captures,and2048IRs**,each up to30folders/four nesting levels;folder links do not duplicate storage. Compatible virtual devices,GlobalEQ andI/O settings each support **32 user parameter presets**,not32full signal chains [qc-m]. |
| Synth / acoustic | CorOS 3.3.0 introduced Mono Synth, an enhanced version of the Overlord engine. [CorOS 4.2.0](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) adds the polyphonic Drawbar Organ Synth with ten drawbars, rotary speaker and dry blend. Subharmonic Synth stays in Pitch. Harmony Reverb adds two independently pitched reverb voices. Electric-to-acoustic simulation remains unverified [qc-d]. |
| Audio I/O | Two TS/TRS/XLR combo inputs with mic preamps/phantom;dual FX loops;two balancedTRS andtwo balancedXLR outs;headphones;capture out. [qc-p]. Manual4.1.1:returns2×¼-inchTRS,1Mohm;sends2×¼-inchTRS ground-cancelling,560ohm,+9.5dBu;phones¼-inchTRS,300mW(load unspecified). InputXLR9.4kohm/TS10kohm–10Mohm,+60dBmaxgain. MainXLR560ohm,+9.5dBu. **Connector discrepancy:** headingTRS OUT3/4 butconnector printsTS-F;balanced+15.5/unbalanced+9.5dBu,560ohm. Retained,not silently corrected. Capture-out format unresolved [qc-m]. |
| Control / USB | MIDI in,out/thru;dualEXP;USB audio/MIDI/updates. [qc-p]. Manual4.1.1 confirms **8in/8out USB audio**;**USB Audio Class2.0,fixed48kHz**;MIDI5-pinDINin/out. USB power andcomplete socket census unresolved [qc-m]. |
| Power / battery / USB operation | **12V DC,≥3A,centre-negative**,supplied adapter;not measured consumption. Battery/USB operation andbarrel dimensions unresolved [qc-m]. |
| IR / NAM / captures | Proprietary Neural Capture:V1 runs offline ondevice;V2 uses Cortex Cloud processing. User IR transfer via cloud documented [qc-p]. Manual4.1.1:compatible **WAV uploads resized to1024samples,approximately21ms** through CortexCloud,regardless oforiginal length. CortexControl supports WAV drag/drop intoIR library. Accepted sample-rate/bit-depth limits andnative/converted NAM unresolved [qc-m]. |
| IR / captures — V2 workflow | Manual4.1.1: V2 creation requires CortexControl login,connected hardware andcloud training;Windows needs latestpublic audio driver,microphone permission may be requested. Captures autosave privately tocloud. **40sessions/user/day**,typically10min each;not guaranteed timing. Compressor captures withaggressive threshold/long release may differ fromhardware [qc-m]. |
| Processing / plugin licences | Manual4.1.1: compatible paidplugin devices require perpetual licences verified viaNeuralDSP/linked iLok account;14-daytrials do notqualify. One-time online validation allows offlineuse afterward;changing account canchange availability. Limit3QuadCortex plus3mini devices peraccount;fourthQuadCortex bypasses lockedplugin blocks. A usedhardware offer doesnot establish licence ownership/transfer [qc-m]. |
| Editor platforms / drivers | [Quad Cortex Control 4.2.0](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) is the new name for Cortex Control. Cortex Mobile iOS/Android cloud discovery distinct from fulldevice editor. [qc-p]. Manual4.1.1 Cortex Control requires USB-connected hardware,no standalone processing;**macOS13+**,Intel i5fourth-gen+/AppleM1+;**Windows10+**,i5fourth-gen+,latest QuadCortexASIO driver. Both8GBRAM,100MBstorage. Host minima are editor requirements,not firmware installation proof [qc-m]. |
| Practical features | Preset,Scene,Stomp,Hybrid modes andmetronome documented [qc-m]. **Looper X** is a Grid block with optionalglobal I/O routing;A–H action mapping andMIDI CC control. Record/overdub,punch-in,duplicate/re-loop,one-shot,half-speed,reverse,undo/redo. Toggle/momentary record/overdub/punch modes. Quantize totempo/externalMIDI clock;clock disables threshold autostart. Pre-roll1/2/4bars;fixed recording length1–32bars. Numericseconds maximum,export/power-off persistence,drums andswitching tails unresolved;bars are not a fixed-time specification [qc-m]. |
| Bass capability | Manufacturer explicitly identifies guitar andbass algorithms;not equal low-end performance certification [qc-p]. |

### Quad Cortex — separate IDR hardware offers

| Condition / access | Amount | Exact evidence / qualifications |
|---|---:|---|
| Condition-unverified indexed ask | **Rp38.500.000** | [Gelora Musik Serpong,seller306155985/item42028931563](https://shopee.co.id/Digital-Effects-Modeler-Gitar-Neural-DSP-Quad-Cortex-Quad-Core-i.306155985.42028931563),Kab.Tangerang. Direct indexed body checked2026-10-17,month-oldcrawl;August26–28delivery stale. Condition,stock,variation,bundle,adapter,warranty,authenticity,installedOS,shipping/tax/voucher/final total unknown. Rp10k late compensation notdiscount. Not live checkout orsale. |
| Condition unknown;Habis | **Rp30.899.999** historical clean-URL snapshot;**Rp30.999.999** later tracking-URL snapshot | [HAWILA MUSIK INDONESIA,seller130137603/item5704605568](https://shopee.co.id/Neural-DSP-Quad-Cortex-Quad-Core-Guitar-Digital-Effects-Modeler-Original-i.130137603.5704605568),KotaSurabaya. Search evidence checked2026-10-17:two-month versusone-monthcrawl,July23–25 versusSeptember9–11delivery,bothHabis. Snapshot difference does not prove current price movement. New/used,working state,bundle,variation,warranty andcheckout availability unresolved;no completed-sale claim. |
| Verified new IDR | ? | Not established. |
| Verified used IDR | ? | Not established. |

[qc-d]: https://neuraldsp.com/device-list
[qc-p]: https://neuraldsp.com/quad-cortex
[qc-m]: https://neuraldsp.com/manual/quad-cortex

No download orvisual inspection claimed;current web documentation does not prove seller firmware orlive stock.

### Quad Cortex — expression assignment, recall and output boundary

Checked2026-10-28 in [own4.1.1 manual](https://neuraldsp.com/manual/quad-cortex),Expression Pedals/Master Volume/Global Controls. Assignments target Grid-block parameters withadjustable/reversible MIN/MAX;Set Parameters as Defaults can retain assignments forblocks. Calibration isglobal. Pedal position/toe state persist onpreset loads rather than being saved;assigned values areexcluded fromScenes. These do not establish an all-preset expression-to-master override. Master knob output-checkbox selection isseparate. Dedicatedphones confirmed;EXP attenuation ofphones,bypass,tails andrecordedloops remains unknown. BANKUP/DOWN selectpresets inScene/Stomp modes;Preset mode insteadbanks thenA–H selection.290×195mm failspreferredrectangleeitherorientation. Existing ordinaryguitar/bass processing andtwoTRSEXP inputs retained;layout lacks abuilt-intreadle. No hardware test ordownload.

## Quad Cortex mini — partial discovery

Checked2026-11-01. Exact **mini**, announced **2026-01-21** as guitar/bass hardware [QCM-N]. Separate from Quad Cortex and Nano Cortex. **Outside active counts and ALL-instrument rows** pending complete profile verification. Earlier ledger search-query mentions were not a model record.

| Field | Exact-model evidence / qualification |
|---|---|
| Display / layout | Shared **7-inch color touchscreen**, four rotary footswitches; eight Scene/Stomp assignments use two pages, not eight physical switches or individual LCD strips. [QCM-P] |
| Controls | Four stomp/rotary encoders; dedicated +/− volume buttons; mechanical power switch separate. Full visual census pending. [QCM-M] |
| Ordinary guitar / analog expression | Instrument INPUT1; one¼-inch TRS EXP input. Expression2 is MIDI-only. No built-in treadle identified; exact resistance/pinout and mini-specific dual-output toe wiring remain unverified. [QCM-P,M] |
| Assignment / global-volume scope | Assign parameters from a **Grid block** and set reversible MIN/MAX. Global calibration and held-position retention across preset loads are documented; neither establishes universal volume assignment without per-preset blocks. All-preset global override remains **UNVERIFIED**, not No. [QCM-M] |
| Volume position / coverage | Calibration indicator0.00–1.00 is not an audio attenuation range. Defaults can retain block assignments. Bypass/headphone/tail/recorded-loop attenuation and global endpoints remain unverified. [QCM-M] |
| Headphones / navigation | Dedicated3.5mm stereo phones. SCENE/STOMP: hold A+C preset down, B+D up; PRESET mode uses those pairs for banks of four. Separate from expression coverage. [QCM-P,M] |
| Footprint / mass | Published22.8×11.8×6.5cm;1.5kg. Product calls22.8×11.8cm the footprint;228mm side exceeds preferred200mm even before cable clearance. Axes not silently relabeled. [QCM-N,P] |
| Processing / categories | Product advertises200+ Virtual Devices,2000+ Captures,1000+ IRs. These are library headlines, not simultaneous-block counts or complete per-category inventories. CPU/routing ceilings remain pending. [QCM-P] |
| Memory |3072 user presets;2048 user Captures;2048 user IRs. Factory rig-preset filling unverified;2000+ Factory Device Presets are not extra rig slots. [QCM-P] |
| Audio / control I/O |¼-inch TS input1; combo XLR/TRS input2/capture with phantom; shared TRS SEND1/2 and RETURN1/2; stereo XLR and¼-inch TS outputs; phones; TRS EXP;3.5mm Type-A MIDI IN/OUT-THRU; USB-C; DC. [QCM-P] |
| Power |12V DC1.2A,center-negative2.1/5.5mm locking connector; supply included. Battery/USB operation and measured draw unverified; original Quad Cortex3A specification not transferred. [QCM-P] |
| IR / capture / NAM | User IR storage and Neural Capture V1/V2 support listed. Creation/version/online limits,accepted IR formats/lengths and native/converted NAM remain pending. [QCM-P] |
| Editor / USB | Quad Cortex Control (formerly Cortex Control). USB audio 8-in/8-out. OS/architecture and complete MIDI behavior pending. [QCM-P] |
| Firmware | The [CorOS 4.2.0 release](https://neuraldsp.com/quad-cortex-updates/coros-and-quad-cortex-control-4-2-0-are-now-available) on 2026-12-16 explicitly includes the mini. The earlier product page and manual referred to 4.1.0 and 4.1.1 respectively. Installed firmware remains unverified. [QCM-P,M] |
| Other features | Scenes, Hybrid and Looper documented. CorOS 4.2.0 adds the polyphonic Drawbar Organ Synth and Poly Octaver Ensemble. Looper timing and retention, drums and acoustic simulation remain unverified. [QCM-P] |
| IDR / exact hardware | New/used unknown. Exact Shopee Indonesia mini search recovered no qualified item; not evidence of absence. Seller/item,condition,variant,bundle,stock,region,voucher anddelivered total unresolved. |

Partial status preserves the remaining fields explicitly; no inventory admission,hardware test,software installation orlocal download. Shared-screen classification does not displace individual-LCD processors in the priority queue.

[QCM-N]: https://neuraldsp.com/news/introducing-quad-cortex-mini
[QCM-P]: https://neuraldsp.com/quad-cortex-mini
[QCM-M]: https://neuraldsp.com/manual/quad-cortex-mini
