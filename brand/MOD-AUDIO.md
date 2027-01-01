# MOD Audio — multi-effects discovery

[Repository](../README.md) · [Footswitch displays](../FOOTSWITCH-DISPLAYS.md) · [Web editors](../WEB-EDITOR.md#multi-effects-pedals)

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [Duo](#duo)
- [Footswitch XF4 — partial controller discovery](#footswitch-xf4--partial-controller-discovery)
<!-- brand-index ends -->

## Duo

Open the [MOD Web GUI](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide) at `http://modduo.local` or `http://192.168.51.1` over USB to edit pedalboards and map controls. The [web editor comparison](../WEB-EDITOR.md#multi-effects-pedals) also covers Duo X and Dwarf.

<!-- firmware-pitch:MOD Audio::Duo begins -->
### Firmware and pitch audit — MOD Audio Duo

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2016-02 (first Kickstarter Pioneer units shipped; later NAMM launch is separate). Manufacturer timeline identifies February 2016 as first Duo shipments. October 2014 crowdfunding and January 2017 NAMM launch are not the first shipment. [launch 1](https://mod.audio/about/) |
| Firmware / latest verification | MOD OS 1.14.0.3373 — Latest verified. MOD’s November 28 hotfix keeps the selected 256-frame buffer after reboot. The original Duo needs manual installation of the Duo package. November 5 dates the initial 1.14 series release. Dwarf 1.14.1 and the 1.15 release candidate are separate. No device test. [firmware 1](https://forum.mod.audio/t/release-1-14/13663) [firmware 2](https://wiki.mod.audio/wiki/Releases) |
| Firmware / release date | 2026-11-28 (day precision) |
| Firmware / release-to-update duration | 10.75–10.82 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. MOD pitch-shifter author explicitly confirms polyphonic shifting without note detection; Harmonizers instead use monophonic note tracking. Drop −12 semitones; Capo +12; SuperCapo +24; 2Voices and SuperWhammy −12…+24. This is plugin-specific support, not every pitch/synth plugin being polyphonic. [pitch 1](https://forum.mod.audio/t/pitch-shifting-tracking/157) [pitch 2](https://forum.mod.audio/t/pitch-shifters-finally-in-plugin-store/648) [pitch 3](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide) [pitch 4](https://wiki.mod.audio/wiki/FAQ) [pitch 5](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) |
| Pitch / preset recall | Store plugin parameters and routing in pedalboards; snapshots hold parameter states within a board. In WebGUI, save the containing board after snapshot edits. Exact factory/user/total capacity remains unverified; storage size is not a preset count. |
| Pitch / DSP resources | Shared plugin-dependent CPU budget, with fidelity/quality versus processing tradeoff. Capo costs less than SuperCapo; 2Voices costs less than separate Drop+SuperCapo per manufacturer plugin announcement. No controlled Duo-specific percentage located; Duo X instance counts and whole-board meter readings are not Duo algorithm costs. |
| Pitch / qualifications | Author-recalled July 2016 latency at 48kHz/128 samples: Drop 18.67ms, Capo 29.33ms, SuperCapo/SuperWhammy 40ms. Author cautioned values may change; not current measured latency. Original Duo has no direct analog expression socket; external MIDI/Control Chain hardware is separate. Plugin-store updates are separate from OS firmware. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware rechecked on 2027-01-01. The pitch evidence retains its 2026-11-22 review date and original revision limits.

Earlier firmware evidence as of 2026-11-22 · Current stable table and manufacturer announcement both list the original Duo build 3370. Duo requires manual installation and prior 1.13.5; no automatic update offer. Separate Duo/Duo X/Dwarf files are not interchangeable. Build matches RC6 sources except version/report-link changes. Historical 1.13.5 and end-of-service statements below remain dated history, not the latest release. No update installed.

Sources checked:

- [MOD OS 1.14 release and November 28 hotfix](https://forum.mod.audio/t/release-1-14/13663) — Post 19 dates build 3373 and confirms the buffer fix. The updated first post identifies the separate Duo download and initial upgrade from 1.13.5. (checked 2027-01-01).
- [MOD stable releases for Duo](https://wiki.mod.audio/wiki/Releases) — The 1.14 row retains the series date but now links the original Duo file modduo-v1.14.0.3373.tar. (checked 2027-01-01).
- [MOD official company timeline](https://mod.audio/about/) — First Duos shipped to Kickstarter backers in February 2016; crowdfunding predates shipment. (Manufacturer page body inspected).
- [MOD official stable releases](https://wiki.mod.audio/wiki/Releases) — Stable 1.14 dated November 5, 2026; original Duo file modduo-v1.14.0.3370.tar, distinct platform files. (Manufacturer wiki current table inspected).
- [MOD OS 1.14 release announcement](https://forum.mod.audio/t/release-1-14/13663) — Original Duo included in tested release build 3370; manual upgrade from 1.13.5. Historical end-of-service wording does not override this actual release. (Manufacturer Gianfranco post November 5, 2026 inspected).
- [MOD pitch-shifter author on note handling and latency](https://forum.mod.audio/t/pitch-shifting-tracking/157) — Pitch shifters polyphonic without note tracking; Harmonizers monophonic. Recalled 48kHz/128-frame latencies include explicit version-change caveat. (Original plugin author couts post July 4, 2016 inspected).
- [MOD stable pitch-shifter plugin announcement](https://forum.mod.audio/t/pitch-shifters-finally-in-plugin-store/648) — Drop/Capo/SuperCapo/2Voices/SuperWhammy ranges, adjustable fidelity and relative CPU costs; no fixed percentage. (Manufacturer team announcement September 21, 2016 inspected).
- [MOD Duo official user guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide) — Two push knobs/two switches, saved pedalboard parameter state and no direct expression socket. (Manufacturer wiki guide inspected).
- [MOD official FAQ — plugin resource limits](https://wiki.mod.audio/wiki/FAQ) — Plugin capacity depends on resources; high-fidelity pitch shifters can reduce capacity. No universal fixed algorithm count or CPU percentage. (Manufacturer indexed FAQ text inspected).
- [MOD shared WebGUI user guide — snapshots](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) — Snapshots hold parameter states within a pedalboard; save containing board after creating/editing snapshots in WebGUI. (Manufacturer guide indexed original text inspected; Duo explicitly linked).
- [MOD OS 1.15 RC2 beta thread](https://forum.mod.audio/t/new-build-mod-os-1-15-rc2-build-3374/13699?page=2) — Build 3374 is a test release. The listed stable rollback for Duo is 1.14.0.3373. (checked 2027-01-01).

<!-- firmware-pitch:MOD Audio::Duo ends -->

<!-- model-images:MOD Audio::Duo begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Original MOD Duo powered-on overhead control-face photograph**

[![Original MOD Duo powered-on overhead control-face photograph](images/mod-audio-duo-top-f793e15c271a.jpg)](images/mod-audio-duo-top-f793e15c271a.jpg)

[Image source](https://mod.audio/mod-duo/). Visually inspected manufacturer scene: both LCDs show active DRONE GAIN/DRONE and BLUR/PREFREAK assignments, with green/red footswitch LEDs, two push knobs and two footswitches. Shot from above with slight perspective and connected audio/power cables, not an orthographic isolated product view. Audio input/output markings are on the side edges; rear connectors are shown separately below. Image does not prove installed OS version, exact screen diagonal, touch or monochrome-only technology.

**Original MOD Duo straight rear-port photograph**

[![Original MOD Duo straight rear-port photograph](images/mod-audio-duo-rear-0c1c38876a5f.jpg)](images/mod-audio-duo-rear-0c1c38876a5f.jpg)

[Image source](https://www.gear4music.com/us/en/Guitar-and-Bass/MOD-Devices-MOD-Duo-Multi-Effects-Pedal/2NP1). Visually inspected original Duo rear: 12V DC 2A center-positive barrel input, RJ45-shaped CONTROL CHAIN socket, USB-A and USB-B, MIDI DIN IN and OUT; all unplugged. Control Chain is not Ethernet networking. Rear does not contain the audio jacks, which are on the side edges; do not infer missing audio I/O from this photograph. No Duo X CV/SPDIF or direct analog EXP socket is shown. A small unlabeled rear hole is visible; its function/button status remains unverified rather than inventing a control.

</details>
<!-- model-images:MOD Audio::Duo ends -->


Admitted **2026-11-01** as an **active partial guitar/bass/voice processor**, not fully verified. Original Duo is distinct from Duo X/Dwarf. LCD technology is known; [manufacturer photography now confirms one separate panel above each knob/footswitch column](#duo--manufacturer-photograph-confirms-two-display-columns). These also serve knob/menu functions, not exclusively switch labels. No ownership, current-stock or complete-library claim. Earlier outside-inventory statements below are preserved historical checkpoints.

<!-- comparison evidence begins -->

| Field | Evidence / qualification |
|---|---|
| Instrument scope | Own product explicitly names guitar, bass and voice with independent processing; normal instrument input, not special-pickup equipment. Voice support does not certify microphone gain, phantom power or every vocal algorithm. [Manufacturer](https://mod.audio/mod-duo/). |
| Built-in / external / toe expression | No built-in treadle in documented panel. **No direct analog EXP port**, explicitly in own guide. MIDI converters/Control Chain adapters are separate hardware; toe support unknown. [Own guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide). |
| Expression / global volume | Requested direct analog path fails. Direct assignment, endpoints and recall N/A for absent port; MIDI/Control Chain global assignment, bypass, headphone, tail and looper coverage unknown. Calibration and saved plugin state do not establish global volume. [Audit](#duo--partial-lcd-discovery). |
| Knobs / footswitches / buttons | **Two push knobs; two footswitches**. [Manufacturer photo](#duo--manufacturer-photograph-confirms-two-display-columns) visually corroborates two knobs/two footswitches and shows no separate front buttons; a complete rear-button census remains unverified. One parameter assignment per footswitch; knobs can cycle several. [Own guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide);[OS1.13 control scope](#duo--footswitch-assignments-and-snapshot-scope). |
| Display | **Two LCDs**, technical page2.7in versus user guide2.8in. [Manufacturer photo](#duo--manufacturer-photograph-confirms-two-display-columns) confirms one physical LCD above each knob/footswitch column; menus use left main/right submenu. Color and touch remain unverified; no diagonal is estimated from the photo. LED colors are separate. [Conflict](#duo--partial-lcd-discovery);[LCD navigation](#duo--os-110-lcd-navigation-and-file-loading-scope). |
| Display / brightness levels | **OS1.13 System→Display Brightness:0%(off),25%,50%,75%,100%**. These are five settings,not luminance measurements,per-screen independence orproof ofcolor/touch technology. [Own Duo settings](https://wiki.mod.audio/wiki/MOD_Duo_Device_Settings),checked2026-11-01. |
| Dimensions / weight | Own product **180W×160D×74.7H mm;1.2kg** versus wiki **160W×186L×75H mm**. Both exceed preferred200W×140D. Revision/measurement basis unknown. [Full source conflict](#duo--manufacturer-product-page-dimensions-and-instrument-scope). |
| Processing / simultaneous limits | Modular LV2/JACK host; plugin-dependent CPU/RAM, no verified fixed block ceiling. Two independent audio channels support split/join/feedback. Optional256-frame buffer trades latency for processing headroom; not guaranteed extra blocks. [Architecture](#duo--processing-architecture-and-resource-limits);[product](https://mod.audio/mod-duo/). |
| Categories / choices | Manufacturer advertises over400 available free plugins spanning effects, amps, instruments and MIDI utilities. This is not a complete current category census, installed inventory or400 simultaneous algorithms. [Own product](https://mod.audio/mod-duo/). |
| Preset memory | Saved pedalboards organized in banks; exact factory/user/total counts unknown. **OS1.13 separates User/Factory pedalboards;factory boards cannot be user-deleted,andbank deletion preserves its boards**. [Memory scope](#duo--listed-stable-firmware-and-factory-content). Snapshots store parameters inside boards; save the containing board after edits. Four I/O/MIDI profiles are not four preset slots;4GB/8GB flash disagreement is not preset capacity. [Settings](#device-settings--os-113-scope);[snapshots](#duo--footswitch-assignments-and-snapshot-scope). |
| Synth / acoustic | MIDI-controlled virtual instruments advertised. This does not establish ordinary-pickup oscillator synthesis, polyphonic tracking or electric-to-acoustic simulation; exact compatible engines remain unverified. [Own product](https://mod.audio/mod-duo/). |
| Audio I/O | Two independent TS1MΩ inputs; two balanced-compatible TRS outputs;6.35mm stereo phones. Technical page later calls all audio connectors TRS, conflicting with its explicit TS input list. Full connector dimensions and mic/phantom tolerance unknown. [Own specs](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs). |
| Audio / input gain | Technical page lists independent **+6,+15,+20dB** preamp stages per input andfine adjustment **±12dB in0.5dB steps**. Do not add these into a guaranteed total range orconvert them toinput headroom,phantom support orglobal expression endpoints. [Own specifications](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs),checked2026-11-01. |
| Headphones / levels | Phones monitor outputs1/2 or direct inputs, with independent volume. Technical phones+12…−33dB; main0…−127dB in0.5dB steps. These are hand-operated controls, not expression endpoints or proven mute coverage. [Guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide);[specs](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs). |
| MIDI / USB / control ports | DIN5 MIDI In/Out; TypeA USB2 host,500mA peripheral-output rating; TypeB USB2 device for network editor/update; Control Chain RJ45 is not Ethernet. Bluetooth uses an adapter. USB audio and USB-powered operation remain unverified. [Own specs](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs);[guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide). |
| MIDI / navigation restriction | **OS1.13:** Pedalboard Nav MIDI Chn listens for Program Change onthe selected channel andloads fromthe current bank;Snapshot Nav works analogously within the current board. The guide says these navigation messages have **no effect while WebGUI is open**. This doesnot disable all MIDI plugin control orprove onboard global volume. [Own settings](https://wiki.mod.audio/wiki/MOD_Duo_Device_Settings),checked2026-11-01. |
| Power | **12VDC centre-positive, supplied2A adapter**,5.5×2.1×10mm plug. Guide also prints12W/1.5A; arithmetic/source discrepancy retained, not measured draw. Adapter input100–240VAC50–60Hz. Battery/USB operation unknown. [Power qualification](#duo--partial-lcd-discovery);[product](https://mod.audio/mod-duo/). |
| IR / loading | **User WAV/FLAC IR through Convolution Loader**, explicitly Duo-applicable;48kHz24bit WAV recommended. Duo maximum less than15s for Duo X/Dwarf, exact limit unknown; generic wiki2048-sample claim remains separately qualified. Multichannel files processed stereo. [Exact plugin evidence](#duo--plugin-specific-ir-import-and-tail-behavior). |
| NAM / capture | Original-Duo native NAM, converted NAM, AIDA-X and capture playback remain unverified. File extension acceptance, upstream A1/A2 claims and build flags do not prove installed hardware compatibility. NAM recipe disables RTNeural; separate AIDA package. [Version/build evidence](#duo--manufacturer-nam-build-configuration-and-provenance). |
| Editor / platforms | Built-in browser WebGUI via USB network; guide names Chrome/Safari/Firefox. Exact host minima/current OS compatibility unknown. Standalone playing after setup; browser editing distinct from updater, USB audio or Bluetooth streaming. [Own guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide). |
| Firmware / scope | **MOD OS 1.14.0.3373 (2026-11-28)** retains the 256-frame buffer setting across reboots. It supersedes 1.14.0.3370 (2026-11-05). See the [stable table](https://wiki.mod.audio/wiki/Releases) and [manufacturer announcement](https://forum.mod.audio/t/release-1-14/13663). Original Duo requires manual upgrade from1.13.5. Earlier1.13.5.3317/October9,2024 and historical support statements below remain dated evidence. Installed version unverified. Developer clock912MHz versus technical1GHz and4GB versus8GB flash conflicts retained. [Resources](#duo--processing-architecture-and-resource-limits);[file handling](#duo--neural-model-file-acceptance-versus-playback-compatibility). |
| Looper / drums / live | Manufacturer advertises loopers, but exact compatible plugin duration, drum engine, retention and transition continuity unknown. With Foot Nav enabled,left previous/right next board; LCDs show adjacent names and LED blinks during loading. Chromatic tuner documented. [Guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide);[navigation](#duo--os-110-lcd-navigation-and-file-loading-scope). |
| Routing / bypass / tails | Physical input1→output1,input2→output2 bypass, enabled powered-off and disabled after board loads; independent channel bypass. Convolution Loader Trails controls its own bypass decay, not global volume/preset spillover. Headphone/loop bypass coverage unknown. [Device settings](#device-settings--os-113-scope);[plugin](#duo--plugin-specific-ir-import-and-tail-behavior). |
| Used IDR | No exact condition-qualified Shopee Indonesia hardware ask established; unknown is not unavailable. |
| New IDR | No exact condition-qualified Shopee Indonesia hardware ask established. No sibling price, currency conversion, discount or stock inferred. |

<!-- comparison evidence ends -->

### Duo — partial LCD discovery

Checked **2026-11-01**; **partial lead outside active models and brand counts**. Original MOD Duo,not Duo X orDwarf. Manufacturer-hosted wiki documentation is evidence below;community forum specifications are not promoted. No ownership assertion.

| Field | Evidence / qualification |
|---|---|
| Display / conflict | [Own technical specification](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs),last edited2025-12-15,lists **two2.7-inch LCDs**. [Own user guide](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide) says **two2.8-inch LCDs**,showing actuator/menu/tuner information. Preserve the disagreement;exact diagonal/color/touch unresolved. One dedicated label display above each footswitch is not yet established by inspected text. No visual inspection. |
| Controls / navigation | User guide explicitly identifies **two push knobs andtwo footswitches**. Separate-button census pending. When bank navigation is enabled,left foot loads previous pedalboard,right loads next. Plugin assignments are another mode. |
| Expression / direct analog | User guide explicitly says **no direct expression-pedal port**. MIDI converters orControlChain adapters are separate hardware;they do not satisfy the requested direct analog path. Global analog-volume assignment/range/recall therefore N/A for that absent path;other controller coverage unverified. |
| Dimensions / footprint | Both pages give **160mm width,186mm length,75mm height**. Retain length axis;either orientation exceeds140mm depth. Mass initially unknown;own product now lists1.2kg withconflictingdimensions;[qualified follow-up](#duo--manufacturer-product-page-dimensions-and-instrument-scope). |
| Audio I/O | Technical page lists two independent **TS,1MΩ inputs**,two balanced-compatibleTRS outputs,and6.35mmTRS headphones. A later generic sentence calls every input/outputTRS;preserve this connector inconsistency rather than override the explicit input list. |
| Headphones / levels | Technical page:phones **+12…−33dB**,outputs **0…−127dB in0.5dB steps**. User guide:phones normally monitoroutputs1/2,withdirect-input monitoring option andindependent volume. These are not expression assignments orverified mute endpoints. |
| USB / MIDI | Technical page:USB2.0 TypeA host,max500mA output;TypeB device;five-pinDIN MIDI in/out. Host-current rating is notunit draw. Guide usesTypeB fornetwork WebGUI/manualupdate,TypeA forUSB-MIDI/Bluetooth adapter;USB audio/power remain unverified. |
| Power / source inconsistency | User guide specifies **12VDC,center-positive,2A supplied adapter**,5.5×2.1×10mm plug. It also says at least **12W,1.5A**;retain both figures without reconciling their arithmetic orinferring measured draw. Peripherals change requirements. Battery/USB operation unknown. |
| Editing / operation | Guide documents built-in browser WebGUI viaUSB network,withChrome/Safari/Firefox examples;Bluetooth requires adapter. Standalone playing after setup doesnot require computer. Exact OS compatibility andcurrent firmware scope pending. |
| Processing / memory / formats | Modular plugin architecture documented;complete category choices,simultaneous DSP limits,factory/user memory,synth/acoustic,IR/nativeNAM/convertedNAM/capture,looper/drums remain unverified. Storage capacity is notpreset capacity. The earlier IR unknown is narrowed bythe [Duo-applicable Convolution Loader](#duo--plugin-specific-ir-import-and-tail-behavior);other format/plugin applicability remains open. |
| Used / new IDR | No exact Shopee hardware offer established by2026-11-01 searches. No exchange rate,used discount orrelated-model price inferred;unknown is notunavailable. |

Technical page also gives24-bit48kHz ADC/DAC;this is notUSB stream-format proof. [Manufacturer-hosted developer page](https://wiki.mod.audio/wiki/Developers) lists4GB flash forDuo,versus8GB ontechnical page;revision basis unresolved. Do notborrow Duo X CV-expression sockets orDwarf features.

### Device settings — OS 1.13 scope

The [Duo device-settings guide](https://wiki.mod.audio/wiki/MOD_Duo_Device_Settings), explicitly for OS 1.13, describes the left LCD as the main menu and the right LCD as its submenu. This establishes menu roles, not a dedicated label above each footswitch.

Four user profiles A–D store input, output and sync/MIDI settings; they are not four pedalboard slots. Saving a pedalboard stores its plugin parameters; reset or reload restores that saved state. Neither feature establishes a global expression-volume assignment. Banks and current-pedalboard settings require disconnection from the computer.

Hardware bypass connects each input directly to its corresponding output, engages while powered off and disengages after the pedalboard loads. Each channel can also be bypassed separately. Headphone, effect-tail and looper coverage through this bypass remains unverified.

### Duo — footswitch assignments and snapshot scope

Checked **2026-11-01** against the manufacturer-hosted [WebGUI guide for OS 1.13](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide), including its explicit **MOD Duo** assignment subsection. Knobs can hold multiple parameter assignments; each footswitch holds only one. This is not evidence of a single switch directly toggling multiple arbitrary plugin parameters. A snapshot-list assignment is a separate documented route to changing several saved settings.

Snapshots store parameter states inside a pedalboard and switch those states without reloading the board. After creating or editing a snapshot, the containing pedalboard must also be saved or the changes are lost. WebGUI snapshot lists cannot be reordered in the documented revision. No numerical snapshot capacity, guaranteed gapless switching, tail/looper continuity or global across-pedalboard assignment is established. Dwarf-specific on-device saving/reordering is not borrowed for Duo.

### Duo — processing architecture and resource limits

Checked **2026-11-01**. The [manufacturer-hosted developer reference](https://wiki.mod.audio/wiki/Developers) describes LV2 plugins hosted through JACK/mod-host, with a dual-core Cortex A7 running at a fixed **912 MHz**. The [own technical page](https://wiki.mod.audio/wiki/MOD_Duo_Technical_Specs) instead lists **dual-core ARM A7 1.0 GHz**, **1 GB RAM and 8 GB flash**; the developer reference separately lists **4 GB flash** as preserved above. Rated-versus-operating clock may explain the numbers, but neither document establishes that reconciliation or a hardware-revision mapping.

The [OS 1.13 WebGUI guide](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) says individual plugins consume different CPU/RAM resources. Its Advanced Audio Server option allows a **256-frame buffer** for heavier processing at increased latency; this is not a guaranteed effect-count increase. No fixed arbitrary-plugin concurrency, complete installed category census or preset capacity is established. Shared file-manager folders for IRs/models alone do not certify a particular Duo-compatible IR/NAM/capture plugin.

### Duo — manufacturer product-page dimensions and instrument scope

Checked **2026-11-01**, [exact original Duo manufacturer page](https://mod.audio/mod-duo/),not Duo X orDwarf. It gives **180W×160D×74.7H mm;1.2kg**,contrasting with the wiki’s **160W×186L×75H mm**. Neither published footprint meets200W×140D;revision/measurement basis remains unresolved. The mass is a manufacturer claim,not a measurement.

The page explicitly names **guitar,bass andvoice simultaneously with independent channels**,and MIDI-controlled virtual instruments. This establishes advertised instrument scope,not a microphone/phantom specification,polyphonic guitar tracking orautomatic electric-to-acoustic conversion. Its routing description explicitly permits **split,join andfeedback paths** across two independent audio channels.

“Over400 free plugins” describes available effects,amps,instruments andMIDI utilities,not installed contents,400 distinct guitar algorithms orsimultaneous capacity. The supplied adapter’s **100–240VAC,50–60Hz** input range is separate from the already-documented12VDC unit supply anddoes not resolve the guide’s current/wattage discrepancy. No local download ordevice operation. LCD placement anddirect-analog-expression failure remain unchanged.

### Duo — plugin-specific IR import and tail behavior

Checked **2026-11-01**, [MOD/DISTRHO Convolution Loader entry](https://pedalboards.mod.audio/plugins/aHR0cHM6Ly9tb2QuYXVkaW8vcGx1Z2lucy9Db252b2x1dGlvbkxvYWRlcg==),listed **v1:2.0-23**. It explicitly names **MOD Duo**:user IR loading is supported,with a lower maximum than the **15seconds for Duo X/Dwarf**;the original Duo’s numerical maximum is not published there. Files may be **WAV orFLAC**,with48kHz/24-bit WAV recommended for loading speed,not stated as the only accepted format. Multichannel files are processed in stereo.

Its **Trails** setting preserves reverb decay on plugin bypass when enabled;disabling it cuts the tail. Dry/Wet each span−60…0dB;High Pass0…500Hz. These are plugin parameters,not a global expression-volume range,whole-device bypass orpreset-change spillover guarantee.

[Wiki File handling](https://wiki.mod.audio/wiki/File_handling),last editedDecember1,2025,also retains a **2048-sample IR-file limit**,while listing larger-reverb IR plugins. Preserve that generic-page versus plugin-specific scope conflict;do not impose2048samples on every loader. Its AIDA/NAM folder listing still does not verify original-Duo model architecture compatibility.

### Duo — OS 1.10 LCD navigation and file-loading scope

[Manufacturer OS1.10 announcement](https://mod.audio/mod-mod-os-update/),shown withApril7,2021/February27,2023 date labels,explicitly includes Duo. It introduces user cabinet-IR loading andaudio/MIDI file players. **Momentary footswitch mode** andlist-parameter LED-color cycling are documented;LED colors do not establish color LCDs.

Duo-specific changes add pedalboard/snapshot names to display headers. Foot-navigation readouts show **previous/next pedalboard names**,withLED blinking until loading finishes. This resolves a practical readout detail,not exact physical LCD-to-foot placement orzero-latency switching. The new LV2 State extension enables plugins to implement persistent data,but does not guarantee every looper saves recordings afterpower-off. No files,plugins orfirmware downloaded;no device operation.

### Duo — neural-model file acceptance versus playback compatibility

Checked **2026-11-01**. [Manufacturer-hosted release history](https://wiki.mod.audio/wiki/Releases),**1.13.2,June28,2023**,adds acceptance of **.aidax/.nam extensions**. This establishes a file-handling change,not supported model architectures,CPU feasibility ornative-versus-converted playback on original Duo.

The [MOD-hosted Neural Amp Modeler plugin entry](https://pedalboards.moddevices.com/plugins/aHR0cDovL2dpdGh1Yi5jb20vbWlrZW9saXBoYW50L25ldXJhbC1hbXAtbW9kZWxlci1sdjI=) lists **v1:2.3-19**,NAM andRTNeural Keras/AIDA-X models. The [upstream developer README](https://github.com/mikeoliphant/neural-amp-modeler-lv2) now describes **NAM A1/A2 plusRTNeural JSON**,atom:Path host support andmatching host/model sample rates;even-multiple oversampling is the stated exception. The README is a current upstream scope,not certification of that listed store build orDuo-specific operation.

MOD’s [AIDA-X page](https://mod.audio/aida-x/) explicitly advertises **Dwarf andcomputers**;its [neural-modeling page](https://mod.audio/neural-modelling/) likewise names **Dwarf** forAIDA-X/NAM. Omission does not prove original Duo incompatibility. **Original-Duo native NAM,converted NAM,AIDA-X andcapture playback remain unverified**;Dwarf marketing,shared resource folders andblank Duo cells in a community CPU table are insufficient. At that checkpoint the manufacturer build-recipe page exposed metadata butnot readable source;the follow-up below resolves source access without claiming a build result. No clone,download,training,plugin installation ordevice operation.

### Duo — manufacturer NAM build configuration and provenance

Checked **2026-11-01** by reading the [manufacturer’s build recipe](https://raw.githubusercontent.com/mod-audio/mod-plugin-builder/master/plugins/package/neural-amp-modeler-lv2/neural-amp-modeler-lv2.mk) remotely;no code executed. It pins the MOD fork to **9574e74a8eddcd54a5c65c5748e3ff226c7c4f55**. This resolves the earlier unreadable-source access gap only.

| Evidence | Build-time scope / qualification |
|---|---|
| NAM versus RTNeural | **BUILD_NAMCORE=ON;BUILD_RTNEURAL=OFF;BUILD_STATIC_RTNEURAL=OFF**. The store’s generic RTNeural/AIDA-X description andupstream JSON support therefore cannot certify those backends in this configured build. AIDA-X has a separate package. |
| Architectures / defaults | **NAM_ENABLE_A2_FAST=ON**,internal static WaveNet/LSTM enabled;**DEFAULT_QUALITY_SCALE=0.49**. These are configuration requests,not a tested model-architecture matrix,measured quality orDuo performance result. |
| Bypass | **SMART_BYPASS_ENABLED=OFF**. Do not infer upstream optional silence-triggered processing bypass for this configuration,orwhole-device relay/volume behavior. |

The [separate manufacturer AIDA-X recipe](https://raw.githubusercontent.com/mod-audio/mod-plugin-builder/master/plugins/package/aidadsp-lv2/aidadsp-lv2.mk) pins **f86e21dcb3b481246f0406c5f003f1a0c7d93d37**,bundle **rt-neural-generic.lv2**,withRTNEURAL_EIGEN enabled. This is distinct from enabling RTNeural in the NAM package. Neither recipe establishes successful original-Duo compilation,store-binary provenance,installed firmware orusable CPU headroom.

The [MOD Live-USB project](https://github.com/mod-audio/mod-live-usb) targets a PC-hosted MOD environment. Its plugin list andmodduo-new naming are not by themselves original-Duo hardware playback proof. Original-Duo native/converted NAM andAIDA-X playback remain unknown. No clone,download,build,workflow use ordevice test.

Next:establish LCD-to-actuator placement fromprimary text orinspectable originalpanel,verify complete profile andexact hardware offers before active admission. No files,software,firmware,plugins ordependencies downloaded;no device operation.

### Duo — listed stable firmware and factory content

Checked **2026-11-01**. The [manufacturer release table](https://wiki.mod.audio/wiki/Releases) lists **1.13.5.3317 for Duo**,under stable1.13 dated **October9,2024**. Duo X/Dwarf have separately named builds;they are not interchangeable packages. The notes describe User/Factory content separation. This establishes a listed original-Duo build,not installed firmware,an update test oruniversal later-plugin compatibility. No archive was fetched.

The [OS1.13 WebGUI guide](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide),which explicitly covers Duo,separates User andFactory pedalboards:users can delete User boards butnot Factory boards. Banks may contain repeated references to the same pedalboard;deleting a bank does **not** delete its boards. These are organization/retention rules,not numerical factory/user/total capacities. Do not transfer G11’s bank-deletion behavior here.

Exact one-display-per-footswitch placement remains unresolved;the browser inventory was empty,andno image inspection is claimed. Direct analog EXP remains absent.

### Duo — unresolved Indonesian bundle-discovery lead

Checked **2026-11-01**. An [OLX Indonesia category snapshot](https://www.olx.co.id/alat-alat-musik_c217/q-stompbox-efek-gitar),indexed aboutfive months earlier,shows **“Efek Gitar Digital MOD Duo + efek stompbox Ibanez TS7”**, **Rp5.500.000**,MustikaJaya,BekasiKota. It displays **11May without a year**;an [AMP category snapshot](https://www.olx.co.id/amp/alat-alat-musik_c217/q-stompbox-efek-gitar) instead says “Hari ini”. These relative dates do not establish freshness. Direct AMP retrieval returned cache miss.

**Unresolved lead only:** no exact item URL/ID,seller,condition,stock,working state,revision,adapter,warranty,shipping/tax ordelivered total was recovered. The title describes a **Duo+TS7 bundle**,not a standalone Duo price;no price is allocated between its components. This non-Shopee category result is excluded from qualified hardware offers andnew/used ranges. Existing no-condition-qualified-Shopee findings remain unchanged. Next useful step is recovery of the exact item;repeated category snapshots alone will not qualify it.

No seller contacted,purchase initiated,download ordevice operation. LCD-to-footswitch placement remains unresolved;this market lead adds no specification evidence.

### Duo — manufacturer photograph confirms two display columns

Checked **2026-11-06** against the [original Duo manufacturer page](https://mod.audio/mod-duo/) and its [front-view banner photograph](https://mod.audio/wp-content/uploads/2023/06/MOD-Duo-Banner-.jpg), actually retrieved and visually inspected at **1920×1012** pixels. Source **87188 bytes**, SHA-256 `f793e15c271aa6bcceaa0721d0168e5ae0cc37470ac0a4a17e7bc9d3b2fc94e1`. The image URL dates its upload path to June2023, not the hardware revision or installed firmware.

The photo shows **two separate LCD panels, one above each knob/footswitch column**, with two knobs and two footswitches. No separate front buttons are visible; this does not establish a complete rear-button census. The panels display DRONE GAIN/DRONE and BLUR/PREFREAK assignments respectively. The [own guide, revision16689, edited2026-03-31](https://wiki.mod.audio/index.php?title=MOD_Duo_User_Guide&oldid=16689) expressly identifies LCD technology and explains their broader actuator/menu/tuner roles. Thus the physical two-column layout is confirmed; neither panel is exclusively a footswitch label.

The technical-page **2.7-inch** versus guide **2.8-inch** conflict remains unresolved. Grayscale-looking photo content does not prove monochrome-only hardware, touch capability, pixel resolution or tracking quality. No Duo X specification is transferred. Direct analog EXP remains explicitly absent, headphones and configurable previous/next pedalboard navigation remain separate features, and both published footprints exceed the preference. Fresh exact Shopee Indonesia Duo queries found no qualified hardware offer; absence of results is not market absence. Active partial status, existing guitar/bass/voice memberships and402-model total are unchanged. No device operation or software/firmware installation.

## Footswitch XF4 — partial controller discovery

Checked **2026-11-01**. Host-dependent Control Chain peripheral, **outside active audio-processor counts** and the confirmed one-LCD-per-switch shortlist. Separate from the Duo processor.

| Field | Evidence / qualification |
|---|---|
| Display / physical census | Independent [Sound On Sound Duo X review](https://www.soundonsound.com/reviews/mod-devices-mod-duo-x) describes **four footswitches and two LCD screens** on the expansion controller. This is secondary evidence for shared displays,not four dedicated LCDs;manufacturer exact screen-to-switch placement,diagonal,color/touch andcomplete control census remain unverified. |
| Host / connection / power | [Manufacturer Control Chain documentation](https://wiki.mod.audio/wiki/Control_Chain) describes automatic actuator discovery,host-supplied power via a regular Ethernet patch cable,and Main/Next connectors for chaining. This is Control Chain,not a network Ethernet connection orproof of standalone MIDI/audio processing. Electrical ratings remain unknown. |
| Firmware / display feedback | [Manufacturer controller release table](https://wiki.mod.audio/wiki/Control_Chain_Releases) lists **0.4.1,March16,2021**,fixing WebGUI addressing-value changes;0.4.0,November26,2020 adds feedback,coloured lists,momentary toggle andtap-tempo. Firmware version is shown onthe right display at boot. Listed releases do not establish installed firmware orcurrent production. |
| Mapping limit | The [manufacturer FAQ](https://wiki.mod.audio/wiki/FAQ) says control pagination is not yet supported onMOD Footswitch. Do not transfer Duo X/Dwarf pagination tothis peripheral. Revision applicability afterthe page remains untested. |
| Hardware offers / remaining profile | No exact Shopee Indonesia hardware item recovered byXF4/MOD Footswitch searches. Used/new IDR,seller/item,stock,bundle,warranty,dimensions,mass,connector inventory andanalog expression support remain unknown. No accessory price orforeign-currency conversion adopted. |

Original product URLs were inaccessible through the reader;secondary display counts remain qualified. No firmware,software orfiles downloaded,no update ordevice operation. Confirmed individual-LCD audio processors retain first priority;this controller doesnot satisfy the direct analog global-volume requirement byitself.
