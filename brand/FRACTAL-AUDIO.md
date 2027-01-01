# Fractal Audio — multi-effects

[Repository](../README.md) · [Guitar comparison](../all-guitar.md) · [Bass comparison](../all-bass.md)

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [AM4](#am4)
- [Axe-Fx III Mark II Turbo — partial no-treadle discovery](#axe-fx-iii-mark-ii-turbo--partial-no-treadle-discovery)
- [FC-6 Mark II and FC-12 Mark II — controllers](#fc-6-mark-ii-and-fc-12-mark-ii--controllers)
- [FC-6 original — controller](#fc-6-original--controller)
- [FC-12 original — controller](#fc-12-original--controller)
- [FM3 MKII Turbo](#fm3-mkii-turbo)
- [FM3 original](#fm3-original)
- [FM9 MKII Turbo](#fm9-mkii-turbo)
- [FM9 original](#fm9-original)
- [FM9 Turbo](#fm9-turbo)
- [VP4](#vp4)
<!-- brand-index ends -->

## AM4

<!-- firmware-pitch:Fractal Audio::AM4 begins -->
### Firmware and pitch audit — Fractal Audio AM4

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2025-11-24 (manufacturer availability). Manufacturer release notice explicitly gives availability November 24, 2025; regional shipment timing may differ. [launch 1](https://www.fractalaudio.com/downloads/manuals/AM4/251124-Fractal-Audio-Systems-Announces-the-AM4.pdf) |
| Firmware / latest verification | 3.00 — Latest verified. Firmware 3.00 requires the separate DynaCabs 1.11 download. It adds a Pitch block with Virtual Capo 2.0 and a NAM Player for A2 captures. AM4-Edit 1.01.01 is the desktop editor. Installed version unknown. [firmware 1](https://www.fractalaudio.com/am4-downloads/) [firmware 2](https://www.youtube.com/watch?v=s5c44bA1T7I) |
| Firmware / release date | 2026-12-10 (day precision) |
| Firmware / release-to-update duration | 1.04 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. AM4 firmware 3.00 adds the Pitch block with Virtual Capo 2.0. Fractal describes Virtual Capo as polyphonic in its November guide, which predates AM4 support and lists zero AM4 Pitch blocks. Exact 2.0 chord handling and range remain unverified on AM4. The two shifted Reverb voices are separate. [pitch 1](https://www.fractalaudio.com/am4/) [pitch 2](https://www.youtube.com/watch?v=s5c44bA1T7I) [pitch 3](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf) [pitch 4](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 104 presets with four scenes each and four channels per block. Switching between specific transpositions has not been tested. |
| Pitch / DSP resources | Four processing slots. The earlier manual describes an approximate 85% dynamic ceiling, recommends about 80% before playing and counts bypassed blocks. Incremental Pitch load on 3.00 unknown. |
| Pitch / qualifications | No measured latency, chord quality, CPU cost or switching test. The older Reverb evidence and slot list are retained for their original revision. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware and Pitch checked 2027-01-01. The AM4-specific 3.00 release supersedes the November block list for Pitch availability.

Earlier firmware evidence as of 2026-11-21 · Current exact-model downloads page lists device firmware 2.02 dated September 2, 2026. DynaCabs 1.09 and AM4-Edit versions are separate products, not device firmware. Installed version untested.

Sources checked:

- [AM4 firmware downloads](https://www.fractalaudio.com/am4-downloads/) — Firmware 3.00 dated December 10, 2026 requires DynaCabs 1.11. (checked 2027-01-01).
- [Fractal Audio AM4 firmware 3.00 demonstration](https://www.youtube.com/watch?v=s5c44bA1T7I) — Release-specific demonstration of the added Pitch and NAM Player blocks. (checked 2027-01-01).
- [Fractal Audio AM4 release announcement, November 24, 2025](https://www.fractalaudio.com/downloads/manuals/AM4/251124-Fractal-Audio-Systems-Announces-the-AM4.pdf) — Exact AM4 release and availability date; 104 presets with four scenes. (Manufacturer original PDF read).
- [AM4 downloads](https://www.fractalaudio.com/am4-downloads/) — Firmware 2.02 dated September 2, 2026; DynaCabs version separate. (Manufacturer current page read).
- [AM4 Owner’s Manual v1.0.2, December 16, 2025](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf) — Four-block architecture, writable presets/scenes/channels; dynamic CPU ceiling, bypass and reverb resource qualifications. (Manufacturer original PDF text read).
- [Fractal Audio Blocks Guide, November 2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — AM4: zero Pitch blocks, one Reverb block. Reverb includes two shifted voices; FM3-specific exclusion does not name AM4. No polyphony guarantee or incremental CPU percentage. (Manufacturer original PDF text read, pp3 and93–96).
- [AM4 processing and memory](https://www.fractalaudio.com/am4/) — Pitch includes Virtual Capo 2.0. Up to two NAM A2 players per preset and 128 capture slots. Four blocks, channels and scenes, 104 presets. TONE3000 integration in AM4-Edit. (checked 2027-01-01).
- [AM4-Edit downloads](https://www.fractalaudio.com/am4-edit/) — Version 1.01.01 for Mac and Windows dated December 10, 2026. (checked 2027-01-01).

<!-- firmware-pitch:Fractal Audio::AM4 ends -->

<!-- model-images:Fractal Audio::AM4 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**AM4 — powered-on top view**

[![AM4 — powered-on top view](images/fractal-audio-am4-top-3fb4c0bc0c40.png)](images/fractal-audio-am4-top-3fb4c0bc0c40.png)

[Image source](https://shop.fractalaudio.com/products/am4-amp-modeler). Official manufacturer product photograph. Straight top view shows the illuminated color display, four lit switch indicators, LEVEL, SELECT, A–D controls and six navigation buttons. The displayed CPU figure is an illustrative preset reading, not a measured pitch-shifter resource cost.

**AM4 — rear connections**

[![AM4 — rear connections](images/fractal-audio-am4-rear-0cea1c69c7d9.png)](images/fractal-audio-am4-rear-0cea1c69c7d9.png)

[Image source](https://www.musicbliss.com.my/products/ractal-audio-am4-compact-amp-modeler-multi-fx). Retailer-hosted promotional rear photograph. Readable labels show instrument input, stereo TRS insert send/return (tip left/ring right), balanced TRS L/Mono and R outputs, phones, two pedal inputs, S/PDIF in/out, USB-C, MIDI in/out and 9V DC 1.5A power. The image does not establish USB channel counts or MIDI electrical pinout.

</details>
<!-- model-images:Fractal Audio::AM4 ends -->


Admitted 2026-10-28 as an **active partial guitar/bass model**, not fully verified. The complete earlier discovery record follows unchanged apart from heading depth; its outside-inventory status is historical. Admission does not certify stock, ownership or unresolved specifications.

<!-- comparison evidence begins -->
| Field | Evidence / qualification |
|---|---|
| Built-in / external expression | No built-in treadle in panel inventory. Two shared pedal/switch TRS inputs; linear10–100kΩ maximum, TRS-to-TRS. Global Input Volume, Output Volume and Amp Block Out Volume accept PEDAL1/2 without per-preset volume blocks. External toe capability and actual M-VAVE wiring unknown. |
| Expression placement / range / recall | Amp-output target preserves amp gain and following tails. Other target output coverage, independent endpoints and analog recall remain unknown; MIDI Initial Value explicitly excludes local pedals. Calibration0–100 is not range assignment. |
| Controls | **4 footswitches /6 buttons**. Rotary conflict: specification5, panel prose LEVEL +SELECT +A–D derives6. Physical verification pending. |
| Dimensions / mass | Specification **254 W×160.3 D×66 H mm,1.56kg**; drawing text1.63kg and height references including75.5mm. Reference points unresolved. Width/depth exceed preferred200×140mm. |
| Display | **480×272 shared color LCD**; own v1.0.2 pp7–8,58 inventories one main display/four switches,with switch LEDs separate. Individual footswitch LCDs are not documented in that complete panel inventory. **p56:LCD contrast0–100%;switch LED on/off brightness independently1–100%**. Published diagonal/touch unknown. Checked2026-10-31,text only. [Own manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf) |
| Simultaneous processing | Integrated **Amp+Cab plus three additional effect slots**, with preset gate/EQ/levels separate. Dynamic85%CPU limit may force bypass; not every combination guaranteed. |
| Categories / choices | Manual1.0.2: AMP245+ versus product240+; 45+DynaCabs. Other category types: Chorus18, Compressor20+, Delay28, Drive70+, Enhancer3, Filter18, Flanger32, Gate4, GEQ18, PEQ1, Phaser17, Reverb79, Rotary1, Tremolo7, Volume2, Wah9. Drive permits2 instances, other listed categories1; total slots/CPU still constrain. Not a certified firmware2.02 census. |
| Preset / user memory | **104 writable locations**,26banks×4; supplied factory tones occupy these slots. v1.0.2 pp64–66 names **88 presets,A1–V4**; W1–Z4 are unlisted, not individually confirmed blank. No extra protected factory bank. |
| Synth / acoustic | Guitar/bass processing documented. Firmware 3.00 adds Pitch with Virtual Capo 2.0. Dedicated synth, acoustic simulator and looper remain unverified. U3 pitch-follow modulation and U4 delay/LFO recipe do not prove pitch shifting or looping. User cabinet IRs are not proof of arbitrary synthesis or capture loading. |
| Audio I/O / headphones | One unbalanced quarter-inch instrument input; two balancedTRS main outputs; stereoTRS insert send/return tipL/ringR; dedicated3.5mm stereo phones,35Ω output impedance and recommended headphone impedance<600Ω. RCAcoax S/PDIF in/out,48kHzPCM. Headphone power unknown. |
| Control / USB ports | Two quarter-inch TRS pedal inputs; USB TypeC audio/MIDI. Separate3.5mmTRS TypeA MIDIin/out, configurable merge rather than dedicatedThru, from own specifications. |
| USB audio / conflict | Product and **ownv1.0.2 USB chapter,p15 explicitly say4×4**;same manual specification,p58 says4total,2in/2out. Internal contradiction remains;actual enumeration untested. Chapter distinguishes processed stereo recording **excluding analog insert**,DI capture,computer playback andcomputer audio throughprocessing. No exact channel-pair map inferred fromflattened diagram. USB2.0,48kHz;not USB-power proof. [Manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf),checked2026-11-03. |
| Power | **9VDC1.5A,2.1mm center-negative; internal batteryNone**. USB-powered operation unknown. |
| IR / NAM / capture | **256 user cabinet slots**,Standard/UltraRes; cab section mixes up to2 DynaCabs or userIRs, with extraCPU cost. Exact file/length limits unknown. [Firmware 3.00 supports NAM A2](https://www.fractalaudio.com/am4/) with 128 capture slots and up to two NAM blocks per preset. Other NAM formats and onboard capture creation remain unverified. |
| Editor / platforms | **AM4-Edit 1.01.01 (2026-12-10)** with TONE3000 integration, macOS10.13+,Windows11+64-bit mainpackage plus requiredUSBdriver. Separate32-bit link is not equivalent support certification. Full editor/librarian; embeddedFractal-Bot for updates/backups. Mobile/Linux unknown. |
| Editor / driver host scope | [Own manufacturer download page](https://www.fractalaudio.com/am4-downloads/),checked2026-11-03: required Windows USB driver specifies **Windows11+,x86/x64/ARM**,shared withVP4;older systems unsupported. This is AM4-named driver evidence,not transferred VP4 hardware orARM editor certification. Ownmanualp15 separately lists macOS10.13+,Intel/AppleSilicon,noMacdriver;Windows11 64-bit requiresdriver. No installation orUSB enumeration. |
| Firmware / scenes | Firmware **3.00 (2026-12-10)** requires DynaCabs 1.11. Manual1.0.2 dated2025-12-16. **4scenes/preset,4channels/block**; channels change subtype/settings, not category, and Amp channels include cab. Modifiers span channels. Installed versions unknown. |
| Routing / output coverage | Split Mode: summedmono outputs,Left withcab/Right without; phones inherit uncabbedRight. Cab moved tochainend. Amp-type changes generally reset cab and load matching model; linking can be disabled or retained for achange. These are routing/cab-persistence facts, not universal EXP coverage of bypass/phones/loops. |
| Onboard preset navigation | SceneMode hold1 previous/hold4 next; PresetMode taps choose bank slots, holds1/4 changebanks. Custom globalholds separately configurable; assigninghold delays tap untilrelease. |
| Used IDR | **Unknown**; no qualified exactShopee processor offer established. Seller/item,condition,stock,bundle,warranty,region,voucher and delivered price unknown. |
| New IDR | **Unknown**; exact hardware offer unestablished. GearDivision’s cachedRp198,000 “Cover fractalAM4” is an accessory and excluded. Search non-results do not establish market absence. |
| Expression / switch wiring | v1.0.2 pp10–11: one pedal or switch per jack; dual switch requires both jacks via insert cable. Actual M-VAVE/toe wiring remains unverified. |
| I/O / input-pad recall | v1.0.2 p12: compensated pad **0/6/12/18dB**, default12dB. Automatic clipping-driven increase clears on reboot; manual value returns. Not expression-position recall. |
<!-- comparison evidence ends -->

### AM4 — partial discovery lead, outside active inventory


Checked2026-10-28. [Manufacturer product page](https://www.fractalaudio.com/am4/) identifies guitar/bass instrument input, amp/cab modeling and multi-effects, two expression/switch ports, headphone practice and4×4USB audio. It advertises104presets,240+amps and45+guitar/bassDynaCabs; these are not simultaneous-effect counts. Exact Shopee Indonesia processor hardware offer remains unestablished, so this lead is not added to active counts or instrument comparisons.

[Original manufacturer manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf) currently reads **v1.0.2,2025-12-16**, superseding search metadata1.0.1. Printedpp10,31,54,58:

- **Global analog volume documented:** SETUP→MIDI/Remote→Input Volume, Output Volume or Amp Block Out Volume→PEDAL1/2; no preset Volume block needed. Amp-block target preserves amp gain/tone and sits before following time effects.
- TwoTRS pedal inputs,10–100kΩ maximum; dedicated3.5mm stereo phones. No treadle in the manual panel inventory. Actual M-VAVE wiring remains unverified.
- Scene mode: hold1 for previous preset, hold4 for next. Preset mode instead selects four slots and holds change banks.
- **254W×160.3Dmm exceeds preference.** Endpoint adjustment, held-position recall and pedal coverage of bypass/phones/tails/recorded loops remain unverified.

[Shopee Gear Division storefront](https://shopee.co.id/geardivision) indexes **Cover fractal AM4,Rp198,000**,checked2026-10-28,three-week cache. This buys an accessory,not the processor; excluded from hardware pricing. No used/new hardware price,live stock,bundle orwarranty verified. No local downloads orhardware test. Next: exact processor item,complete required-field profile andoutput-path coverage.

### AM4 — analog calibration, global holds and tail boundary

Follow-up2026-10-28, same [v1.0.2 manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf),pp10,51–54,69:

| Field | Verified qualification |
|---|---|
| Expression electrical requirements | **Linear taper,10–100kΩ maximum,TRS-to-TRS**. Calibration meter should span0–100;this is not independently adjustable volume minimum/maximum. Wiper pinout andactual M-VAVE compatibility remain unverified. |
| Recall | **External Controller Initial Value applies only to MIDI CC assignments**,explicitly excluding local pedals/switches. It cannot establish analog held-position recall. |
| Onboard preset navigation | Custom Press & Hold permits global **Preset+1/−1** assignments across all modes. Hold timeout0.25–2seconds,default0.50;assigning hold delays tap action until release. This supplements the default Scene-mode mapping above. |
| Volume position / tails | The Levels Overview explicitly says the amp-volume target preserves gain andallows tails to ring. This is target-specific,not proof that Output Volume preserves tails orcontrols headphones/bypass/recorded loops. |

Signal-flow screenshot returned no inspectable image;no diagram-derived output coverage claimed. Repeated exact Shopee searches still found the cover accessory andunrelated computers,not processor hardware. Lead remains outside active inventory;no stock/price orhardware compatibility conclusion added.

### AM4 — exact electrical specifications and internal conflicts

Checked 2026-10-28 in [own v1.0.2 manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf), printed pp8,58–59,68. Original text, no image inspection.

| Field | Model-specific evidence / qualification |
|---|---|
| Power | **9VDC1.5A,2.1mm center-negative;internal batteryNone**. USB-powered operation unknown; VP4’s1.3A is not transferred. |
| Controls / display conflict | Specification: **5 knobs,4 footswitches,6 buttons**; panel prose names LEVEL,SELECT,A–D,which derives6 rotary controls. Preserve5-versus6 pending physical verification. LCD480×272,color;diagonal/touch unknown. |
| Dimensions / mass conflict | Specification254W×160.3D×66Hmm,**1.56kg**; drawing text **1.63kg** andmultiple height references including75.5mm. Reference points not visually established; no selected universal mass/height. Footprint still exceeds preference. |
| Audio I/O | Mono unbalanced input;two **balancedTRS main outputs**. StereoTRS insert send/return uses tipL/ringR,not balancedmono. Dedicated3.5mm stereo phones:35Ω output impedance,recommended headphone impedance<600Ω;not output power. RCAcoaxS/PDIFin/out48kHz. |
| USB conflict | Product advertises4×4; manual specification says4total(2in/2out). Keep model-specific conflict open; no driver enumeration. |
| CPU / user IR | Appendix specifies85%CPU ceiling,dynamic underplay;excess forcesbypass. **256usercabs**,Standard/UltraRes;not borrowed VP4 IRPlayer architecture. |

[Earlier downloads](https://www.fractalaudio.com/am4-downloads/) listed 2.02,2026-09-02,andDynaCabs1.09 separately;not installed-version evidence. Partial lead stays outside active inventory;exactShopee processor,fullprofile andvolume coverage pending. No local download ordevice test.

### AM4 — integrated amp/cab architecture and block census

Checked 2026-10-28 in [own v1.0.2 manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf), printed pp26,28–29,31. Revision-qualified table, not firmware2.02 certification.

**Integrated Amp+Cab plus three additional effect slots**, with preset gate/EQ/levels separately documented. AMP table advertises245+types, many with subtypes, versus earlier product240+; retain publication difference, not an exact installed census.

| Other category | Published types | Maximum instances |
|---|---:|---:|
| Chorus | 18 | 1 |
| Compressor | 20+ | 1 |
| Delay | 28 | 1 |
| Drive | 70+ | 2 |
| Enhancer | 3 | 1 |
| Filter | 18 | 1 |
| Flanger | 32 | 1 |
| Gate/Expander | 4 | 1 |
| Graphic EQ | 18 | 1 |
| Parametric EQ | 1 | 1 |
| Phaser | 17 | 1 |
| Reverb | 79 | 1 |
| Rotary | 1 | 1 |
| Tremolo | 7 | 1 |
| Volume | 2 | 1 |
| Wahwah | 9 | 1 |

Category maxima remain subject to total slots andCPU. No synth/pitch/looper capability inferred from another Fractal model.

Cab section mixes **two DynaCabs or user IRs**, with blend/pan; each amp channel has independent cab settings. Using two consumes more CPU; mute one orshorten IRLength toreduce load. Exact supported length/file limits remain unknown. User cab installation uses AM4-Edit Cab Manager orFractal-Bot. Amp-type changes usually reset cab settings andselect a matched DynaCab;same-amp variants are excepted. Global linking may be disabled;ENTER+SELECT retains cab settings for achange (editorSHIFT equivalent). This is cab persistence, not expression-volume recall.

Partial lead remains outside active counts. ExactShopee hardware,remaining profile fields andglobal-volume output coverage stay open. No local download ordevice test.

### AM4 — writable presets, scene scope, headphones and editor

Checked 2026-10-28 against [own v1.0.2 manual](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf), printed pp20,31,38,64. **104 slots =26banks×4; all writable**, including factory tones. Several are intentionally empty; exact initial-filled/blank split remains unverified, not104 protected factory presets plus user memory.

**Four scenes per preset;four channels per block.** Channels change subtype/parameters, not category; Amp channels include both amp/cab settings. Scene changes must be saved with the preset; modifiers apply across channels. These variations do not multiply simultaneous slots orstorage locations.

**Split Mode** sums both outputs to mono, with cab simulation onLeft butnotRight, andmoves the cab stage tochainend. Headphones inherit that split,including uncabbedRight. This documents headphone signal content, not globalEXP attenuation ofphones,bypass orloops. Specialtemplate exceptions remain.

[Earlier AM4-Edit listing](https://www.fractalaudio.com/am4-edit) showed **1.00.09,2026-09-08**: macOS10.13+; mainWindows package11+64-bit andrequiredUSBdriver. It also links a32-bit version without equivalent support certification. Full editor/librarian handles presets/usercabs,BlockLibrary,ChannelCopy andSceneSwap;Fractal-Bot updater/backup isembedded. Linux/mobile support unverified; no VP4minimum copied.

Partial lead remains outside activecounts;exactShopee hardware,import-format limits,source conflicts andvolume coverage remain. No download,installation ordevice test.

### AM4 — named factory-preset census and recipe boundaries

Checked **2026-11-03**, [manufacturer manual v1.0.2,2025-12-16,printed pp64–66](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf): **22 banks A–V ×4 =88 named presets** within104 writable locations. **W1–Z4:16 unlisted**, not individually certified blank; the introduction only says several empty locations. This narrows the older fill-count uncertainty without claiming current installed contents.

**U3 Pitch Follow Magic LT** modulates effect mix and other parameters by played pitch; **U4 Tape Loops LT** combines analog delay and digital LFO. These recipes do not establish a pitch-shifter or recorded-loop engine. No software or device test.

### AM4 — switch-jack allocation and automatic pad recall

Checked **2026-11-03** in [manufacturer manual v1.0.2,2025-12-16,printed pp10–12](https://www.fractalaudio.com/downloads/manuals/AM4/AM4-Owners-Manual.pdf). A dual switch uses both pedal jacks through an insert cable; it is not two switches on one processor socket. Switch mode follows hardware or converts momentary action into virtual toggle. Actual M-VAVE and toe wiring remain unverified.

Input Pad choices are **0/6/12/18dB**, default12dB, with level compensation. Persistent clipping can increase the pad automatically; reboot restores the last manual value. Turning the pad control one step clears Auto to retain the selected setting. This is input-headroom management, not volume attenuation or analog-pedal recall. Current firmware behavior is untested.

## Axe-Fx III Mark II Turbo — partial no-treadle discovery

Checked **2026-11-03**. Exact manufacturer [Turbo store page][AX3-P] and [Mark II/Turbo product page][AX3-H] establish identity; not the original, standard Mark II, FM9 or an FC controller. **Partial lead outside active counts; ownership not inferred.** The [July2022 manual][AX3-M] explicitly covers Original/Mark II/Standard/TURBO, firmware20.x; current behavior is not assumed from that revision.

| Field | Evidence / remaining limit |
|---|---|
| Instrument / chassis | Manufacturer names guitar/bass; 3U rack, no built-in treadle. [AX3-P] |
| Display / navigation | Shared **800×480 color LCD**, Mark II IPS; diagonal/touch unknown. No onboard footswitches in manual panel inventory; optional FC-6/FC-12 supplies foot control and its own displays. Rack preset selection uses VALUE. [AX3-H];[manual pp15–16][AX3-M] |
| Controls | **10 rotaries /0 feet /12 buttons**, power separate; six encoder pushes counted once. Text/specification inventory, visual check pending. [manual p114][AX3-M] |
| Expression | Two local TRS inputs; **10–100kΩ linear**. Manualp12 describes tip supply/ring return/sleeve ground; calibrate CONTINUOUS mode. A TS single switch can instead use each socket; separate toe input unestablished. [AX3-M] |
| Global volume | **p13:** MIDI/Remote→Other assigns local PEDAL1/2 directly to selected **Input1–4 or Output1–4 Volume**, without a per-preset Volume block. Input affects drive/gating; output scales tails. Not automatic control of all destinations. [AX3-M] |
| Coverage / endpoints | Held-position recall, numeric global-volume range, bypass, USB and recorded-loop coverage unverified. Dedicated¼-inch phones monitor Output1; pedal attenuation there remains a routing inference, not a hardware test. [manual pp13,16][AX3-M] |
| Body / mass | **482.6W×292.87D×131.1H mm**, including handles/rear jacks; **6.87kg**. Fails preferred200W×140Dmm. [AX3-H] |
| Memory / processing | **1,024 presets,8 scenes,4 channels in most blocks**; factory filling unknown. Turbo clock25% above standard; not25% more effect slots. Named-choice census and measured concurrency remain open; reference block ceilings below. [store][AX3-P], [product][AX3-H] |
| Power | Manualp114: **90–264VAC,47–63Hz,<40W**. CR2032 is a backup battery, not established portable operating power; USB bus power unverified. [AX3-M] |
| Editor / capture distinctions | Manufacturer lists **Axe-Edit III Mac/PC**,8×8 USB audio/MIDI, Tone Match and onboard cabinet IR capture. Versioned editor minima and creative distinctions are qualified below. Revision-qualified IR storage/import and NAM integration findings follow; arbitrary WAV conversion and final NAM firmware/import scope remain unresolved. Cabinet capture is not arbitrary amp capture. [AX3-P] |

### Separate IDR hardware offers

| Offer | Ask / observed status | Qualification |
|---|---|---|
| [Hurtrock Music Store Bandung,11170212/27650728444][AX3-O1] | **Rp52.048.000,Habis** | Exact Mark II Turbo title. Search three-week snapshot; direct page three-day snapshot, both sold out. Kota Bandung; condition, working state, selected bundle, warranty and delivered total unknown. November3 delivery banner does not override Habis. |
| [NID Media,8417449/43261004551][AX3-O2] | **Rp61.000.000,25-day preorder** | Five-month cached search/direct page; stale June29 estimate. Kota Sukabumi; condition, dispatch/import region, selected bundle, warranty and delivered total unknown. Not ready stock or a condition-qualified new/used range. |

No late-delivery compensation deducted; no completed-sale inference. The Rp11.999 Pianeta Zero result is downloadable presets, not processor hardware. No local download, installation or device operation.

Next: current exact-revision support, full I/O and effect census, factory allocation, editor requirements, global-volume coverage/endpoints, visual controls and condition/stock-qualified offers. Preserve independent LCD-first and GP-200JR→Prime→GE300 queues.

### Axe-Fx III Mark II Turbo — connectors and volume-command boundaries

Checked **2026-11-03**, [manufacturer July2022 firmware20.x manual][AX3-M], printedpp16–20,75,79–81; explicitly Turbo-covered, not current-firmware certification.

| Field | Documented scope |
|---|---|
| Inputs | Front/rear mono¼-inch Instrument; front overrides rear. Input2 stereo XLR/TRS line combo; Inputs3/4 stereo TRS line. |
| Outputs | Out1 stereo XLR plus Humbuster¼-inch; Out2 stereo XLR; Out3/4 stereo Humbuster¼-inch. Dedicated¼-inch phones monitor Out1. |
| Digital / control | S/PDIF andAES/EBU I/O: only one pair active,48kHz. MIDI IN/OUT/THRU; two EXP; USB; grounded AC. FASLINK II powers/communicates with FC, not MFC-101 FASLINK. |
| USB / mute boundary | **8×8,24bit/48kHz**. Output1/2 Mode MUTE can suppress grid audio while USB playback remains audible; this does not prove global-pedal USB coverage. |
| Volume / command distinction | Continuous global volumes target corresponding Input/Output blocks. Separate increment/decrement commands change preset MAIN by1dB and **save the preset,including other unsaved edits**. They are not continuous pedal-volume assignments. |
| Recall / remaining limit | External-controller Initial Value applies to MIDI CC assignments, **not local/FC pedals**; analog startup/recall andglobal endpoints remain unresolved. |

Partial,outside active counts. No device operation ordownload. Remaining: current support,creative census,factory fill,editor minima,full volume coverage andqualified stock.

### Axe-Fx III Mark II Turbo — creative processing and support versions

Checked **2026-11-03**. [July2022 firmware20.x manual][AX3-M], p38, explicitly covers Turbo and describes a three-voice monophonic Synth. [November2026 Blocks Guide][AX3-B], pp3,76–81,102,108, explicitly includes Axe-Fx III. Guide revision does not establish introduction firmware or installed behavior.

| Capability | Algorithm / practical distinction |
|---|---|
| Synth | **Three-oscillator monophonic Synth**: single-note tracking, not three-note polyphony. OFF/ENV ONLY/PITCH+ENV/QUANTIZE distinguish manual generation, envelope and pitch tracking. November guide gives **two Synth instances**, CPU permitting. |
| Pitch | **Two Pitch blocks;16 reference types**. Dual/Quad Chromatic and Virtual Capo support polyphonic shifting; Dual/Quad Diatonic are monophonic intelligent harmony. Arpeggiator sequences pitch through16 steps; voice/channel counts do not establish chord tracking. |
| Instrument simulation | Electric-to-acoustic simulation remains unverified. Synth tones, acoustic-body IRs and Tone Match are different processes; none alone establishes a dedicated acoustic simulator. |
| Special | **Vocoder** uses a separate analysis/modulator source and grid-input carrier; its Freeze holds envelope/formant state, not a general audio loop. Resonator comb filtering and Ring Mod are separate from Synth. |

[Current manufacturer downloads][AX3-S] lists **firmware32.06,2026-06-25,all Axe-Fx III versions**, separately from **USB firmware1.19,2026-09-09** (digital routing/level fix for newer units). Windows USB **driver6.16,2026-06-10** requires **Windows10+ x86/x64/ARM**; Windows7/8 use5.12. Mac needs no USB driver. These are driver/firmware statements, not Axe-Edit minima; no package downloaded or run.

The November guide also documents an Axe-Fx III NAM Player sharing Amp processing. Its minimum firmware/import/architecture scope has not been reconciled with the retrieved32.06 listing; no unrestricted native-NAM claim is made. Partial lead stays outside active counts and the35-record catalogue index. Current tracking quality,latency,complete category census andsoftware/market gaps remain open.

[AX3-B]: https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf
[AX3-S]: https://www.fractalaudio.com/axe-fx-iii-downloads/

### Axe-Fx III Mark II Turbo — reference block allowances and editor minima

Checked **2026-11-03**, [November2026 Blocks Guide p3][AX3-B], exact **III** column. All43 nonzero reference rows grouped by instance ceiling; manufacturer block codes retained:

| Ceiling per class | Block codes | Number of classes |
|---|---|---|
| 1 | LPR, RNG, RTA, MIDI, TMA, VOC | 6 |
| 2 | AMP, CAB, CHO, XVR, DND, ENH, FLG, FRM, IRP, MGT, MTD, MBC, MUX, NAM, PHA, PIT, PLX, RES, RTN, REV, ROT, SND, SYN, TTD, TRM, WAH | 26 |
| 4 | CMP, DLY, DRV, FIL, GTE, GEQ, MIX, OUT, PEQ, VOL | 10 |
| 5 | IN | 1 |

The ceilings sum arithmetically to **103**, including routing/control. This is **not103 simultaneously usable effects**: CPU/grid limits apply, and **Amp/NAM share processing**. NAM minimum firmware remains unresolved. IN5 includes USB, not five analog sockets. Published type totals are not a complete named-algorithm recount or installed-content certification.

[Manufacturer Axe-Edit III page][AX3-E] lists **1.15.03,2026-10-30**, **OS X10.13+** and **Windows10+ (64-bit only)**. Windows7 may work but is not officially supported. The same page separately links a32-bit1.15.03 build: retain that availability without treating it as universal32-bit support. These editor requirements differ from USB driver6.16’s architecture/OS scope. Mac processor architecture and Linux/mobile editor support remain unverified; no installer retrieved or run.

Partial,outside active counts. Continue factory fill,named-choice audit,NAM version mapping,volume coverage,visual controls andqualified stock; independent queues preserved.

### Axe-Fx III Mark II Turbo — versioned NAM integration and capture boundaries

Checked **2026-11-03**. This follow-up narrows the earlier unresolved firmware mapping; it does not establish installed firmware or a final-release download.

[TONE3000’s own partnership announcement,2026-10-30][AX3-T] specifies **firmware33.0+ / Axe-Edit III1.15.03+** for its account-based editor integration. It describes **A2 playback, two Full-mode NAM blocks, four selectable channels each and256 stored captures**; eight selections are not eight simultaneous captures. With an Amp block, the second NAM becomes Lite on **non-Turbo** hardware. These are announced limits, not measured CPU capacity. Do not transfer original/MarkI’s128-slot limit or User Cab Bank2 replacement warning to MarkII Turbo. The proposed editor capture utility is **forthcoming**, not established onboard capture.

The [manufacturer download page][AX3-S] retrieved today still lists32.06; the announcement itself calls33 upcoming. Manufacturer forum access returned403. Final33.00/33.01 release status, earlier-NAM compatibility and import conversion remain unresolved; no firmware/archive downloaded.

[November2026 manufacturer Blocks Guide pp69–70][AX3-B]: NAM playback is **mono**, with LEFT/RIGHT/SUM input selection, not a statement about note tracking. Captures preserve sampled settings; added modeled tone stacks do not reconstruct original knobs. Input Gain spans±20dB; calibration metadata can normalize input. Info identifies Full/Lite mode. This processing is separate from Synth and cabinet IR capture.

Keep the partial lead outside active counts. Continue exact release-note/import verification, named effects, factory fill, volume coverage and qualified hardware; LCD-first and independent general queues remain intact.

### Axe-Fx III Mark II Turbo — IR storage, import and looper revisions

Checked **2026-11-03**. The [July 2022 owner’s manual, firmware 20.x][AX3-M], explicitly covers Turbo. Its p2 lists **2,048 factory cabs, 189 Legacy cabs, 2,048 user cab locations and 16 scratchpads**; these are not preset counts or certified present-day factory fill. On p98, user import requires **.syx** through Fractal-Bot or Axe-Edit III; **.IR** denotes Cab-Lab remix data. User cabs are separate from System backups. Arbitrary WAV conversion, accepted sample rates/bit depths and current import limits remain unverified.

| Feature | Revision-qualified evidence / limitation |
|---|---|
| FullRes IR | [November 2026 Blocks Guide pp24,54][AX3-B]: **Mark II and later** have **64 FullRes locations in User3(FR)**. Cab slots3/4 or IR Player can use them. FullRes supports **up to1.37s** convolution reverb; not arbitrary-length IR playback or synthesized instrument tones. |
| IR Player | Same guide p54: **two IR slots**, selectable parallel/series routing, mono LEFT/RIGHT/SUM or stereo input. In stereo, left feeds IR1 and right IR2. Length can shorten to256 samples for lower CPU; A numeric MAX sample count is not specified here. |
| Looper | Same guide pp55–56: **stereo,229s maximum**, undo/redo, reverse, trim, threshold recording, beat quantization and full/half-speed playback. Playback and dry levels are separate; overdub level controls decay. The older owner’s manual p2 advertises **5.8 minutes stereo**. Preserve this unresolved revision conflict; no inferred half-speed doubling or installed-firmware capacity. |

Loop persistence/export, preset-change continuation and global-pedal coverage remain unverified. No local downloads or device tests. Partial lead remains outside active counts; continue named choices, factory fill, release/import mapping, volume coverage, visual controls and qualified Shopee hardware.

[AX3-T]: https://www.tone3000.com/blog/fractal-axe-fx-iii-nam-a2

[AX3-E]: https://www.fractalaudio.com/axe-fx-iii-edit/

[AX3-P]: https://shop.fractalaudio.com/products/axe-fx-iii-mkii-turbo-preamp-fx-processor
[AX3-H]: https://www.fractalaudio.com/iii/
[AX3-M]: https://www.fractalaudio.com/downloads/manuals/axe-fx-3/Axe-Fx-III-Owners-Manual.pdf
[AX3-O1]: https://shopee.co.id/Fractal-AXE-FX-III-mark-II-Turbo-i.11170212.27650728444
[AX3-O2]: https://shopee.co.id/Fractal-Audio-Systems-Axe-Fx-III-MKII-TURBO-Preamp-FX-Processor-Guitar-Effect-i.8417449.43261004551

## FC-6 Mark II and FC-12 Mark II — controllers

Checked2026-10-31: [manufacturer exact Mark II page](https://www.fractalaudio.com/fc-controllers/) documents **six individual LCD mini displays on FC-6 Mark II** and **twelve on FC-12 Mark II**, one per switch. Published mini-display width×height is **50.0×17.5mm**, versus original36.0×12.5mm; these are not diagonal sizes. Both also have a separate2×20 transflective main display and colored switch rings.

These are **controllers for Axe-Fx III/FM9/FM3**, not audio multi-effects processors or universal standalone MIDI pedals. FASLINK II carries host control/power; MIDI messages can be generated through the connected processor’s MIDI output. Keep them outside active processor counts. Current exact Shopee hardware, condition, price and complete controller profiles remain unverified. Do not transfer enlarged Mark II screen dimensions to original controllers, FM3 or FM9.

### FC-6 Mark II — body, external controls and host dependence

Checked **2026-10-31**, [manufacturer FC-controller page](https://www.fractalaudio.com/fc-controllers/),whose heading explicitly identifies MarkII. FC-6-specific body row used;FC-12 mass not transferred.

| Field | Published specification / qualification |
|---|---|
| Body / mass | **283×233×88mm;3kg (6.7lb)**. Page also gives11.2×9.2×3.5in;axes are not explicitly labeled. Original/MarkII dimensions andweight are stated unchanged. Not a measured installation template. |
| Controls / external inputs | **Six onboard switches**,four expression-pedal inputs andtwo external-switch jacks supporting upto four switches. Main2×20 display andsix miniLCDs are separate. Exact pedal pinout,resistance,toe compatibility andcomplete rotary/button count remain unverified. |
| Power / configuration | FASLINKII supplies the first controller;downstream controllers need anACadapter. Voltage/current/polarity remain unknown. Feature settings/updates are host-based,while separatebasic FC firmware also exists;[current manufacturer qualification](#fc-12-mark-ii--body-and-internal-firmware-scope). Host-generated MIDI does not establish standaloneMIDI operation. |

The page’supto-four-controller chain claim is a family maximum,not proof of every host’s limit;existing FM3 evidence permits two. No exact Shopee hardware item surfaced;condition-specific IDR remains unknown. No downloads ordevice operation.


### FC-6 Mark II — regional power and pedal evidence

Checked **2026-11-04**. Fractal’s [international dealer directory](https://www.fractalaudio.com/dealers/) identifies **Okada International for Japan**. Its [FC page](https://www.okada-web.com/fractal-audio-systems/fc-12-fc-6-foot-controller) explicitly names FC-6 MARK II, including its283×233×88mm/3kg row. These are identified regional distributor specifications, not direct manufacturer electrical confirmation or measurements.

The specification table gives **9–12V DC,1,000mA,center-negative,2.1mm connector;≤12W**. Its pedal row recommends **center-wiper10–100kΩ**,with four quarter-inch TRS pedal inputs. Center-wiper wording doesnot establish tip/ring wiring oractual M-VAVE compatibility.

The retained original-controller manual instead lists a **2.5mm** power connector,and its own9V versus9–12V discrepancy remains. A revision change,regional difference ordocumentation error is not established;do not choose a replacement plug fromthese conflicting sources alone. The current maker page confirms first-controller FASLINKII power/downstream adapters butdoesnot settle these ratings.

Direct manufacturer MarkII electrical/connector confirmation,actual draw,USB/battery operation,pedal pinout andqualified Indonesian hardware remain open. No adapter,pedal,download ordevice operation;controller stays outsideactive audio counts.

### FC-6 Mark II — exact-model editor and switch-override scope

Checked **2026-11-05** against the [manufacturer FC-6 Mark II store page](https://shop.fractalaudio.com/products/fc-6-mark-ii-foot-controller),not theFC-12 listing. The maker explicitly places **FC-Edit inside Axe-Edit,FM9-Edit andFM3-Edit**. This narrows the FC-6 editor-documentation gap;it is host-connected configuration,not a standalone MIDI/audio editor. Exact supported editor/host-firmware versions andOS minima remain unverified.

The same exact-model page documents **per-preset switch overrides**,tap/hold actions,andcustom display text/LED colors. Therefore six physical miniLCDs do not imply six fixed functions across every preset. The main **2×20** readout remains separate;character cells are not pixels. “OMG-9” is presented as anFM3/FC-6 configuration,not nine onboardFC-6 switches orstandalone processor capability.

Targeted ShopeeFC-6/FC-12 searches recoveredno qualified exactMarkII offer;not proof ofIndonesian market absence. Current condition/stock,IDR,power-connector conflict,pedal pinout,miniLCD pixels/color/touch andinstalled firmware remain unresolved. No software download,device connection orMIDI operation.

### FC-12 Mark II — body and internal-firmware scope

Checked **2026-10-31**;controller only,outside active audio counts.

| Field | Manufacturer evidence / qualification |
|---|---|
| Body / controls | Exact FC-12 row:**512×233×88mm;5kg (11lb)**;20.2×9.2×3.5in,axes unlabeled. **Twelve switches/individual LCDs**,plus2×20 main display. FourEXP inputs andtwo external-switch jacks supporting four switches are family specifications explicitly applying toboth controllers. [Exact MarkII product](https://www.fractalaudio.com/fc-controllers/). |
| Firmware / host versus internal | Host firmware delivers FC features/fixes,but **FC also has its own basic firmware**. [Current downloads](https://www.fractalaudio.com/fc-download/) listsMarkII **1.13,December20,2022**. It adds nofeatures/fixes versus1.12;units manufactured afterNovember2022 require1.13 andship withit. Installed unit version remains unknown. |
| Firmware / revision separation | Samepage separates original-controller1.12 fromMarkII packages;they are not interchangeable. This corrects any implication that allFC firmware resides only in thehost. No package inspected orinstalled. |

Body dimensions/weight are stated unchanged fromoriginal. Power voltage/current/polarity,complete physical counts,pinout andexact Shopee offers remain unresolved. No download ordevice operation.

### FC-12 Mark II — display text and host-embedded editing

Checked **2026-11-03**. The [exact manufacturer FC-12 Mark II store page](https://shop.fractalaudio.com/products/fc-12-mark-ii-foot-controller) explicitly identifies **FC-Edit embedded in Axe-Edit, FM9-Edit and FM3-Edit**. It documents per-preset switch overrides, tap/hold actions, editable display text and LED colors. These are host-connected configuration capabilities, not standalone audio processing or a new universal MIDI editor. OS/version minima remain unverified.

The [Mark II manufacturer page](https://www.fractalaudio.com/fc-controllers/) specifies character height increasing **4.6→9.2mm**, with a bolder font. This measures displayed text, not screen diagonal, pixel resolution or touch support. Layout-dependent labels and preset overrides mean switch functions need not stay identical across presets. Existing dimensions and twelve individual LCDs remain unchanged.

Exact Shopee Indonesia Mark II hardware was not found in the targeted search; no price or stock claim added. Power voltage/current/polarity, pedal pinout and actual M-VAVE wiring remain unresolved. No software download or device operation.

### FC-12 Mark II — regional electrical scope and revision-unresolved IDR offer

Checked **2026-11-04**. The [Okada FC page](https://www.okada-web.com/fractal-audio-systems/fc-12-fc-6-foot-controller) explicitly identifies **FC-12 MARK II** in its512×233×88mm/5kg row. [Fractal lists Okada for Japan andMelodia forIndonesia](https://www.fractalaudio.com/dealers/);dealer identity doesnot convert regional specifications into direct manufacturer electrical confirmation orprove stock.

Regional shared specifications list **9–12V DC,1,000mA,center-negative,2.1mm;≤12W**,plus **fourTRS expression inputs,center-wiper10–100kΩ recommended**. These apply to the page’s named FC models;they are not borrowed fromFC-6’s body row. The original FC-12 manual’s **2.5mm** connector and9V versus9–12V discrepancy remain separate. No revision explanation orpinout compatibility is established.

| Indonesian hardware evidence | Ask | Qualification |
|---|---:|---|
| Non-Shopee,revision andcondition unverified | **Rp18.272.000** | [Melodia FC-12,SKU FAS-052](https://www.melodiamusik.com/product/fractal-audio-fc-12-foot-controller/),four-month search snapshot;direct open timed out. Cached Jakarta Tersedia andother branches Tidak Tersedia are notcurrent stock. Title doesnot identifyMarkII;excluded fromexact-MarkII new/used ranges. CrossedRp22.840.000 isnot independently validated savings. Bundle,adapter,warranty,firmware,shipping/tax,voucher,working state andcheckout total unknown. |

Qualified exact Shopee Indonesia MarkII hardware remains unrecovered,not proven unavailable. Manufacturer-confirmed electrical/plug specifications,actualdraw,USB/battery operation andpedal wiring remain open. No local download,power connection ordevice operation;controller stays outsideactive audio counts.

## FC-6 original — controller

Checked 2026-11-01. **Controller, outside active audio-processor counts; partial profile.** The original FC-6 has six footswitches with individual 128×32 mini LCDs, a separate 2×20 transflective main LCD and separate LED rings. Tap/hold functions and labels are configurable. Four TRS expression inputs accept expression pedals (10–100 kΩ recommended); two TRS switch inputs accept up to four switches. Expression assignment and resulting audio-volume coverage depend on the host; calibration alone proves no global volume assignment.

Original specifications: 283×233×88 mm (axes not explicitly labeled), 3 kg; footprint exceeds the preferred 200×140 mm. FASLINK II XLR supplies host communication/power to the first controller; downstream controllers require an adapter. Specifications list 9–12 V DC, 1000 mA, 2.5 mm centre-negative barrel, ≤12 W, while the safety page specifies 9 V DC/1000 mA: retain this voltage discrepancy. [Original manual v2.1, May 2021, pp.1–4, 36](https://www.fractalaudio.com/downloads/manuals/FC-X/FC6%2B12-Owners-Manual.pdf).

The manufacturer separately identifies original mini displays as **36×12.5 mm**, versus Mark II 50×17.5 mm; these are width/height, not diagonals. [Current manufacturer comparison](https://www.fractalaudio.com/fc-controllers/). No qualified exact-original Shopee Indonesia hardware offer was found in the indexed search on 2026-11-01; new/used IDR prices remain unknown. Display diagonal, color/touch classification, complete rotary/button census and host-specific volume position/range, bypass, headphones, tails and looper coverage remain unverified. Do not transfer Mark II firmware or prices.

### FC-6 original — panel inventory, label behavior and power priority

Checked **2026-11-03**, [manufacturer manual v2.1,May2021,printed pp3–4,7,30–31](https://www.fractalaudio.com/downloads/manuals/FC-X/FC6%2B12-Owners-Manual.pdf). Original revision; not MarkII certification.

| Field | Revision-qualified evidence |
|---|---|
| Controls / complete textual inventory | **0 rotary controls /6 footswitches /0 separate panel buttons** in the complete front/rear inventory. The guide explicitly applies the illustrated FC-12 panel description to FC-6 with fewer switches and narrower body. Host editing knobs/buttons are not FC hardware. No visual census claimed. |
| Display / labels and preset navigation | Mini LCDs can show the destination preset/scene name. FC-6 factory tutorial Layout7 has preset−1/+1 and Scenes1–3;Layout8 exposes effects,Tap/Tuner and Reveal Hold. These are historical host-loaded layouts,not guaranteed installed settings or extra switches. |
| Power / adapter-plug precedence | Inserting an adapter plug disables FASLINKII power **even when that adapter has no mains connection**. The existing9V versus9–12V documentation discrepancy remains;this finding doesnot choose a voltage or certify MarkII hardware. |
| Expression / mirroring boundary | Mirroring synchronizes layouts,switches and displays,**not connected pedals/external switches**:assignments address a specific FC number andjack. It doesnot duplicate expression sources or prove global audio-volume coverage. |

No device,adapter orpedal operation. Diagonal,color/touch,qualified Shopee hardware andhost-specific volume coverage remain unresolved. Controller stays outside active processor counts.

## FC-12 original — controller

Checked 2026-11-01. **Partial controller profile; outside active audio-processor counts.** Twelve footswitches each have an LCD label above them; mini LCDs are 128×32, separate from the 2×20 transflective main LCD and colored LED rings. Tap/hold functions are independently assignable; eight layouts plus Master Layout Menu are control pages, not audio presets. Original body: 512×233×88 mm (axes unlabeled), 5 kg; exceeds preferred 200×140 mm footprint.

Four TRS expression inputs accept 10–100 kΩ expression pedals; two TRS switch inputs support four switches. USB is reserved for future use in this manual, not documented USB audio/power. FASLINK II connects the host and downstream controllers; the first receives host power, downstream units need adapters. Specifications give 9–12 V DC/1000 mA, 2.5 mm centre-negative, ≤12 W; safety text specifies 9 V DC/1000 mA. Preserve that voltage discrepancy. The specification table says Axe-Fx III only although the same manual discusses FM3: host compatibility is revision-qualified. [Original manual v2.1, May 2021, pp.2–6, 18, 36](https://www.fractalaudio.com/downloads/manuals/FC-X/FC6%2B12-Owners-Manual.pdf).

Original strips measure **36×12.5 mm**, versus Mark II 50×17.5 mm; width/height is not diagonal. [Manufacturer comparison](https://www.fractalaudio.com/fc-controllers/). No qualified exact-original Shopee Indonesia offer surfaced in the indexed 2026-11-01 search; separate new/used IDR prices remain unknown. Complete rotary/button census, display diagonal/color/touch and host-specific volume assignment, position/range, bypass, headphones and tails/looper coverage remain unverified. Calibration is not global volume assignment; do not copy Mark II firmware or offers.

### FC-12 original — control census, switch timing and external wiring

Checked **2026-11-03**, [manufacturer manual v2.1,May2021,printedpp3–4,9,14,27–28,34](https://www.fractalaudio.com/downloads/manuals/FC-X/FC6%2B12-Owners-Manual.pdf). Original FC-12 only;not MarkII orcurrent-host certification.

| Field | Revision-qualified evidence |
|---|---|
| Controls / complete textual inventory | **0 rotaries /12 footswitches /0 separate panel buttons**,from complete front/rear descriptions. Host controls are separate;no visual census claimed. |
| Display / Tap-Hold timing | Mini LCD normally labels Tap;pressing shows Hold. With no Hold assignment,Tap fires onpress;with Hold,it fires onrelease before timeout. Default Hold timeout **0.5seconds**. Config separately offers **SWITCH UP** execution for Hold onrelease. These are control timings,not audio latency measurements. |
| I/O / external switches | Dedicated SWITCH jacks accept **TS single switches** or**TRS-to-dual-TS**,tip first/ring second. Momentary/latching supported;polarity reversible. Virtual Toggle makes a momentary switch toggle logically. This is switch wiring,not expression-potentiometer pinout. |
| Controls / layout and preset overrides | Stand-In switches point to a layout/switch even when that layout isnot loaded. Config can disable **Per-Preset Switch Overrides**. This controls switch functions,not host global expression-volume assignment. |

Controller remains outside active audio counts. Existing original display sizes,power discrepancy andhost dependence remain;qualified Shopee hardware andaudio-volume coverage are unresolved. No local download,device test orfirmware operation.

### FC-12 original — mirrored displays, backup scope and host firmware

Checked **2026-11-04**, [original manufacturer manual v2.1, May2021, printedpp7,27,29](https://www.fractalaudio.com/downloads/manuals/FC-X/FC6%2B12-Owners-Manual.pdf). Config-page details concern Axe-Fx III; FM3 configuration requires its own manual.

- **Mirroring:** layouts and switch states synchronize; connected expression pedals and external switches do not. Assignments address a particular FC and jack. Matching mirrored displays therefore do not establish shared volume control.
- **Display controls:** preset/scene numbers can be hidden to allow longer names. Notification Hold sets temporary main-LCD message duration. Ring intensity is Bright25–100%/Dim1–50%, not an LCD-brightness specification.
- **Storage and software:** Fractal-Bot host System backups include FC settings, layouts and customizations. Host System reset erases those settings. Axe-Edit/FM3-Edit edit the controller through the host. Host firmware supplies FC features/fixes; separate internal FC firmware also exists. This is revision-qualified documentation, not current compatibility or installed-firmware proof.

Original controller remains outside active processor counts. Global volume assignment, endpoints, recall and bypass/headphone/tail/looper coverage remain unverified; no device or software was run.


## FM3 MKII Turbo

<!-- firmware-pitch:Fractal Audio::FM3 MKII Turbo begins -->
### Firmware and pitch audit — Fractal Audio FM3 MKII Turbo

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2023-07 (manufacturer release month). Manufacturer explicitly identifies July 2023 release of Mark II Turbo; original FM3 launch is not substituted. Exact shipment day not established. [launch 1](https://www.fractalaudio.com/fm3) |
| Firmware / latest verification | 13.0 — Latest verified. Current manufacturer downloads explicitly names compatibility with FM3 Original and FM3 Mark II Turbo. November 2026 driver date is separate. No update installation or installed-version check. [firmware 1](https://www.fractalaudio.com/fm3-downloads/) |
| Firmware / release date | 2026-07-16 (day precision) |
| Firmware / release-to-update duration | 2.96–3.04 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo is documented polyphonic, ±24 semitones. Dedicated Pitch also includes detune, chromatic/intelligent/custom harmony, whammy and octave modes; polyphony is mode-specific. Current Blocks Guide permits one Pitch instance for FM3. FM3 Reverb excludes integrated pitch shifting; Plex pitch effects are separate. [pitch 1](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) [pitch 2](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) [pitch 3](https://www.fractalaudio.com/fm3) |
| Pitch / preset recall | 512 writable preset locations, eight scenes per preset and up to four channels per block; Pitch settings/subtypes can be recalled by channel/scene. Hardware switching not tested. |
| Pitch / DSP resources | Single Pitch block shares available grid/CPU resources. No verified Virtual Capo CPU percentage located. Own firmware-7.x manual covering both variants specifies approximately 80% maximum load; excess mutes processing and unsafe block insertions are prevented. Manufacturer advertises over 10% more DSP for MKII Turbo, which is a hardware-capacity comparison, not pitch cost. |
| Pitch / qualifications | No measured tracking, latency or CPU benchmark. Manual CPU policy is revision-qualified, not a firmware-13.0 measurement. No VP4/AM4 resource percentages transferred. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [FM3 MKII Turbo manufacturer overview](https://www.fractalaudio.com/fm3) — Mark II Turbo released July 2023; over 10% additional DSP relative to original. (Manufacturer page read).
- [FM3 downloads](https://www.fractalaudio.com/fm3-downloads/) — Firmware13.0 dated July16,2026 explicitly compatible with Original and Mark II Turbo. (Manufacturer current page read).
- [FM3 Owner’s Manual for firmware7.x](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) — Cover includes Standard and Mark II Turbo. 512 presets, scenes/channels and approximately80% CPU ceiling with muting safeguard. (Manufacturer PDF text read; cover and printedpp2,41,50).
- [Fractal Audio Blocks Guide, November2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — FM3 one Pitch block; polyphonic Virtual Capo ±24 semitones; Reverb pitch exclusion specific to FM3. (Manufacturer original PDF text read, pp3,76–86,95).

<!-- firmware-pitch:Fractal Audio::FM3 MKII Turbo ends -->

<!-- model-images:Fractal Audio::FM3 MKII Turbo begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**FM3 MKII Turbo — powered-on top view**

[![FM3 MKII Turbo — powered-on top view](images/fractal-audio-fm3-mkii-turbo-top-37ea13ff8c97.webp)](images/fractal-audio-fm3-mkii-turbo-top-37ea13ff8c97.webp)

[Image source](https://www.fractalaudio.com/fm3). Exact-variant manufacturer photograph. Mark II panel label, Turbo screen, three larger illuminated footswitch displays and colored switch rings are visible in a straight top view. This is not the smaller-display original FM3.

**FM3 MKII Turbo — manufacturer-reused FM3 rear view**

[![FM3 MKII Turbo — manufacturer-reused FM3 rear view](images/fractal-audio-fm3-mkii-turbo-rear-f80585e2743b.webp)](images/fractal-audio-fm3-mkii-turbo-rear-f80585e2743b.webp)

[Image source](https://www.fractalaudio.com/fm3). Manufacturer currently reuses this older FM3 rear image on its MKII Turbo product page; the asset path dates to 2020 and the pictured rear does not independently identify MKII. Visible: phones, instrument input, XLR main outputs/ground lift, stereo input2 and output2, two pedal jacks, FASLINK II, USB-A/B, S/PDIF out, MIDI in/out-thru and AC inlet/switch. Fine electrical labels are small; no ratings inferred. A separately identified MKII rear photograph remains pending.

</details>
<!-- model-images:Fractal Audio::FM3 MKII Turbo ends -->


Partial record checked **2026-10-17**. Exact MKII Turbo hardware offers; original FM3 offers are not merged. Manufacturer's 7.x manual expressly covers both revisions; current firmware listing is newer. Unknown means unverified.

| Required field | Evidence / qualification |
|---|---|
| Manufacturer identity / revision | MKII Turbo launched July2023: over10% more DSP and larger footswitch displays than original; dimensions/mass unchanged. [Product](https://www.fractalaudio.com/fm3/) |
| Built-in / external / toe expression | No built-in pedal; two shared external pedal/switch jacks. External toe configuration unverified. [Product](https://www.fractalaudio.com/fm3/) |
| Knobs / footswitches / buttons | **8/3/12**; five push-knobs counted once. Rear power/ground-lift switches separate. Manual pp.21–24,140. |
| Display | **Three individual mini LCDs**, one per onboard footswitch, plus **800×480 color main LCD**. Current manufacturer FM3 MKII Turbo page explicitly confirms three switch displays and enlarged MKII lettering; checked2026-10-31. Virtual12-switch layouts do not add physical screens. **Regional distributor Okada lists mini-LCD50×17.5mm**,two-axis dimensions,not diagonal;[qualified source](#fm3--regional-mini-lcd-dimensions). Diagonal/touch unverified; colored rings do not establish color mini-LCDs. [Current product](https://www.fractalaudio.com/fm3/); manual p.140. |
| Display / tap-hold labels | **7.x manual pp11,86:** normal mini-screen text describes Tap; pressing reveals Hold even before its action fires. Release restores Tap. Automatic/custom labels and a Reveal Hold function are documented. Separate ring colors do not establish mini-LCD color. Firmware13 behavior untested. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) |
| Display / Reveal Hold modes | **Footswitch Functions Guide v1.3,April2022,pp2,10** explicitly covers FM3 onboard switches: Reveal Hold replaces Tap labels with Hold labels across the mini LCDs. Momentary and latching modes are documented; latching permits one displayed Hold action with a tap, then exits. **Sticky** keeps latching active until toggled off. This changes action access as well as displayed labels, not the physical screen count. The7.x manual above covers MKII Turbo and refers to this guide; firmware13 equivalence untested. [Own guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf),checked2026-11-01. |
| Display / preset switch definitions | **7.x manual pp79,87,96:** presets provide **24 switch-definition slots** with Tap/Hold actions, LCD labels, ring colors and layout links. Factory layout6 exposes the first12 through four Views and supports Tap placeholders only. Placeholder definitions and overrides of global switch functions are distinct. **Per-Preset Overrides=DISABLED** retains global switch functions; it does not remove the separate placeholder mechanism or establish global expression-volume assignment. Cover includes MKII Turbo;firmware13 behavior untested. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01. |
| Display / layout editing persistence | **7.x manual pp81,84**,cover includes MKII Turbo: **EZ page disables switch actions** while selecting/editing Tap/Hold,labels andrings;leave that page to test. FC Controllers/Onboard Switches edits take effect **without Store**. Layout names allow **ten characters** andcan appear onlayout-selection switches;this is not a verified custom switch-label length limit. Startup default layouts are separate forFM3 andconnectedFCs. Complete system backups include layouts;FM3-Edit also backs up/restores them separately. These are layout settings,not preset-saved overrides orglobal expression-volume assignment. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-03;firmware13 equivalence untested,no download/device operation. |
| Dimensions / weight | **281W×236D×103H mm;3.22kg**. Large. Manual p.140. |
| Power / battery / USB operation | **90–264VAC,47–63Hz,<40W**, grounded mains. CR2032 is backup memory battery, not operating battery. DC polarity/current not applicable to mains inlet; USB/battery operation unverified. Manual pp.24,140. |
| Simultaneous blocks / categories | CPU-limited; **12×4 grid is not guaranteed48 effects**. Own7.x p46 documents per-type ceilings:one Amp/Cab/Pitch/Reverb/Synth/Looper;two Drive/Chorus/Delay;four Filter/Mixer. These are CPU-limited maxima,not a guaranteed simultaneous combination. [Complete own7.x table](#fm3--block-choice-and-instance-table) below;current firmware13 inventory unresolved. Manual pp.2,50. Current product lists300+ amp models; factory cabs2200+ andhistorical1024 user IR locations;firmware12 reduces user slots to512 as qualified below. These are not simultaneous blocks. [Product](https://www.fractalaudio.com/fm3/) |
| Categories / multiband, source selection and PEQ | [Detailed November limits](#fm3-mkii-turbo--multiband-source-selection-and-parametric-eq): one Multiband Compressor, two Multiplexers and two five-band PEQs, CPU permitting; internal bands are not extra blocks. |
| Categories / newer guide | [November2026 reference types and FM3 instance ceilings](#fm3--november-2026-block-comparison):36 supported block rows. CPU-limited,not summed concurrency orinstalled firmware13 census;older7.x inventory preserved. |
| Processing / Megatap texture controls | [Tap spacing, diffusion and stereo controls](#fm3-mkii-turbo--megatap-tap-patterns-and-diffusion) distinguish four Time Shape patterns from menu types. Near-zero Spread can cancel some taps; envelope following controls effect input, not global pedal volume. Named-type census remains open. |
| Pitch / named reference inventory | [16 named Pitch types](#fm3-mkii-turbo--named-pitch-types-and-note-handling-source-details), one FM3 block, CPU permitting. Chromatic/Virtual Capo chord processing is distinct from single-note diatonic harmony, Octave Divider and monophonic Synth. Installed-library equivalence and measured tracking remain unverified. |
| Categories / named Chorus and Phaser | [November inventories](#fm3-mkii-turbo--named-chorus-and-phaser-source-details): 27 Chorus and19 Phaser choices; two FM3 instances each, CPU permitting. Voices/stages are parameters, not extra blocks or synth polyphony. Installed equivalence remains unverified. |
| Categories / named Filter and Wah | [November inventories](#fm3-mkii-turbo--named-filter-and-wah-source-details): 20 Filter choices/four FM3 blocks, nine Wah choices/two blocks, CPU permitting. Envelope/LFO filtering and Ladder self-oscillation do not establish pitch-tracking synthesis; Wah frequency endpoints are not volume endpoints. Installed equivalence unverified. |
| Categories / named Flanger and Delay scope | [31 Flanger choices](#fm3-mkii-turbo--named-flanger-and-delay-hold-source-details), two FM3 blocks, CPU permitting. [Existing 27-choice Delay list](#fm3--november-guide-delay-exclusions-and-cabinet-limits) excludes Diffused Delay/Zephyr. HOLD/STACK buffer behavior is separate from looper storage and preset continuity; installed equivalence unverified. |
| Categories / Formant, Resonator and Ring Mod | [November source distinctions](#fm3-mkii-turbo--formant-resonator-and-ring-mod-source-details): vowel morphing, tuned comb-filter chords and Classic/SSB modulation are separate capabilities. FM3 ceilings two/two/one, CPU permitting; neither stereo nor generated harmonies establish polyphonic Synth tracking. |
| Categories / named Plex Delay | [45 reference choices](#fm3-mkii-turbo--named-plex-delay-source-details), one FM3 block, CPU permitting. Detune/shift and sustained-tail processing are distinct from tracking synthesis; installed equivalence unverified. |
| Categories / named Multi-Delay | [39 reference choices](#fm3-mkii-turbo--named-multi-delay-source-details), one FM3 block, CPU permitting; type-specific filtering/modulation is distinct from tracking synthesis. Installed equivalence unverified. |
| Processing / Reverb quality and wet path | [November guide controls](#fm3-mkii-turbo--reverb-quality-and-wet-path-controls): quality versus CPU,wet-only EQ andinput-triggered wet ducking. These are controls within the existing Reverb block,not extra algorithms or global expression volume;FM3 pitch exclusion retained. |
| Categories / Reverb and rhythmic processing | [November source limits](#fm3-mkii-turbo--reverb-exclusions-and-rhythmic-processing-source-details): Reverb79/one block excludes integrated pitch shifting on FM3; seven Tremolo choices/two blocks and two Ten-Tap choices/one block, CPU permitting. Tail holds and rhythmic delays are distinct from tracking synthesis or saved loops. |
| Categories / Gate, Enhancer and Graphic EQ | [November census qualifications](#fm3-mkii-turbo--gate-enhancer-and-graphic-eq-source-details): four Gate and three Enhancer choices; Graphic EQ headlines18 but chapter explains16 configurations. Two FM3 instances each, CPU permitting; widening/swells differ from synthesis. |
| Categories / Drive and lo-fi processing | [87 shared-reference choices](#fm3-mkii-turbo--drive-inventory-and-lo-fi-source-details), **two FM3 instances**, CPU permitting. Bit/sample reduction is distinct from synthesis; Shimmer Drive is a boost. Historical counts and installed-version uncertainty retained. |
| Categories / compressor census | November2026 guide lists **19 compressor choices**,reconciled by name below;two FM3 instances remain CPU-limited. Look-ahead **0–2ms** delays both wet anddry audio. This is algorithm latency,not measured whole-device latency. [Own guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp27–29. |
| Preset / factory / user memory | **512 editable locations;8 scenes each**. Own7.x manual printedp41 specifies **first384 factory-filled**,all overwriteable;current shipping allocation/installed contents unverified. See [revision-qualified occupancy](#fm3--factory-occupancy-versus-editable-capacity). |
| Synth / acoustic functions | **Synth yes:three-voice monophonic Synth block**,one instance/four channels in own7.x p46; resolves the earlier synth unknown. Acoustic instrument input documented;dedicated acoustic simulation remains unverified. Channels are stored variations,not four simultaneous synth blocks. [November guide tracking modes](#fm3--synth-tracking-modes-and-generator-boundary) distinguish pitch tracking,envelope-only andmanual generation. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) |
| IR / NAM / captures | **1024 user cab IRs in7.x;512 from firmware12.0**,as qualified below. UltraRes/DynaCab; DynaCab introduced firmware7. **7.x manual p2 lists.ir/.syx/.wav and16 scratchpads; p118 specifies.syx transfer and distinguishes.IR as Cab-Lab remix format**. Preserve summary/workflow distinction; [Cab-Lab 4 conversion/export](#fm3-mkii-turbo--cab-lab-4-conversion-and-user-cab-storage) now documents mono deconvolved WAV at any source rate/bit depth and .ir import through FM3-Edit;these are software workflows,not universal direct-hardware formats. Length limits and firmware13 equivalence remain unresolved. Native NAM, converted NAM and user amp capture import unverified. [Product](https://www.fractalaudio.com/fm3/) |
| Categories / exact FM3 exceptions | [November2026 detailed chapters](#fm3--november-guide-delay-exclusions-and-cabinet-limits) narrow29 shared Delay types to27 FM3 choices;Mono Delay8seconds. Two cabs perCab block,1024-sample DynaCabs;FullRes explicitly unsupported. Processing limits are separate from imported-file formats andstorage. |
| IR / current DynaCab dependency | **FM3 firmware12.0+ → DynaCabs1.09**,explicit in the current own support table;therefore applies to listed13.0. Missing/incorrect DynaCab data can cause a startup warning. Recovery uses a separate DynaCab.syx through the editor’s Fractal-Bot;editor display can require Refresh After New Firmware. This is proprietary cabinet-data maintenance,not NAM/amp capture orproof of installed content. Older table rows have incomplete labels/reused links and are not generalized here. [Manufacturer support article](https://support.fractalaudio.com/en-US/how-to-resolve-dyna-cabs-not-installed-or-incorrect-version-286538),checked2026-10-31. |
| I/O / converter pads and output mode | [Own7.x manual pp102–103](#fm3-mkii-turbo--converter-pad-and-output2-mode-boundaries): Input1 Pad0/6/12/18dB has opposite post-converter compensation;Input2 Pad0/10/18dB. Output2 Boost/Pad0/6/12/18dB is Unity-Gain-only andpreserves net level. Not EXP endpoints ormaster gain. |
| Audio / control ports | Mono¼-inch unbalanced instrument in; balanced stereo¼-inch Input2/return; balanced XLR stereo Out1; unbalanced Humbuster¼-inch stereo Out2;¼-inch stereo phones; two TRS pedal jacks; FASLINK II; MIDI IN/OUT; S/PDIF out48kHz; USB-B; unused USB-A; mains. Manual pp.23–24. |
| I/O / input headroom | [Own7.x manual, PDFp145](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), explicitly covering MKII Turbo: instrument input **1MΩ, maximum+16dBu**; balanced TRS Input2 **1MΩ, maximum+20dBu**. Published maximum input levels are not expression resistance or normal operating levels. Checked2026-11-03; no electrical test. |
| I/O / main-output electrical limits | Same specification: balanced XLR Out1 and unbalanced Humbuster Out2 each **600Ω output impedance, maximum+20dBu**. Out1's selectable **−10dBV/+4dBu nominal setting** is separate from its maximum rating. Humbuster does not make Out2 conventionally balanced. |
| I/O / headphone source impedance | Same specification: **¼-inch stereo,35Ω output impedance**. This is not a35Ω headphone-load recommendation; minimum/recommended load,output power andactual EXP attenuation remain unverified. |
| Expression / increment versus continuous control | **7.x manual,printedp108**,cover expressly includes MKII Turbo: Output1/2 Volume Increment/Decrement changes the current Output block MAIN by **1.0dB per trigger and saves the preset**,including unrelated unsaved parameter/bypass edits. Intended MIDI switch values are **127 on /0 off**,using momentary switches. Manufacturer warns against expression sweeps because one sweep can change levels by **±20dB**. This is a warning example,not a continuous global pedal range. The separate Input/Output Volume assignments remain the global continuous roles;their endpoints/recall are still unverified. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01;no messages sent orpreset saved. |
| Expression / global output coverage | **7.x manual pp13,23,103,108:** global Output1 Volume controls its Output block; phones monitor Out1. **Routing inference:** processed Out1 audio therefore follows that control in headphones, including tails and loop playback routed through Out1. Output2-only paths are separate. USB playback reaches converters separately; its attenuation is not established by this block-level control. Numeric global endpoints, held-position recall and bypass remain unverified. Manual covers MKII Turbo; current firmware13 behavior untested. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) |
| Expression / modifier recall distinction | [Own7.x PC Reset and Min/Max](#fm3-mkii-turbo--modifier-recall-versus-global-volume) describe per-preset parameter modifiers,not numeric global-volume endpoints or analog held-position recall. The separate global setup warns against duplicate Volume/External assignments. |
| Expression / startup-value boundary | **7.x manual printedp106:** External Control1–16 Initial Value applies only to MIDI CC assignments; it explicitly excludes local and FC pedals/switches. It cannot establish startup recall for a directly connected analog pedal. Global Input/Output Volume assignment remains separately documented; analog startup position and global endpoints remain unresolved. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-10-31. |
| USB functions | **4×4 audio**, recording/reamping. **Not USB MIDI**: proprietary COMM for editor. Manual pp.24–25; [Product](https://www.fractalaudio.com/fm3/). Do not infer USB power. |
| Editor platforms / drivers | Free **FM3-Edit Mac/Windows** full editor. Listed1.07.17,2026-08-25:macOS10.13+; main Windows installer requires Windows10+64bit. **The same page separately links a32-bit1.07.17 build**,despite its64-bit-only requirements wording;32-bit runtime/OS requirements remain unverified. Windows7 may work but is explicitly unsupported. Windows editor depends on USB audio+serial drivers. Android/iOS/Linux editor unverified. This refines the earlier64-bit-only summary without certifying another platform. [Own editor page](https://www.fractalaudio.com/fm3-edit/),checked2026-11-04;no installer downloaded orrun. |
| Editor / computer-side library | FM3-Edit documents preset Templates and a **Block Library stored on the computer**,plus block/preset editing andcopy/paste. This is software-side settings reuse,not extra onboard preset slots orproof of persistent recorded loops. [Own editor page](https://www.fractalaudio.com/fm3-edit/),checked2026-11-04. |
| Controls / optional OMG layouts | Own downloads page lists **OMG9/OMG15 layouts andmini-manuals**,dated2021-06-21;firmware4.0+ can install these setups from SETUP→FC Controllers→Reset. These are optional controller-layout configurations,not nine/fifteen built-in FM3 switches ormini-LCDs. Package contents,external-controller requirements andcurrent installed mapping were not inspected;no reset/install performed. [Own downloads](https://www.fractalaudio.com/fm3-downloads/),checked2026-11-04. |
| Editor / historical Windows driver architectures | **June10,2026 bundle:** audio6.16 andserial1.3,**both required**,lists Windows10+ **x86,x64,ARM**. Windows7/8 instead references legacy1.1. Driver architecture support is not certification of native ARM FM3-Edit,every Windows release orlocal operation;editor requirements remain separately qualified. [Own FM3 downloads](https://www.fractalaudio.com/fm3-downloads/),checked2026-10-31. |
| Firmware /13.00 preset compatibility | Release notes remove invalid/duplicate modifiers during preset recall andchange several amp control tapers/defaults;existing presets can need audition/adjustment. Mixer gains up to64-sample alignment delays. These are not global pedal-position recall ornew delay-block capacity;[revision-qualified details](#fm3-mkii-turbo--1300-preset-recall-and-routing-qualifications). |
| Firmware / software revision | Downloads list **firmware13.0,2026-07-16**, compatible original/Turbo, requiring latest editor. [November4,2026 driver bundle](#fm3-mkii-turbo--november-windows-driver-bundle-and-editor-boundary): audio6.20/serial1.3; both needed. Earlier June audio6.16 evidence is retained below. Factory presets2025-06-04 target10.00+. These listings do not verify installed firmware or every7.x manual feature against13.0. [Downloads](https://www.fractalaudio.com/fm3-downloads/) |
| Practical / tail continuity | **Own7.x manual pp99,133:** preset spillover is globally OFF by default; options enable Delay, Reverb or both. Matching numbered blocks must exist in both presets (Delay1→Delay1, etc.). Settings, placement and bypass modes can alter the tail. For individual-block bypass, MUTE FX IN preserves tails; parallel routing uses MUTE IN. Scene spillover is not controlled by that global preset-spillover switch. This does not establish loop continuity, seamless preset changes or position recall for global volume. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) |
| Practical features | Looper,tuner,programmable tap/hold footswitches,eight layouts; FASLINK II supports up to two FC6/FC12 controllers. [June2023 Blocks Guide pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) explicitly names FM3: **stereo looper,120s maximum**; The [November2026 guide follow-up](#fm3-mkii-turbo--november-looper-speed-and-recording-controls) documents **FULL/HALF playback;HALF lowers pitch one octave**. Recording-quality basis,capacity atHALF andfirmware13 equivalence remain unverified. Undo/redo,reverse,one-shot,threshold recording,beat quantization and loop-end crossfade documented. Playback/Dry/Overdub levels are separate; playback filters do not affect recording. Drum machine remains unresolved. [Product](https://www.fractalaudio.com/fm3/) |
| Bass capability | Manufacturer explicitly describes guitar/bass processing; shared bass model, not equal low-end performance certification. [Product](https://www.fractalaudio.com/fm3/) |
| Display / label destinations and ring states | [Current versus destination labels and Smart Bypass](#fm3-mkii-turbo--mini-label-destinations-and-bank-loading) have distinct meanings; long effect names can hide channel text. April2022 shared-guide behavior, not a current firmware13 test. |
| Live / bank-load choices | [None, First and Current](#fm3-mkii-turbo--mini-label-destinations-and-bank-loading) distinguish selecting a bank from loading a preset. Global bank limits require enabling; these functions do not add switches or global expression coverage. |

### FM3 MKII Turbo — shared-jack expression and switch exclusion

Checked **2026-11-03**, [manufacturer FM3 firmware7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), printedpp14,104;cover explicitly includes MKII Turbo. Each local PEDAL jack selects **EXPRESSION PEDAL,1 SWITCH (TIP),or2 SWITCHES (TIP+RING)**. The ring switch source is disabled in expression mode. One switch connects tip-to-sleeve;two use separate tip/sleeve andring/sleeve contacts.

Consequently,the documented modes do **not** support simultaneous expression plus a separate toe contact through one shared TRS socket. A separate pedal/toe assembly would need independent connections andsuitable assignment;the second local jack can serve switches while the first serves expression. This is a connection-path inference,not certification of an actual M-VAVE assembly,cable orswitch polarity. No guarantee of simultaneous external toe with two analog pedals.

Expression remains linear10–100kΩ with calibration separate from global assignment. This resolves the shared-jack restriction,not specific toe hardware compatibility,current firmware13 equivalence,numeric volume endpoints orheld-position recall. Remote PDF screenshot calls yielded no inspectable panel image;no new visual control census claimed. No downloads ordevice operation.

### FM3 — block choice and instance table

Checked2026-10-31 against [own manual,p46](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),expressly including MKII Turbo. **Types/instances**,not channels or summed simultaneous capacity. CPU limits still apply; firmware13 census pending. Every row of that inventory is retained:

| Block | Types/instances |
|---|---:|
| Amp | 300+/1 |
| Cab | 2237+/1 |
| Chorus | 17/2 |
| Compressor | 13/2 |
| Delay | 25/2 |
| Drive | 63+/2 |
| Enhancer | 3/2 |
| Filter | 15/4 |
| Flanger | 31/2 |
| Formant | 1/2 |
| Gate/Expander | 1/2 |
| Graphic EQ | 15/2 |
| Input | 1/2 |
| Looper | 1/1 |
| Megatap | 1/1 |
| Mixer | 1/4 |
| Multi-Delay | 34/1 |
| Multiband Comp | 1/1 |
| Multiplexer | 1/2 |
| Output | 1/2 |
| Parametric EQ | 1/2 |
| Phaser | 16/2 |
| Pitch | 16/1 |
| Plex Delay | 44/1 |
| Resonator | 1/2 |
| Return | 1/2 |
| Reverb | 54/1 |
| Ring Mod | 1/1 |
| Rotary | 1/2 |
| Scene MIDI | 1/1 |
| Send | 1/2 |
| Synth | 1/1 |
| Ten-Tap Delay | 2/1 |
| Tremolo | 4/2 |
| Volume/Pan | 1/2 |
| Wah | 8/2 |

Controllers exists outside the grid. Differences from other revisions remain source-specific.

### FM3 — November 2026 block comparison

Checked **2026-11-03**: [manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), **November 2026**, p3. **Reference types / FM3 instance ceiling**, subject to CPU limits. The column names FM3 without revision-specific firmware minima; this is not installed-content proof. The older7.x table remains preserved above.

| Block | Types/instances |
|---|---:|
| Amp | 330+/1 |
| Cab | ∞/1 |
| Chorus | 27/2 |
| Compressor | 19/2 |
| Delay | 29 reference; **27 FM3**/2 |
| Drive | 87/2 |
| Enhancer | 3/2 |
| Filter | 20/4 |
| Flanger | 31/2 |
| Formant | 1/2 |
| Gate/Expander | 4/2 |
| Graphic EQ | 18/2 |
| Input | —/2 |
| Looper | —/1 |
| Megatap | 22/1 |
| Mixer | —/4 |
| Multi-Delay | 39/1 |
| Multiband Comp | —/1 |
| Multiplexer | —/2 |
| Output | —/2 |
| Parametric EQ | —/2 |
| Phaser | 19/2 |
| Pitch Shift | 16/1 |
| Plex Delay | 45/1 |
| Resonator | —/2 |
| Return | —/2 |
| Reverb | 79/1 |
| Ring Mod | —/1 |
| Rotary | —/2 |
| Scene MIDI | —/1 |
| Send | —/2 |
| Synth | —/1 |
| Ten-Tap Delay | 2/1 |
| Tremolo | 7/2 |
| Volume/Pan | 2/2 |
| Wah | 9/2 |

Dash means no numerical type count;∞ does not establish unlimited user storage. Crossover,Dynamic Distortion,IR Player,RTA,Tone Match,Vocoder have zero FM3 instances. The extracted NAM cell is blank;Axe-Fx III capability is not transferred. No download ordevice operation.

### FM3 — November guide delay exclusions and cabinet limits

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), pp19–20,31–32.

| Field | FM3-specific evidence / qualification |
|---|---|
| Categories / Delay reconciliation | Shared table29 excludes **Diffused Delay** and **Zephyr** on FM3: **27 listed choices**,derived29−2;two instances remain CPU-limited. Listed: Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Mono Tape; Stereo Tape; Ping-Pong; Dual Delay; Reverse Delay; Sweep Delay; Ducking Delay; Vintage Digital; 2290 w/ Modulation; Ambient Stereo; Deluxe Mind Guy; Mono BBD; Stereo BBD; Lo-Fi Tape; Stereo Mind Guy; Graphite Copy Delay; Worn Tape; DM-Two Delay; Stereo Trem Delay; Wandering Delays; Pan Delay; Dual Head Tape; Surround Delay . |
| Processing / delay time | Mono Delay maximum **8seconds on FM3**,versus16seconds onFM9/Axe-Fx III. Not a universal maximum for every delay algorithm. |
| IR / cabinet processing | FM3 uses **two cabs per Cab block**,**1024-sample DynaCabs**,andexplicitly **does not support FullRes**. These are processing restrictions,not source-file length acceptance oruser-slot counts. |

The reference table above is now explicitly qualified;older7.x evidence remains intact. No installed-firmware/library test,download ordevice operation. Exact shipping contents,global-volume range/recall/coverage andqualified hardware stock remain unresolved.

### FM3 — November guide compressor inventory and latency

Checked **2026-11-03**,[manufacturer November2026 Blocks Guide,printedpp27–29](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The reference includes FM3 without a MKII-specific firmware minimum;installed firmware13 inventory remains untested.

The **19 named choices** reconcile the reference total: Modern VCA Compressor;Classic VCA Compressor;VCA FF Sustainer;VCA Bus Compressor;VCA FB Sustainer;Analog Compressor;Analog Sustainer;Compander;Dynami-Comp Classic;Dynami-Comp Modern;Dynami-Comp Soft;Dynamics Processor;JFET Studio Compressor;JFET Pedal Compressor;Optical Compressor;Econo-Dyno-Comp;Vari-Mu Tube Compressor;Rockguy Compressor;Citrus Juicer. The earlier generic “Econo-” description andexplicit Econo-Dyno-Comp entry are not counted as two choices. Two block instances are CPU-limited,not19 simultaneous compressors.

Look-Ahead Time spans **0–2ms** andintroduces delay inboth wet anddry paths. It is not a published total round-trip latency. Instrument/Line Input Level optimizes the detector for pre-/post-amp signals;this is not an extra physical input orautomatic global volume. Other categories still need full model-specific reconciliation. No download ordevice operation.

### FM3 — IR transfer and backup scope, checked2026-10-31

[Own7.x manual,pp2,111,118](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),expressly covering MKII Turbo: user cab banks and presets are **separate from SYSTEM backups**. SYSTEM contains SETUP/FC settings; restoring it does not overwrite user cabs. Manage Cabs in FM3-Edit supports import/reordering and requires SAVE. These are documented workflows; no import,backup,restore or device operation performed. The broad format list and more specific.syx transfer chapter above remain separately qualified;IR loading does not prove native NAM or amp capture.

### FM3 — looper scope, checked2026-10-31

[Own7.x manual,p122](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) requires a Looper block in the preset for its controller layout. A Looper footswitch layout alone does not add the audio block. [Manufacturer Blocks Guide,June2023,pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) supplies the revision-qualified120s maximum above; current speed/quality mapping,preset-change continuity andpower-cycle retention remain unverified. Global-output attenuation is conditionally inferred for loops routed through Out1 above;this does not cover every routing. No audio/device test or download.

### Separate IDR asking-price evidence

| Condition / access | Amount | Exact seller / item and qualifications |
|---|---:|---|
| Indonesian retailer; condition unverified; sold-out product page, checked2026-11-01 | **Rp25.300.000** | [Nafiri exact FM3 MKII Turbo hardware page](https://nafiriguitar.com/id/products/fractal-fm3-mkii-turbo-amp-modeler-fx-processor) explicitly says **Habis**,with Rp27.000.000 crossed out. Its [ready-stock collection](https://nafiriguitar.com/id/collections/all-ready-stock-collections?page=7) lists the same price without an item-level stock confirmation. Product-page sold-out status takes precedence over collection naming;not a live purchasable lower bound. Seller’s Kelapa Gading,Jakarta Utara location comes from its site footer. Condition,firmware,bundle,warranty,tax andcheckout total unverified;shipping calculated at checkout. Non-Shopee retail evidence;no voucher subtraction. |
| Indonesian retailer; condition unverified; availability conflict, checked2026-11-01 | **Rp27.200.000** | [Melodia exact FM3 Mark II Turbo,SKU FAS-037](https://www.melodiamusik.com/product/fractal-fm3-mark-ii-turbo-amp-modeler-multi-fx-processor/),Rp34.000.000 crossed out. Search copy crawled last month says **Pre-order**,Bali available,BSD unavailable;opened two-month copy says **Tersedia**,Bali/BSD available. Different cached copies do not establish current branch stock or chronology of a stock change. Working condition,new/used,bundle,firmware,warranty,delivery,tax andcheckout total unverified. M-Points are not an applied discount. Non-Shopee ask;retailer’s3kg andolder1,024-IR copy do not replace manufacturer/revision evidence. |
| Condition-unverified indexed preorder | **Rp25.552.000** | [Hurtrock Music Store Bandung,seller11170212/item27200713719](https://shopee.co.id/Fractal-FM3-MKII-Turbo-Amp-Modeler-Multi-FX-i.11170212.27200713719). KotaBandung;three-month index says7day preorder/22July delivery;direct reader returns JavaScript shell. Checked2026-10-17;current stock,new/used,bundle,warranty,variant,voucher unverified. |
| Condition-unverified sold-out indexed ask | **Rp25.552.000** | [HurtrockMusicStore,seller182719800/item55801628505](https://shopee.co.id/Fractal-FM3-MKII-Turbo-Amp-Modeler-Multi-FX-i.182719800.55801628505). KotaBandung;three-month index says **Habis**. Separate seller/item,not independent confirmed stock or sale. |
| Later sold-out voucher snapshot,checked2026-10-31 | **Rp25.502.000** | Same [HurtrockMusicStore182719800/item55801628505](https://shopee.co.id/Fractal-FM3-MKII-Turbo-Amp-Modeler-Multi-FX-i.182719800.55801628505),Bandung; **Habis,Dengan Voucher**. Search last-week snapshot advertisesRp1m spend/Rp50k discount; direct two-month snapshot insteadRp100k/10%. Eligibility/cap/checkout unverified; no further subtraction. EarlierRp25.552.000 observation above remains dated history,not a second unit. Condition,bundle,adapter,warranty and current stock unknown. |
| Additional condition-unverified hardware-title ask,checked2026-10-31 | **Rp32.900.250** | [ikarinistore,seller1653859734/item54450336270](https://shopee.co.id/Fractal-audio-fm-3-fm3-turbo-mkII-amp-modeller-i.1653859734.54450336270),KotaBogor. Two-week cached page titles FM3 Turbo MKII; category is miscellaneous home supplies, seller last active six months earlier and displayed delivery15–16Oct is stale. Condition,variant,bundle,warranty,authenticity and live stock unverified; hardware-title lead only,not verified new/used price or completed sale. |
| Newer sold-out snapshot of existing preorder item,checked2026-10-31 | **Rp25.552.000** | Same [Hurtrock Music Store Bandung11170212/item27200713719](https://shopee.co.id/Fractal-FM3-MKII-Turbo-Amp-Modeler-Multi-FX-i.11170212.27200713719). Last-week search snapshot says **Habis**,7day preorder,estimated27Oct; direct open returns JavaScript shell. Earlier July delivery observation remains historical. No current stock confirmation. |
| Verified new IDR | ? | Retail identity alone does not prove new condition. |
| Verified used IDR | ? | Not established. |

The Rp11.999 Pianeta preset and acrylic covers are not processor prices. Original FM3 seller1435419712/item29175380674 is not silently assigned Turbo specifications. No purchase/authenticity or live-stock verification.

### Sources and remaining work

- [Official FM3 Owner's Manual,7.x](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), listed2023-07-12; cover explicitly includes standard and MKII Turbo. Printed page numbers above. Text read through web reader; no local download or new visual inspection.
- [Current product](https://www.fractalaudio.com/fm3/), [downloads](https://www.fractalaudio.com/fm3-downloads/), and [editor](https://www.fractalaudio.com/fm3-edit/) checked2026-10-17. Firmware packages and software were not downloaded or executed.

Remaining: a complete **firmware13 category/instance census**, current shipping preset occupancy, main/mini display diagonals and touch specifications, exact physical toe-pedal compatibility, dedicated acoustic-simulation evidence, direct-hardware user-IR format/rate/length limits beyond the documented Cab-Lab conversion workflow, native/converted NAM and capture workflows, looper recording-quality basis,capacity atHALF and preset/power-cycle retention, drum-machine evidence, and condition-qualified current Indonesian hardware offers. The **7.x block table, three-voice monophonic Synth, 384 factory-filled locations and revision-qualified 120-second stereo looper are already documented above/below**; their current-firmware equivalence remains qualified. Global analog volume assignment is documented, but numerical endpoints, held-position recall, bypass and complete USB/output coverage remain unresolved. This is a partial record, not a verified-complete model.

### FM3 MKII Turbo — global expression-volume audit (2026-10-28)

[Official firmware7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), cover expressly includes MKII Turbo, printed pp12–13: **MIDI/Remote → Other → Input1/2 or Output1/2 Volume → PEDAL1/2 (EXP/SW TIP)** provides global volume without preset-by-preset assignment. Input control changes gain-dependent behavior; output control includes effect tails. This is separate from per-preset External Controller modifiers.

Linear10–100kΩ pedal, TRS: manual describes tip supply, ring return, sleeve ground. Calibration precedes assignment. Numeric volume endpoints and held-position recall remain unverified. Printed p108 distinguishes Volume Increment/Decrement: these save preset levels and are unsuitable for an expression sweep. The later global-output-coverage row above supplies a conditional headphone/tail/loop routing inference for audio through Out1; bypass and other routing remain unverified. Existing281W×236Dmm fails preferred fit. Onboard preset increment/decrement functions are documented separately from MIDI; default layout uses three preset choices with held bank previous/next. Firmware13 behavior not tested.

### FM3 — pedal sockets, switches and Auto-Engage

Checked2026-10-31: [own7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),expressly covering MKII Turbo,printedpp12–14,70–72,104. Firmware13 behavior and actual pedal wiring remain untested.

| Field | Documented boundary / qualification |
|---|---|
| Expression / socket modes | Each local pedal jack supports **one expression pedal OR one/two switches**,configured in I/O→Pedal. Switch mode exposes TIP and RING sources,with type/polarity settings. This is not simultaneous expression-plus-toe-switch certification on one TRS socket. A separate toe output could be considered as a switch only after exact pedal wiring/connector verification;none is certified here. |
| Expression / Auto-Engage alternative | A block modifier can engage/bypass by controller position or movement speed,with FAST/MEDIUM/SLOW response. Off Value selects the position threshold;the manual illustrates heel-bypass5% and toe-bypass95%. This is block/modifier configuration,not global volume assignment or proof of an independent physical toe switch. |
| Expression / range distinction | Manual’s volume-modifier examples use0.00–10.0 and reversible ranges. These are **per-block modifier examples**,not verified endpoints for MIDI/Remote global Input/Output Volume. That global endpoint/recall gap remains open. |

### FM3 — mini-display appearance and main-screen brightness

Checked **2026-10-31**,[own7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),expressly covering MKII Turbo,printedpp97,109. Firmware13 behavior remains untested.

| Field | Documented setting / qualification |
|---|---|
| Display / mini-screen appearance | **Mini-Display Contrast** adjusts onboard mini-LCD contrast;**Mini-Display + Ring Brightness** jointly sets their master brightness and ring brightness. **Invert Mini Displays** selects light text on a dark background. Numeric ranges/defaults and independent per-strip adjustment are not established here. |
| Display / main-screen control | Utilities→Display has a Brightness slider for the built-in LCD. Do not equate it to the mini-display controls. |
| Display / message timing | Message Hold sets temporary footswitch-message duration on the FM3 main screen or connectedFC display. It is distinct from contrast,brightness and Tap/Hold label selection. |

These settings do not establish strip diagonal,touch or color-pixel specifications. No hardware operation,reset,download or visual inspection.
### FM3 — factory occupancy versus editable capacity

Checked **2026-10-31** against [manufacturer7.x manual,printedp41](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),whose cover expressly includes standard andMKII Turbo.

| Field | Verified scope / qualification |
|---|---|
| Memory / documented factory filling | **First384 locations factory-filled;512 total editable locations**,eight scenes per preset. Any location can be overwritten;factory content is not a separate protected bank added to512. The remaining128 locations are an arithmetic difference,not an independently inspected blank-state guarantee. This resolves the earlier factory-subset unknown for this manual revision. |
| Memory / current replacement package | [Current downloads page](https://www.fractalaudio.com/fm3-downloads/) lists a **June4,2025** factory package for firmware10.00+,with banksA/B/C andan ALL BANKS file. The archive was not downloaded orinspected;its actual preset count andcurrent factory-shipping allocation are not independently verified. Firmware13 listing does not establish installed content. |
| Controls / preset-directory sorting | Manualp41 documents numeric directory order by default and **SORT A–Z** via push-knobE. This changes browsing order,not preset addresses,storage capacity orphysical footswitch count. |

No factory restore,download ordevice operation. Analog global-volume endpoints/recall andcurrent firmware-equivalent behavior remain open.


### FM3 — USB clock, selectable routes and level controls

Checked **2026-10-31** against the [manufacturer 7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), whose cover includes MKII Turbo; printed pp26–28,31,102,104,139. Firmware13 equivalence remains untested.

| Field | Documented route / qualification |
|---|---|
| USB / clock and recording | **4×4 USB Audio Class 2.0, fixed 48kHz**. The tutorial records DI through computer Input3 and processed preset audio through Inputs1/2. These are computer channels, not physical input numbers. |
| I/O / digital source selection | **S/PDIF Out Source=Output1,Output2 orInput2**,fixed48kHz. This can select processed output or the alternate input;it is not necessarily a copy of the headphone mix. Global EXP attenuation ofeach selection remains unverified. [Own7.x manual pp24,102](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),cover includes MKII Turbo;checked2026-11-04. |
| I/O / Global EQ digital contradiction | Same manual **p101** first says Out1 Global EQ affects analog outputs only,excluding USB/S/PDIF;the following paragraph instead includes signals routed toUSB/digital outputs. Preserve both statements as a source contradiction,not verified digital EQ coverage. Its master Gain is also distinct from the MIDI/Remote continuous-volume assignment;firmware13 behavior andall-route EXP coverage remain untested. |
| USB / selectable sources | USB3/4 Record Source lists **Input1, Input2, Output2**, while its description mentions only Input1/2. USB1/2 playback selects Out1(default) or Out2; its extracted options line repeats Out2, but the description names both. Preserve these discrepancies. |
| USB / reamp and playback levels | USB3/4 playback selects Input1(default), Out1 or Out2. Reamping also requires Input1 Source=USB3/4. Separate USB1/2 and3/4 playback trims span **−40…+20dB**. The hand-operated OUT1 knob controls computer playback and processed audio. These controls do not establish global EXP attenuation of USB returns. |

Global pedal endpoints, startup recall and bypass coverage remain unresolved. No download or device operation.

### FM3 — global output copying and USB mute boundary

Checked **2026-10-31**, [own7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),printedpp102–103;cover includes MKII Turbo. Current firmware13 behavior was not tested.

| Field | Documented route / qualification |
|---|---|
| Routing / Output2 Copy | Global **Output2 Copy=Output1,Input1 orNone** duplicates processed output or creates an instrument DI. It operates **only when the preset has no Output2 block**. Copying Output1 avoids adding that block to every preset and permits independent physical output knobs/Global EQ. This conditional audio-copy function is distinct from global expression assignment. |
| Routing / mono and mute modes | Output modes include Stereo,SumL+R,CopyL>R;Mute is available only for Output1. **Direct USB audio goes to converters and is unaffected by these modes**,including that Mute setting. Do not call it a universal all-audio mute orinfer global EXP coverage from it. |
| USB / combined Output2 monitoring | Manual explicitly pairs **Output2 Copy=Output1** with **USB1/2 Playback Destination=Output2** to hear preset audio andcomputer playback at Output2. Those are separate routing choices;output-block volume does not by itself certify attenuation ofboth. |

No download, device operation ornew all-preset volume claim.

### FM3 — regional mini-LCD dimensions

Checked **2026-10-31**,[Okada exact FM3 MARK II Turbo page](https://www.okada-web.com/fractal-audio-systems/fm3-mark-ii-turbo). This is regional distributor evidence,not a newly verified manufacturer dimensional drawing orphysical measurement.

| Field | Published regional claim / qualification |
|---|---|
| Display / mini-LCD dimensions | MKII **50.0×17.5mm (1.9×0.7in)** versus original **36.0×12.5mm (1.4×0.5in)**;character height **9.2mm versus4.6mm**. Two axes,not a diagonal;active area,color andtouch remain unverified. Exact FM3 evidence,not FM9 specifications transferred by similarity. |

The page also says body size/weight are unchanged,consistent with preserved manufacturer evidence. Its older editor OS claims are not adopted over the current manufacturer editor listing. No download,visual measurement orhardware operation.


### FM3 — firmware12 user-IR reduction and MKII LCD contrast

Checked **2026-10-31** in the [manufacturer-authored release-history PDF reproduction](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),37pages,FM3title and13.00 July16,2026 heading matching the [own downloads listing](https://www.fractalaudio.com/fm3-downloads/). Original PDF text,not the mirror’s generated summary.

| Field | Revision-qualified correction |
|---|---|
| IR / capacity change | **12.0,January19,2026,PDFp3:1024→512 user slots** to accommodate DynaCabs1.09. Updating removes slots513–1024 andtheir contents;the notes require prior backup. Historical7.x/product1024 evidence remains,not a current-capacity guarantee. Installed contents untested. |
| Display / MarkII contrast | Same12.0 section,PDFp5: finer mini-LCD contrast adjustment and**50% default for FM3 MarkII**. Numeric adjustment endpoints remain unknown;do not borrow FM9’s60% default. |

No firmware,manual orsoftware saved locally;no update,backup ordevice operation performed. Global pedal endpoints/recall remain unresolved.
### FM3 — firmware13 named additions and bass tracking

Checked **2026-10-31** in the [original FM3 release-history PDF](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),identity established above;PDFpp1–4.

| Field | Revision-qualified finding |
|---|---|
| Categories /13.00 additions | **Five new amps:** Brit JVM Crunch Green/Orange/Red,PVH6160 Block Clean,Deluxe Tweed Normal. Existing Deluxe Tweed becomes Bright,a rename rather than sixth addition. **Swedish Metal Drive** added. |
| Categories /13.00 Chorus | **Nine new choices:** Japan CE-1 Chorus,Japan CE-1 Vibrato,Japan CH-1,MX234,Small Copy,Japan CE-2 Bass,Vibrato,Rockguy,MX134 Stereo. Japan CE-2 is remastered,not a tenth new choice. This updates the historical7.x census without claiming a complete current total. |
| Synth /12.0 tracking | Synth andRing Mod gain Guitar/Bass Tracking Mode;Bass shifts detection down an octave to approximatelyF♯0. This does not establish polyphonic oscillator synthesis. |

Installed firmware andcomplete current choice/instance census remain unverified. No download ordevice operation.

### FM3 — gapless-switching prerequisites

Checked **2026-10-31** in the [original FM3 release-history PDF](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),identity established above;PDFpp13,15.

| Field | Revision-qualified behavior |
|---|---|
| Live / gapless preset switching | **8.0,April29,2024:** Global Settings→Config→Gapless Changes offers Off,Channel & Scene,All. For gapless presets,use **All**,set**Spillover=All**,and save presets under8.x ornewer. Such saves become incompatible with earlier firmware. |
| Display / older-preset indicator | **9.01,October11,2024** adds inverted preset-number text on the large-font Home screen when a preset was created under older firmware. Re-save under the **currently running firmware** for Gapless Changes–All compatibility;current-version presets also generally load faster. This refines the8.x threshold. |

These documented prerequisites supersede the profile’s older switching unknown,not its7.x tail-routing qualifications. They do not prove persistent loops,global pedal position recall,universal tail continuity ormeasured zero latency. Installed behavior untested;no download ordevice operation.

### FM3 — firmware12 named effects and DynaCabs

Checked **2026-10-31** in the [manufacturer-authored FM3 release history](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf), **12.0,2026-01-19**,PDFpp3–4. The13.00 heading matches the current manufacturer download listing;this uses original PDF text,not generated summaries.

| Field | Exact-model additions / qualification |
|---|---|
| Category choices / firmware12 bass drives | **Four:** PI Fuzz–Bass;NoAmp Bass DI;NoAmp Bass Pre;Royal Bass DI. NoAmp Bass Pre excludes modeled speaker emulation,for Cabinet-block use orboosting an Amp. DI model names do not add hardware connectors. |
| Category choices / firmware12 other models | Amp **Deluxe6G3**;compressor **Citrus Juicer**;Graphic EQ **7 Band Pedal,7 Band Bass Pedal**;Delay **Surround Delay**. These choices do not increase simultaneous block ceilings. |
| IR / firmware12 DynaCab additions | **Four:**1×12 Scholz;1×8 Princetone;1×12 Black Magick;8×10 SV Bass. Scholz is a subset of the separately sold West Coast Classic pack,not the whole paid pack. This is included cabinet content,not four user slots oramp captures. |

The earlier documented512-user-IR reduction remains in force from12.0. Named additions are not a complete current category census orproof of installed content. No download,update ordevice test.


### FM3 — recommended EV-1 connection and separate audio-volume mode

Checked **2026-10-31**. [Own7.x FM3 manual,p104](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) explicitly recommends EV-1/EV-2;its cover includes MKII Turbo. [Manufacturer EV-1 guide,p1](https://www.fractalaudio.com/downloads/manuals/ev-1/EV-1_Product-Guide.PDF),listedFebruary17,2015 by the [current EV page](https://www.fractalaudio.com/p-ev1-expression-pedal-volume-pedal/),provides exact EV-1 electrical details.

| Field | Supported connection / qualification |
|---|---|
| Expression / recommended EV-1 | **100kΩ linear**,EXPRESSION output→FM3 PEDAL using **¼-inch TRS-to-TRS**;calibrate using the FM3 procedure. A TS guitar cable does not substitute. This is a documented compatible pedal,not a hardware test orproof of global-volume endpoints/position recall. |
| Expression / separate EV-1 audio path | EV-1 IN/OUT uses a separate **500kΩ audio-taper** volume circuit with TS audio cables. The guide says not to use expression and audio-volume functions simultaneously because ground loops can occur. This audio path is not FM3’s analog control input orproof of processor headphone/tail/loop attenuation. |

EV-1 remains an accessory,outside processor counts. No local download orpedal operation.

### FM3 — footswitch timing and stopped-loop Undo

Checked **2026-10-31**. [Own7.x manual,printedpp79–80](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),cover expressly including MKII Turbo;not a firmware13 hardware test.

| Field | Documented behavior / qualification |
|---|---|
| Controls / Tap-Hold timing | Tap fires **on press when no Hold function exists**,but **on release when a Hold function is assigned**,provided release precedes the timeout. Hold fires at the timeout without firing Tap. Default **0.50seconds** is adjustable in FC Controllers→Config;an optional release-triggered Hold mode is also documented. LCD Tap/Hold labels alone do not establish identical action timing. |
| Looper / factory layout | Layout5 first view: **Record,Play/Stop,Undo**;second view: **Once,Reverse,Half Speed**. Left/right Holds change views;middle Hold opens Master Layout Menu. These are factory assignments,not additional switches orguarantees of an unchanged user layout. |

[Manufacturer June2023 Blocks Guide,pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicitly naming FM3,adds this state-dependent distinction:

| Field | Looper-state boundary |
|---|---|
| Looper / Undo anderase | **Undo while stopped clears all loop data**. During playback it removes the latest layer;another Undo restores it. Separate Erase is available only while stopped. Do not treat Undo as harmless layer removal in every state. |

Preset/power-cycle retention,current firmware equivalence andglobal EXP endpoints remain unresolved. No download,device operation orvisual inspection.

### FM3 — tuner mute placement and footswitch indication

Checked **2026-11-01**, [own 7.x manual, printed pp93,96](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), cover expressly including MKII Turbo. Tuner Mute offers **Off/Input/Output**: Input mutes at the noise gate and allows tails; Output silences tails; Off passes audio. This documents tuner behavior, not global expression attenuation during bypass, USB playback or every routing.

**A4 calibration 430–450Hz**, default440; Downtune0–4 semitones also transposes blocks using pitch information when active. Per-string offsets are±25cents. **Footswitch Tuner Mode** can make the first three footswitches visually assist tuning; it does not add displays. Current firmware13 equivalence remains untested. No download or device operation.


### FM3 — firmware-qualified pedal startup and activity sensing

Checked **2026-11-01** in the [manufacturer FM3 release-history reproduction](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),identity and13.00 heading established above;PDFpp6–7,12–13,33. Original release text only.

| Field | Revision-qualified finding |
|---|---|
| Expression / global-volume initialization | **3.02,2021-03-10:** fixes expression-pedal initialization of global Input/Output Volume in MIDI/Remote→Other. This predates MKII;it is firmware-history evidence,not a test of MKII startup position,disconnect behavior orpreset-change recall. |
| Expression / activity sensing | **9.01,2024-10-11:** adds pedal/controller activity sensing to prevent Auto-Engage activating blocks when the controller is absent. **11.0,2025-10-01:** corrects startup sensing for certain External-controller configurations andstartup modifiers usingFC pedals;also reduces rear-pedal filtering for faster motion response. Missing-controller Auto-Engage protection is not a specified global-volume fallback. |

Numeric global-volume endpoints,current installed behavior andbypass/USB attenuation remain unverified. These fixes do not justify treating MIDI-only Initial Value as analog-pedal recall. No download,firmware update orhardware test.


### FM3 — input-through versus output-mute bypass

Checked **2026-11-01**, [manufacturer Blocks Guide,June2023,pp4–6](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicitly including FM3. This is block behavior,not a newly established whole-unit bypass mode orfirmware13 hardware test.

| Field | Documented boundary / qualification |
|---|---|
| Routing / Input block bypass | Fixed **THRU**:the bypassed block passes its grid input like a shunt;an engaged Input block instead discards grid input. This is not analog relay bypass. |
| Routing / Output block bypass | Fixed **MUTE**:bypassing silences the corresponding output andthe onward grid signal. Do not transfer the Input block’s THRU behavior to Output. |
| Expression / remaining coverage | This narrows the meaning of block bypass;it does not specify global pedal attenuation while bypassed. Direct USB playback remains separately routed,so output-block mute does not certify universal headphone/USB silence. |

No download ordevice operation. Global-volume numeric endpoints andanalog held-position recall remain unresolved.

### FM3 MKII Turbo — local pedal and switch socket modes

Checked **2026-11-01**, [own 7.x manual, printed pp12,14,104](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), explicitly covering MKII Turbo. Each rear pedal port selects **one expression pedal, one tip switch, or two tip/ring switches**. These are alternative modes; simultaneous expression plus toe switching on one socket is not established. A separately wired toe switch could use the other port only if its electrical type matches; no specific toe-pedal model is certified here.

Expression requires **10–100kΩ linear resistance and TRS cable**. Calibration: select Calibrate, ENTER, move through the full range several times, ENTER again. Calibration alone does not assign global volume or establish endpoints/recall.

Single switches connect tip–sleeve; dual switches add ring–sleeve. One-switch mode disables the ring source. Switches need no calibration; Follow Hardware preserves physical behavior, while Virtual Toggle turns momentary actions into alternating states. Normal assumes momentary-make; Reverse accommodates momentary-break. Current firmware13 behavior remains untested.

### FM3 MKII Turbo — 13.00 preset-recall and routing qualifications

Checked **2026-11-01**. The [manufacturer listing](https://www.fractalaudio.com/fm3-downloads/) still pairs the **July12,2023 owner’s manual7.x** with **firmware13.0,July16,2026**,expressly supporting Original andMarkII Turbo. The [qualified manufacturer release-note reproduction](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),PDFpp1–2,matches that heading. Original document text,not host summaries.

| Field | 13.00 behavior / boundary |
|---|---|
| Expression / modifier recall | **Invalid orduplicate modifiers are removed during preset recall**. This concerns preset modifier validity,not specified retention of a directly connected pedal’s position,global-volume endpoints orautomatic all-preset assignment. |
| Processing / existing-preset sound | Amp modeling updates automatically update existing presets;several corrected control tapers require audition/adjustment. Notes recommend a soft reset for remastered PVH6160,PVH6160+Lead and5153Red models to load new defaults. This documents a recommendation,not an operation performed here orproof of bit-identical preset sound after update. |
| Pitch / firmware13 detection | **13.00,July16,2026,PDFp2:** pitch-tracking upper range increased to approximately **2,500Hz**,with improved low-frequency shifting. This supersedes the historical12.0 detector-range description for this release; it is not measured tracking quality,latency orpolyphonic synth support. |
| Processing / Plex controls | Same13.00 page: **Plex Master Pitch** now affects pitch only;**Master Detune** remains independent. This separates two controls within the existing block,not new block instances orinput-note polyphony. |
| Processing / gate timing | Same13.00 PDFp1: Input Gate andGate block permit Attack down to **0.1ms**. The notes warn that excessively short Attack/Release can distort. This is a parameter minimum,not end-to-end processing latency. |
| Routing / Mixer alignment | Mixer adds per-signal **micro delays up to64samples** for phase/latency alignment in parallel routes. These are alignment controls,not audible echo algorithms,extra physical outputs oradditional simultaneous blocks. |

No local download,installation,reset,device operation oraudio test. The7.x global-volume procedure remains documented;current endpoints,held-position recall,bypass andevery-route coverage remain unverified.

### FM3 MKII Turbo — Cab-Lab 4 conversion and User Cab storage

Checked **2026-11-01** in the [manufacturer Cab-Lab 4 manual](https://www.fractalaudio.com/downloads/manuals/cab-lab/4p0/Cab-Lab-4-Manual.pdf), **v1.01, October 30, 2025, pp2,12–13**. It names FM3; MKII-specific firmware minima are unstated.

| Field | Documented workflow / limit |
|---|---|
| IR / computer conversion | Wav2Syx accepts **mono, deconvolved WAV at any sample rate or bit depth**. Standard creates .syx; UltraRes creates .syx plus .ir, importable through FM3-Edit. These are converter inputs, not universal direct hardware formats; length limits remain unresolved. |
| IR / newer .ir workflow | Page12 explicitly permits .ir import like .syx through FM3-Edit. This supplements the older 7.x manual’s Cab-Lab remix description; do not erase that revision distinction. |
| Memory / User Cab versus preset | Sending a mix to a numbered User Cab retains it until overwritten/removed. Presets must select that IR in their Cab blocks; library storage does not update every preset automatically. |
| Editor / standalone versus plugin | Standalone can send mixes to FM3. Plugin exports files without connecting directly to hardware. The IR Capture utility names **Axe-Fx III**, not FM3; this does not establish FM3 onboard capture or NAM. |

No download, installation, conversion or hardware operation.

### FM3 — November guide Megatap and Mixer limits

Checked **2026-11-03**,[manufacturer November2026 Blocks Guide,printedpp57–59](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM3-specific exceptions areexplicit;MKII-specific firmware minima andinstalled behavior remain untested. Earlier reference-type counts remain separately qualified.

| Field | Documented FM3 limit / distinction |
|---|---|
| Processing / Megatap | **1–64 taps**,not the generic128-tap maximum;**four-second delay line** andup to**one-second predelay**. Tap count anddelay duration describe one algorithm,not64 simultaneous blocks oradditional menu choices. Its built-in envelope follower controls effect input gain;this is automatic swell processing,not global analog expression volume. |
| Routing / Mixer inputs | **Four stereo inputs onFM3**,hard-wired tothe four grid rows immediately before theblock;empty rows retain their row numbers. Each row hasgain0–100% andbalance;output canremain stereo orsum mono. **Mixer cannot be bypassed**. These are internal grid channels,not four physical stereo input pairs. The previously recorded64-sample alignment delays remain separate. |

### FM3 — Synth tracking modes and generator boundary

Checked **2026-11-03** in the [manufacturer November2026 Blocks Guide,printedpp3,102](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The comparison table explicitly includes FM3 with one Synth instance; MKII-specific firmware minimum is unstated.

The Synth remains **three-oscillator,monophonic**. Each voice independently selects **OFF** tracking (manual frequency andlevel), **ENV ONLY** (manual frequency,input-envelope level), **PITCH+ENV** (input pitch andenvelope), or **QUANTIZE** (pitch/envelope with nearest-note snapping). Tracking-mode names do not establish polyphonic input.

Waveform choices are sine,triangle,square,sawtooth,random,white noise,pink noise,or oscillator Off;these are choices per voice,not eight simultaneous voices. Individual oscillators have filtering,pan andlevel;detune is±50cents. This distinguishes generated/noise tones from tracked synthesis andresonant filtering. It doesnot certify tracking quality,latency,current installed firmware orarbitrary simultaneous DSP combinations. No download,device operation oraudio test.

### FM3 MKII Turbo — November looper speed and recording controls

Checked **2026-11-03**, [manufacturer Blocks Guide,November2026,printedpp55–56](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),which explicitly names FM3. This updates the reference edition beyond the retained June2023 evidence;the shared guide doesnot establish the feature-introduction version orinstalled firmware. Only this model record isupdated here.

| Field | Documented behavior / qualification |
|---|---|
| Looper / speed and pitch | The guide reaffirms **stereo,120seconds maximum forFM3**. **Speed FULL/HALF** changes playback;HALF is **one octave lower**,not pitch-preserving time stretch. It doesnot specify a doubled recording capacity atHALF orrecording-quality mode. |
| Looper / length and record action | **Max Loop Time** sets the recording limit;reaching it invokes **Record 2nd Press** behavior:Overdub,Play orStop. **Loop Quantize** constrains loop length towhole beats. This doesnot establish continuous retiming ofalready-recorded material when tempo changes. |
| Looper / retained-layer decay | **Overdub Level** attenuates existing material relative tonew overdubs;**0dB** preserves old-layer level,but accumulated layers may clip. Playback andDry Level are separate;output Low/High Cut filters do not alter recorded material. |

Preset-change continuity,power-cycle retention,physical-pedal recall andall-route expression attenuation remain unverified. No audio recorded,device connected orfiles downloaded.

### FM3 MKII Turbo — stand-in switch pointers and display access

Checked **2026-11-04** in the [manufacturer7.x manual,printedp88](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),cover explicitly including Standard andMKII Turbo. The [current download index](https://www.fractalaudio.com/fm3-downloads/) still pairs that manual with13.0 firmware;this does not certify unchanged firmware13 behavior.

- A **Stand-In** external switch selects a **Layout and Switch** to remote-control. It follows that programmed switch’s Tap/Hold andper-preset functions;editing the target changes the stand-in action too. It is a pointer,not an independent copied assignment.
- The manual distinguishes this from ordinary external modifier/global-function assignments,which lack the same press-and-hold,bank/layout/tuner capabilities. Local jack configuration still determines which tip/ring sources exist;the feature does not add expression sockets,physical mini LCDs oruniversal volume assignment.

Use the existing socket/wiring qualifications above. Actual display feedback at an external switch,current installed behavior anddefault factory mappings remain untested. No local download,controller transmission ordevice operation.

### FM3 MKII Turbo — named pitch types and note-handling source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,76–86](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), explicit FM3 column: **one Pitch block**, CPU permitting. This is reference availability, not a firmware13 installed-library certification.

**16 types:** Dual Detune; Dual Detune Delay; Quad Detune; Dual Chromatic; Quad Chromatic; Quad Chromatic Delay; Dual Diatonic; Quad Diatonic; Quad Diatonic Delay; Custom Shifter; Arpeggiator; Classic Whammy; Advanced Whammy; Octave Divider; Crystal Echoes; Virtual Capo.

Chromatic shifting offers Notes/Chords optimization; Virtual Capo is polyphonic,±24semitones. Diatonic types are monophonic; Octave Divider expects single notes and produces−1/−2octaves. Whammy supports Notes/Chords selection; Advanced sets endpoints within±24semitones. Arpeggiator sequences intelligent shifts across up to16steps from a single note. Crystal Echoes slices/reverses audio; Detune and Crystal do not use the pitch detector. Stereo channels and generated voices do not establish Synth input polyphony. Introduction versions, tracking quality and measured latency remain unresolved.

### FM3 MKII Turbo — named Chorus and Phaser source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,25–26,73–75](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Explicit FM3 ceilings: **two Chorus/two Phaser**, CPU permitting; not guaranteed simultaneous combinations or installed-firmware certification.

**Chorus27:** Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Japan CE-2; Warm Stereo; 80’S Style; Triangle Chorus; 8-Voice Stereo; Tape Chorus; Dimension 1; Dimension 2; Dimension 3; 4-Voice Analog; 8-Voice Analog; Stereo Tri-Chorus; Dual Chorus; Tape Flanger; Japan CE-1 Chorus; Japan CE-1 Vibrato; Japan CH-1; MX234; Small Copy; Japan CE-2 Bass; Vibrato; Rockguy; MX134 Stereo. Dimension1/2/3 are expanded selections; Tape Flanger belongs here.

**Phaser19:** Digital Mono; Digital Stereo; Script 45; Script 90; Block 90; Classic Vibe; Stereo 8-Stage; Barber Pole; Stripe 90; Naughty Rock; FAS Vibe; Treadle Phaser; Virtuoso Phaser; Borg Phaser; Ultra-Super-Mega Phaser; Mutated Twin-Phaser; Modern Vibe; Hoodoo Vibe; RT Vibe.

Chorus voices are delayed copies, not synth notes; more than two forces Sine LFO. Phaser stages2–12 do not add types. LFO Quantize provides stepped modulation, not sampled-instrument synthesis. Minimum firmware and measured behavior remain unresolved; older inventories and firmware13 additions stay preserved.

### FM3 MKII Turbo — named Filter and Wah source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,45–47,110](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Explicit FM3 ceilings: **four Filter/two Wah** blocks, CPU permitting. Older inventories retain their revision scope.

**Filter20:** All-Pass; Auto-Wah; Band-Pass; Envelope Filter; Feedback Comb; Feedforward Comb; High-Pass; High-Shelf; High-Shelf 2; Ladder Filter; Low-Pass; Low-Shelf; Low-Shelf 2; Notch; Null; Peaking; Peaking 2; Tilt EQ; Touch-Ladder; Touch-Wah.

**Wah9:** FAS Wah; Clyde; Cry Babe; VX846; Color-Tone; Funk Wah; Mortal; VX845; Paragon.

Envelope Filter reacts to attacks; Touch-Wah follows level/decay; Auto-Wah follows an LFO. Touch-Ladder uses envelope control, while Ladder resonance can self-oscillate; neither establishes pitch tracking or polyphonic synthesis. Null preserves frequency response while allowing gain/phase/pan adjustments.

Wah Control can use a pedal, LFO or manual setting. Minimum/Maximum Frequency set its tone sweep, not amplitude endpoints. Control Taper describes response, not physical pedal wiring. Firmware minima, installed contents and measured behavior remain unverified.

### FM3 MKII Turbo — named Flanger and Delay hold source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,32–33,48–50](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Explicit FM3 Flanger ceiling: **two blocks**, CPU permitting. Existing Delay exclusions and8-second Mono Delay limit remain separately documented.

**Flanger31:** Analog Mono; Analog Stereo; BBF-2; Binary Flange; Cancel Flange; Count of Flanging; Cuda Flange; D/AD 185; Deluxe Mystery; Digital Mono; Digital Stereo; Electric Mystery; FAS Flanger; Harmonoflange; Hemisflange; Lofty Flange; Manual Thru-Zero Flanger; Melodic Flange; MXF-117; Pop Flanger; Scion Stereo Flange; Spirit Flange; Starship Flanger; Step Flanger; Stereo Jet; Thru-Zero; Trippy Flanger; Tubular; Vowel Flanger; Zero Flanger; 80’s Rack Flanger.

Flanger feedback−100…+100 can self-oscillate; this is not pitch-tracking synthesis. LFO Quantize supplies stepped modulation. LFO Bypass Reset defaults Off, allowing free-running modulation while bypassed.

The Delay chapter’s **Repeat Stack/Hold**,where offered, closes input for HOLD and retains input for STACK layering. Feedback100% keeps the captured buffer repeating; lower values decay. This does not establish separate looper storage, global volume coverage or unconditional preset continuity. Installed behavior and minimum firmware remain unverified.

### FM3 MKII Turbo — Formant, Resonator and Ring Mod source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,51,92,97](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM3 ceilings: **two Formant, two Resonator, one Ring Mod**, CPU permitting. Minimum firmware/installed behavior unverified.

- **Formant:** stereo vowel filtering, morphing Start/Middle/End under pedal/LFO control. Ten vowel choices: AAA, EEE, III, OHH, OOO, EHH, AHH, AWW, UHH, ERR; not ten synth engines or microphone analysis.
- **Resonator:** four parallel feedback delays form tuned comb filters. MANUAL sets100–10,000Hz; CHORDAL offers major, major6, dominant7, major7, minor, minor6, minor7, diminished, augmented. Chordal resonance does not establish input-chord tracking. Stereo feeds left to1/2 and right to3/4.
- **Ring Mod:** CLASSIC, SSB UPPER, SSB LOWER. Oscillator2–2,000Hz with0.25–4× multiplier; optional Pitch Tracking follows input notes. Bass mode lowers detection approximately toF♯0, separately firmware12-qualified above. Sideband selection differs from note transposition or a dedicated synth engine; input-note polyphony remains unverified.


### FM3 MKII Turbo — named Plex Delay source details

Checked2026-11-04 against the [November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp3,87–90. FM3: **45 choices, one block**, CPU permitting; not an installed-firmware census or feature-introduction date. The older44-choice table remains historical evidence.

- Five core types: **Plex Delay; Plex Detune; Plex Shift; Plex Verb; Shimmer Verb**.
- Forty variants: Ambient Depths; Bronze Harps; Cacophonizer; Celestial Shimmer; Critters; Dancing Detune; Delay Swell; Demi-Semi Delay; Detuned Space; Detuned Space 2; Discrete Echoes; Dissolving 16ths; Echo Hall; Econo Shimmer; Econo Shimmer 2; Ganymede; Gnome Shifter; Gold Harps; Golden Delay; Golden Detune; Golden Shimmer; Granular Echoes; Gritty Shimmer; Helium Shimmer; Intrigue; Lunar Detuner; Melting Delays; Mod Wash; Occult Verb 1; Occult Verb 2; Ping-Pong Reverse; Plex Tape Echoes; Reverse Oct 4; Reverse Oct 8; Reverse Plex; Sample/Hold Delay; Scintillation; Sirocco; Subtone Shimmer; The Cytherians.
- Plex Delay has no pitch processing; Detune offers±50cents/voice, Shift±24semitones/voice plus detune. Eight internal delay lines are not eight blocks or input-note polyphony. More lines increase CPU.
- **HOLD** closes input; **STACK** admits layers into the sustained tail. This does not establish saved loops or unconditional preset continuity. Reverse changes individual granules while retaining their sequence; it is not whole-phrase reversal.


### FM3 MKII Turbo — named Multi-Delay source details

Checked2026-11-04: [November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp3,62–68. **39 choices; one FM3 block**, CPU permitting. Historical34 retained; installed equivalence/introduction versions unverified.

- Six core types: **Quad-Tap Delay; Quad Parallel Delay; Quad Series Delay; Quad Diffusor; Quad Tape Delay; Quad Tap Band Delay**.
- Thirty-three variants: 1210; A.H. Clean Long; A.H. Clean Short; A.H. Lead Long; A.H. Lead Short; A.H. Swell Long; A.H. Swell Short; Aerosol; Ambient Quad Tape; Ambient Tape Delay; Aurora Delay; Camera Obscura; Centaurus X-3; Circular Delays; Comb Filter Delay; Dub Echo; Filtered Mod Band Delay; Kilimanjaro; L-C-R-C; Matterhorn; MD Chorus; Mono Diffuser; PCM Circular; PCM Pan; Pealing Bells; Quad Chorus; Rhythmic Bands; Shadows Taps; Space Tape; Stereo Shadows; Strange Things; Swing Ping; Ya-Ya Delay.
- Parallel/Series offer comb filters and ring modulation; Band Delay puts bandpass filters outside feedback. Quad Tape omits individual chorus. These internal processors are not additional blocks or tracking synths.
- Four taps do not establish input-note polyphony. VP4-specific variants are not transferred.


### FM3 MKII Turbo — Reverb exclusions and rhythmic processing source details

Checked2026-11-04 against the [November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp3,93–96,103–104,106–107. Instance ceilings remain CPU-limited; installed equivalence/introduction versions unverified. Older counts remain preserved.

- **Reverb:79 choices/one FM3 block**; chapter names nine families, not79 individual types: Chamber, Cloud, Echo, Hall, Huge, Plate, Room, SFX, Spring. **FM3 Reverb has no integrated pitch shifting**; some types consequently differ from other products. HOLD closes input; STACK layers new input into the sustained tail. Neither proves persistent loops or unconditional preset continuity.
- **Tremolo:seven choices/two FM3 blocks**: Tremolo, Bias Trem, Harmonic Trem, Optical Trem 1, Optical Trem 2, Neon Trem, Panner. Trigger Threshold restarts the cycle from playing; OFF free-runs. Modulation is not tracking synthesis.
- **Ten-Tap:two choices/one FM3 block**: Ten-Tap Delay; Rhythm Tap Delay. Ten-Tap controls1–10 echoes through Decay/individual levels; Rhythm Tap instead permits custom timing and whole-pattern feedback. These are delay patterns, not saved audio loops.


### FM3 MKII Turbo — Gate, Enhancer and Graphic EQ source details

Checked2026-11-04: [November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp3,44,52–53. FM3 permits **two instances each**, CPU permitting. Reference inventories do not establish installed contents or introduction versions; historical counts remain preserved.

- **Gate/Expander:four choices**—Classic Expander, Classic Gate, Modern Expander, Modern Gate. Modern Gate can produce swells; sidechain filters affect detection, not output tone. Gate Hold is an open-gate duration, not audio freeze.
- **Enhancer:three choices**—Modern Enhancer, Classic Enhancer, Stereoizer. Classic delays the right channel0–20ms and may cause cancellation when summed to mono; Modern uses frequency separation, while Stereoizer distributes frequency bands. Stereo widening does not establish synthesis.
- **Graphic EQ:18 headline choices;16 configurations explained**:10/8/7/5-band each Constant/Variable Q (eight), passive Mark5-band/5-band/4-band/3-band plus3-band Console and4-Band JMPre-1 (six),7 Band Pedal and7 Band Bass Pedal (two). Two remaining choices are unverified; do not invent labels from other products.


### FM3 MKII Turbo — Drive inventory and lo-fi source details

Checked2026-11-04 against the [November2026 manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),pp3,39–42. The **FM3 column permits two Drive blocks**, CPU permitting. The shared chapter reconciles **87 choices:21+42+24**, expanding Timothy Up/Down/Mid into three selections. [Full shared named list](#fm9-mkii-turbo--named-drive-inventory-source-details) is indexed under FM9 elsewhere in this document; only the names are reused here, **not FM9’s three-instance ceiling**. This is direct shared-guide evidence, not sibling-model inference. Older63+ inventory remains historical; installed equivalence and introduction versions remain unverified.

**Bit Crusher**, **Bit Reduce** and **Sample Rate** establish lo-fi processing. Bit Reduce subtracts from24-bit processing resolution:20 gives4-bit audio; Sample Rate adds intentional aliasing. These are effect controls, not hardware-converter specifications or synthesis. **Shimmer Drive** is a boost, not proof of shimmer reverb. **NoAmp Bass Pre** removes the modeled speaker emulation of NoAmp Bass DI; neither adds a hardware DI connector.

### FM3 MKII Turbo — Home preview and Performance Page persistence

Checked **2026-11-04** in the [manufacturer7.x manual, printedpp4,125–126](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf). Its cover explicitly includes MKII Turbo; firmware13 behavior remains untested.

| Field | Revision-qualified operation |
|---|---|
| Display / large-font preset preview | **7.x/MKII:** turn B for Home zoom. VALUE previews presets as dim text; **ENTER loads**. During preview,NAV left/right steps±1 anddown/up±10;after loading,NAV changes Scenes. Displayed preview is not a loaded preset. |
| Display / Performance Page controls | **7.x/MKII:** Perform-GBL andPerform-PP each provide **ten control slots**,five per knob row. Pages remain displayed through preset/Scene changes. These are main-screen controls,not extra footswitches ormini LCDs. |
| Editor / Performance Page assignments | **7.x/MKII:** configure pages in **FM3-Edit**. Global-page assignments persist without Store;per-preset page assignments require saving that preset. This describes page configuration,not automatic saving of parameter values. |
| Memory / Performance Page parameter edits | **7.x/MKII:** controls alias the underlying block parameters. Store the preset to retain value edits;changing presets without saving discards them. A global page keeps common control assignments,not common parameter values across presets or global analog-volume assignment. |

Existing MIDI/Remote global-volume roles remain separately documented. This text-only check establishes no new pedal-position recall,attenuation endpoint,strip diagonal/touch specification orcurrent stock. No download ordevice operation.

### FM3 MKII Turbo — converter-pad and Output2 mode boundaries

Checked **2026-11-04**, [manufacturer firmware7.x manual,printedpp102–103](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),cover explicitly includes MarkII Turbo. Current firmware13 behavior andelectrical performance untested.

**Input1 Pad=0,6,12 or18dB** attenuates before A/D conversion andapplies an opposite boost afterward,so the manual describes unchanged heard level. **Input2 Pad=0,10 or18dB** is separately listed;the text doesnot establish identical compensation forInput2. These affect converter headroom,not a global expression assignment.

**Output2 Type** defaults to **UNITY GAIN**,for amplifier-input/analog-DI use;**LINE LEVEL** enables the separate nominal−10dBV/+4dBu setting. **Output2 Boost/Pad=0,6,12 or18dB** is available only inUnity Gain: pre-converter boost pluspost-converter cut preserves level while optimizing noise performance. Higher boost reduces converter headroom. This is not an18dB master boost,pedal range orproof of headphone/USB/looper attenuation.

The web tool explicitly reported that screenshot support is disabled;no visual panel/count verification is claimed. Existing source contradictions,global-volume endpoints/recall andqualified-stock gaps remain. No local download,setting change ordevice operation.

### FM3 MKII Turbo — November Windows driver bundle and editor boundary

Checked **2026-11-05**, exact [FM3 manufacturer downloads page](https://www.fractalaudio.com/fm3-downloads/). The **November4,2026** Windows bundle lists **audio driver6.20 and serial driver1.3**, both required for USB operation on **Windows10 or newer, x86/x64/ARM**. This supersedes the earlier June bundle’s audio6.16 listing without erasing it. No driver change log was inspected; no particular bug fix, latency improvement or USB-channel change is inferred from the version increment.

The separate [FM3-Edit page](https://www.fractalaudio.com/fm3-edit/) still lists **1.07.17,August25,2026**: main Windows build requires10+64-bit, with a separately linked32-bit build and unresolved runtime requirements. Its Windows editor requires both USB audio and serial drivers. Driver ARM support does not establish a native ARM editor build or every host/OS combination. Mac editor minimum remains10.13+.

The downloads page still lists firmware13.0 for Original and Mark II Turbo, and the7.x owner manual. No software, firmware or documents downloaded or run; installed versions and physical behavior remain unverified.

### FM3 MKII Turbo — Rotary, Volume-Pan and internal feedback scope

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, printed pp3,98,100–101,109](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM3 reference ceilings: two Rotary, two Volume/Pan and two matched Send/Return pairs; CPU limits apply. Installed MKII equivalence and introduction firmware remain unverified.

- **Rotary** processes rotating-speaker motion rather than generating organ notes. Rate accepts tempo/modifiers; zero parks rotation. Drum/horn acceleration is separately adjustable.
- **Volume/Pan** offers ordinary volume and Auto-Swell. Threshold/attack/release/hysteresis shape automatic attacks. Volume accepts a modifier; Output Level is separate. Input Select preserves stereo or selects one channel. Bypass can pass or mute audio. This does not establish universal analog-pedal assignment or headphone/tail/loop coverage.
- **Send/Return** pairs route internally, including feedback or extended chains; they are not physical effects-loop jacks or phrase-loop storage. Send1 matches Return1, Send2 matches Return2; both members are required. Send cannot bypass. Return Level controls recirculation separately from Output Level. The manufacturer starts Return Level at zero to avoid unstable feedback.

No preset built or device tested; older revisions, global-volume gaps and Shopee qualifications remain intact.

### FM3 MKII Turbo — Multiband, source selection and Parametric EQ

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide, pp3,60–61,71](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), explicit FM3 column; installed equivalence untested.

- **Multiband Compressor:** one instance; separate low/mid/high dynamics recombine internally. Crossover ranges are50–5000Hz and100–10,000Hz, with12/24dB-per-octave slopes, RMS/Peak detection and band mutes.
- **Multiplexer:** two instances; selects one source rather than blending several. Stereo/Left/Right/Sum modes; no Bypass parameters. Shared-guide row/input/USB numbering is not an FM3 connector census.
- **Parametric EQ:** two instances, five bands each. Shelving, Shelving2, Peaking, Peaking2 and Blocking choices have band restrictions: middle band3 allows only Peaking/Peaking2; Blocking applies to outer bands. Frequency ranges: band1 20–2000Hz;bands2–4 100–10,000Hz;band5 200–20,000Hz. Q0.1–10;gain±20dB;Blocking instead uses6–36dB/octave slopes.

All instance ceilings remain CPU-limited. Band shapes are not extra algorithms or global EQ assignments. Firmware-introduction dates, installed behavior and external volume coverage remain unresolved; older evidence and dated prices are preserved. No download or device operation.

### FM3 MKII Turbo — modifier recall versus global volume

Checked **2026-11-05**, [manufacturer7.x owner manual,printed13,70–71](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),cover explicitly includes MKII Turbo. Current firmware13 behavior untested.

Modifier **Min/Max** restrict the assigned parameter range. The volume example uses **0=silence to10=maximum**,but this is a modifier example,not the undocumented numeric range of MIDI/Remote global Output Volume.

With modifier **PC Reset ON**,a preset loads the parameter value saved in that preset,overriding the external controller until it moves or updates. This documents per-preset modifier recall,not held-position recall for the separate global Input/Output Volume assignments. Do not apply that rule to every controller path.

The global-volume setup separately warns against assigning the same pedal to both Volume and an External Controller. Such a duplicate mapping can control preset parameters as well as global volume; calibration doesnot remove those assignments. Global volume remains documented without individual preset editing;its endpoints and analog-position recall remain unresolved. Existing Shopee offers remain dated/unconfirmed;no new qualified offer found. No downloads ordevice operation.

### FM3 MKII Turbo — reverb quality and wet-path controls

Checked **2026-11-05**, [manufacturer Blocks Guide,November2026,printedpp3,94–96](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM3 has one Reverb instance,CPU permitting. Shared controls below are reference descriptions,not an installed firmware13 orMKII menu test.

- **Quality:** ECONOMY,NORMAL,HIGH,ULTRA-HIGH balance processing complexity against CPU use. These are not four additional reverb algorithms;the passage does not specify FM3’s default orbenchmark CPU percentages.
- **EQ:** its page shapes reverb without changing dry sound. Low/High Cut offer6/12dB-per-octave slopes andresonance Q;separate low/high-mid bands shape the wet spectrum.
- **Ducker:** input above Threshold reduces wet volume by Attenuation;Release controls recovery. Zero Attenuation disables ducking. This is automatic wet-path behavior,not a continuous pedal target orall-output mute.

Retain the FM3-specific exclusion ofintegrated Reverb pitch shifting andthe Plate/Spring parameter exceptions already recorded. No complete79-name census,held-position recall orpreset/power-cycle tail persistence follows. Display specifications andqualified exact-revision Shopee stock remain open;no local download ordevice operation.

### FM3 MKII Turbo — mini-label destinations and bank loading

Checked **2026-11-05**, [manufacturer Footswitch Functions Guide v1.3, April2022, pp2–6,8–9](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf). It explicitly covers FM3 onboard switches and remains linked by the [current FM3 downloads page](https://www.fractalaudio.com/fm3-downloads/). The previously verified7.x owner manual includes MKII Turbo and refers to this guide. Shared-reference behavior is not an installed firmware13 test or physical display specification.

| Field | Documented distinction |
|---|---|
| Display / current and destination | Preset labels can show the current or destination name/number. Name modes show the first ten characters; custom-label capacity is unspecified. A destination label does not mean that preset is loaded. |
| Display / effect-label truncation | Long effect-name formats can hide instance/channel identifiers. Short Name + Channel avoids that name-length problem. This is formatting, not screen resolution. |
| Display / Channel Select ring states | With Smart Bypass, dim can mean another channel or bypass; off means the block is absent. With second-press Off/Previous Channel, off can mean bypass or absence. These rules concern Channel Select, not every switch function. LED color does not establish mini-LCD color. |
| Live / bank selection | None waits for preset selection; First loads the first preset; Current keeps the within-bank position. Global bank size1–12 changes grouping, not capacity. Bank Inc/Dec limits require global enabling and are disabled by default in this guide. |

The fresh Shopee search repeated the three existing exact MKII items; no new condition/stock-qualified offer was established. Gapless switching and global pedal-volume coverage do not follow from these navigation options. Existing prices and qualifications remain intact. No download or device operation.


### FM3 MKII Turbo — Megatap tap patterns and diffusion

Checked **2026-11-06** in the [manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed57–58. Its FM3-specific limits are retained above; the current MKII product links this shared reference. No installed-firmware equivalence is certified.

- **Time Shape:** EXP/LOG, SIGMOID, COSINE or SINE; these are spacing patterns, not four additional effect types. Time Alpha50% spaces taps evenly; lower/higher values progressively shorten/lengthen successive intervals. Time Randomize scatters tap positions.
- **Stereo Spread:** near-zero settings can cancel some taps. At exactly0%, Pan Shape/Pan Alpha determine placement; CONSTANT makes Pan Alpha a left-to-right pan control. This differs from ordinary width controls.
- **Diffusion Mix/Time:** a reverb-like input diffuser thickens the tail and smears transients; LFO Rate/Depth modulate that diffuser. It is not another independent Reverb block or synth engine.
- **Envelope follower:** Threshold/Attack/Release govern effect input gain for swells; this is not all-output or global analog expression volume.

The chapter says **20+ settings** without enumerating names. The earlier22-type comparison headline is not a completed named inventory; do not convert these controls or tap counts into additional algorithms. Existing64-tap/four-second FM3 limits, CPU qualifications and unresolved volume/market fields remain. No local download or device test.

## FM3 original

<!-- firmware-pitch:Fractal Audio::FM3 original begins -->
### Firmware and pitch audit — Fractal Audio FM3 original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2020-02 (manufacturer first shipping month). Manufacturer timeline states FM3 began shipping February 2020, distinct from its April 2019 announcement and July 2023 MKII Turbo launch. Exact first shipment day unverified. [launch 1](https://www.fractalaudio.com/about/) |
| Firmware / latest verification | 13.0 — Latest verified. Current manufacturer downloads explicitly names compatibility with FM3 Original and FM3 Mark II Turbo. November 2026 driver date is separate. No update installation or installed-version check. [firmware 1](https://www.fractalaudio.com/fm3-downloads/) |
| Firmware / release date | 2026-07-16 (day precision) |
| Firmware / release-to-update duration | 6.38–6.45 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo is documented polyphonic, ±24 semitones. Dedicated Pitch also includes detune, chromatic/intelligent/custom harmony, whammy and octave modes; polyphony is mode-specific. Current Blocks Guide permits one Pitch instance for FM3. FM3 Reverb excludes integrated pitch shifting; Plex pitch effects are separate. [pitch 1](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) [pitch 2](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 512 writable preset locations, eight scenes per preset and up to four channels per block; Pitch settings/subtypes can be recalled by channel/scene. Hardware switching not tested. |
| Pitch / DSP resources | One Pitch instance shares the grid/CPU budget; no verified Virtual Capo CPU percentage located. Firmware-7.x manual explicitly covers Standard and Mark II Turbo and specifies approximately 80% maximum load; excess mutes processing and unsafe block insertions are prevented. Original hardware does not acquire the MKII Turbo DSP-capacity increase through firmware. |
| Pitch / qualifications | No measured tracking, latency or CPU benchmark. Manual CPU policy is revision-qualified, not a firmware-13.0 measurement. No VP4/AM4 resource percentages transferred. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fractal Audio company product timeline](https://www.fractalaudio.com/about/) — Original FM3 announced April2019; began shipping February2020. Shipment month used for hardware release. (Manufacturer timeline read).
- [FM3 downloads](https://www.fractalaudio.com/fm3-downloads/) — Firmware13.0 dated July16,2026 explicitly compatible with Original and Mark II Turbo. (Manufacturer current page read).
- [FM3 Owner’s Manual for firmware7.x](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf) — Cover includes Standard and Mark II Turbo. 512 presets, scenes/channels and approximately80% CPU ceiling with muting safeguard. (Manufacturer PDF text read; cover and printedpp2,41,50).
- [Fractal Audio Blocks Guide, November2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — FM3 one Pitch block; polyphonic Virtual Capo ±24 semitones; Reverb pitch exclusion specific to FM3. (Manufacturer original PDF text read, pp3,76–86,95).

<!-- firmware-pitch:Fractal Audio::FM3 original ends -->

<!-- model-images:Fractal Audio::FM3 original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Original FM3 — powered-on top and rear composite**

[![Original FM3 — powered-on top and rear composite](images/fractal-audio-fm3-original-top-6bb696650ac8.jpg)](images/fractal-audio-fm3-original-top-6bb696650ac8.jpg)

[Image source](https://www.fractalaudio.com/fm3-old/). Manufacturer announcement image shows the original FM3 label, smaller illuminated footswitch displays and colored rings. Upper panel is nearly overhead but slightly angled, not a strict straight-down view; that remains pending. The composite also includes its rear panel. It is an early promotional image, not evidence of current firmware or factory contents.

**Original FM3 — rear connections**

[![Original FM3 — rear connections](images/fractal-audio-fm3-mkii-turbo-rear-f80585e2743b.webp)](images/fractal-audio-fm3-mkii-turbo-rear-f80585e2743b.webp)

[Image source](https://www.fractalaudio.com/fm3). Manufacturer FM3 rear image, matching the rear in the original announcement composite; currently also reused on the MKII page. Visible: phones, instrument input, XLR main outputs/ground lift, stereo input2 and output2, two pedal jacks, FASLINK II, USB-A/B, S/PDIF out, MIDI in/out-thru and AC inlet/switch. Small print limits electrical-label detail; no fine ratings inferred.

</details>
<!-- model-images:Fractal Audio::FM3 original ends -->


Admitted **2026-11-01** as an **active partial guitar/bass model**, distinct from MKII Turbo; not fully verified and no ownership assertion. The earlier discovery heading and complete body follow as historical evidence. Their outside-inventory statements describe pre-admission checkpoints. This admission does not settle hardware variants, market availability or remaining specifications.

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Live / environment and ventilation | Standard-covered7.x manual p140: **operation0–50°C;storage−30…70°C;max90% non-condensing humidity**. Onboard fan vents through sides andbottom;keep vents clear. Ratings,not thermal/noise measurements orfan thresholds. [Exact source scope](#fm3-original--published-environmental-limits-and-ventilation). |
| Instrument scope | Original 1.x manual p21 explicitly permits electric guitar, acoustic and bass at the instrument input. No special pickup required. Vocal suitability unclassified. [Original manual](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual). |
| Built-in / external / toe expression | No built-in treadle in the complete panel inventory. Two shared TRS pedal/switch inputs; linear10–100kΩ pedals. Manufacturer-listed SP-1 switching-expression compatibility documented [below](#fm3-original--switching-expression-accessory-and-stand-in-scope); expression-wiper source conflict and unverified switch pinout remain. [Panel and ports](#fm3-original--connector-inventory-and-usb-signal-paths);[global setup](#fm3-original--shared-manual-global-volume-and-hardware-scope). |
| Expression / original-model startup corrections | Manufacturer-authored cumulative FM3 release notes, [original-text reproduction, PDF pp25–28](https://manuals.plus/m/5df87c9e777003d2c13a4831b33fdc4a826978d563b7b25933897a3a2c79b3b0.pdf), checked **2026-11-05**: **3.02, March 10, 2021** fixes global Input/Output Volume initialization with an expression pedal (MIDI/Remote→Other). **1.04, June 5, 2020** separately improves pedal-position detection after startup. These pre-MKII corrections document original-FM3 history, not calibration, new assignment targets or a measured current defect. Exact initialized value, preset-change recall, attenuation endpoints and bypass/headphone/USB/loop coverage remain unverified. |
| Expression / global volume / range / recall | Global Input1/2 or Output1/2 Volume can use local PEDAL1/2 without preset blocks. Input changes drive;output scales tails. Endpoints,held-position recall,bypass/USB/phones/recorded-loop coverage unknown. Calibration and modifier defaults are separate. [MIDI startup fallback excludes local pedals](#fm3-original--pedal-wiring-and-startup-value-boundary). [Standard-applicable manual](#fm3-original--shared-manual-global-volume-and-hardware-scope). |
| Knobs / footswitches / buttons | **8 rotary /3 footswitches /12 separate buttons**;the five rotary push functions are counted with their knobs,not added to the12 buttons. [Named-button census](#fm3-original--separate-button-count-and-knob-push-functions). Manufacturer text,not visual census. Power andground-lift controls separate. [Physical evidence](#fm3-original--shared-manual-global-volume-and-hardware-scope);[original panel](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual). |
| Display | Three individual mini LCDs,one perfoot;separate **800×480 color main display**. Mini size,resolution,color andtouch;main diagonal/touch unknown. MKII larger strips are not transferred. [Original discovery](#fm3-original--partial-historical-lcd-discovery);[panel](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual). |
| Footswitch / timing and tempo averaging | [Standard-covered7.x timing](#fm3-original--switch-timing-and-tempo-averaging):tap press withoutHold,release withHold;timeout0.25–2.00s(default0.50),Automatic/SwitchUp hold modes. TapTempo remainsdownstroke-triggered;AVERAGE10taps versusLAST TWO interval. Command timing,not measured audio latency;13.x equivalence untested. |
| Controls / hold actions and save scope | [Reveal Hold and level-save cautions](#fm3-original--mini-display-name-and-channel-label-options):hold labels can expose one-tap hold actions;level-and-save utilities store the entire preset,including other unsaved edits. Historical v1.3 guide,current behavior untested. |
| Display / mini-label contents | [Preset/scene names and channel labels](#fm3-original--mini-display-name-and-channel-label-options):name mode shows first10 characters;effect labels can show current or destination channel. These are label formats,not pixel dimensions,touch orLCD-color specifications. |
| Display / large-font preview | **7.x Standard-covered manual,p4:** Home knobB selects Large Fonts. VALUE previews a preset;ENTER commits. During preview,NAV left/right steps1 andup/down10;afterloading,NAV selects scenes. This is a main-screen mode,not added mini LCDs orproof ofdiagonal/touch. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01. |
| Live / original-model pedal tuner and LED cues | Manufacturer-authored [cumulative release notes, PDF pp25–27](https://manuals.plus/m/5df87c9e777003d2c13a4831b33fdc4a826978d563b7b25933897a3a2c79b3b0.pdf), checked **2026-11-05**: **3.00, December 18, 2020** adds **Tuner on Heel Down** under MIDI/Remote→Other; the selected controller value **below 5%** opens the tuner. Reusing a volume controller is suggested, not automatic assignment or guaranteed silence. **3.02, March 10, 2021** adds onboard LED-ring tuning cues via Footswitch Tuner Mode and fixes tuner Hold on a TEMPO switch changing tempo. LED rings remain separate from mini-LCD technology. Tuner mute mode retains its own rules; current behavior and exit threshold are untested. |
| Live / tuner mute scope | **Standard-covered 7.x owner’s manual, p93:** tuner Mute OFF passes audio;OUTPUT silences tails;INPUT mutes atnoise gate whiletails decay. Source selects aphysical input. This doesnot establish global EXP volume endpoints,USB/headphone/recorded-loop coverage orwhole-device bypass. |
| Expression / modifier preset reset | **Standard-covered 7.x owner’s manual, p70:** modifier **PC Reset=On** uses thesaved parameter value onpreset load untilthe external source moves/updates,overriding itsactual position. This is aper-modifier setting,not evidence that global MIDI/Remote Input/Output Volume follows thesame recall rule. Calibration remains separate. |
| Dimensions / weight | **281W×236D×103H mm;3.22kg**. Exceeds preferred200W×140D footprint. [Standard-covered7.x specifications](#fm3-original--shared-manual-global-volume-and-hardware-scope). |
| Processing / simultaneous limits | **12×4 grid**,DSP-limited. June2023 exactFM3 inventory:36 available classes,63 summed instance allowances including routing/control;not63 simultaneous effects. Historical1.x CPU limit approximately80%,overload mutes processing. Current13.0 equivalence untested. [Inventory](#fm3-original--dated-block-inventory-and-looper);[CPU](#fm3-original--initial-memory-dsp-and-current-support). |
| Categories / November reference | [November2026 FM3 column](#fm3-original--november-reference-category-and-instance-comparison): 36 supported rows,63 summed allowances including utilities, **not63 simultaneous effects**. Delay shared29 becomes27 after two explicit FM3 exclusions. Reference counts are not installed certification or completed named censuses. |
| Processing / Drive named census | [87-choice reconciliation and full shared names](#fm3-original--drive-census-and-lo-fi-processing), November2026 reference. Two FM3 Drive instances, CPU permitting. Bit Reduce/Sample Rate are lo-fi processing; Shimmer Drive is a boost, not shimmer reverb. Installed equivalence/introduction versions unverified. |
| Processing / Megatap texture controls | [Spacing, diffusion and stereo limits](#fm3-original--megatap-texture-and-stereo-control-boundaries):four Time Shape patterns;near-zero Spread can cancel taps. Envelope follower acts on effect input,not global pedal volume. Named22-type census remains incomplete. |
| Processing / Megatap and Reverb limits | [November reference](#fm3-original--megatap-limits-and-reverb-pitch-exclusion): Megatap4s/64 FM3 taps; Reverb integrated pitch unavailable on FM3. One instance each, CPU permitting. Headline22 Megatap/79 Reverb choices are not completed named inventories; sustained tails do not establish phrase-loop retention. |
| Processing / named Multi-Delay choices | [39 types](#fm3-original--named-multi-delay-types-and-internal-processing): six core plus33 variants, one FM3 block, CPU permitting. Quad Parallel/Series include ring/comb processing; Quad Tape lacks the separate chorus subsection. Internal processing is not additional block capacity or synth-polyphony proof. November2026 reference; installed equivalence untested. |
| Processing / named Plex choices | [45 Plex types](#fm3-original--named-plex-types-and-sustained-tail-processing): five core plus40 variants, one FM3 block, CPU permitting. Detune±50cents; Shift±24semitones. Internal voices and held tails do not establish tracking-synth polyphony or separate looper storage. November2026 reference, installed equivalence untested. |
| Processing / further category inventories | [Phaser19, Tremolo/Panner7, Ten-Tap2, Gate4, Enhancer3; Volume/Pan2 described modes](#fm3-original--remaining-modulation-dynamics-and-utility-types). Two instances each except Ten-Tap one, CPU permitting. Auto-Swell is envelope processing, not global pedal assignment; Volume mode UI label and installed equivalence remain unverified. |
| Processing / named filter and wah | [20 Filter and nine Wah choices](#fm3-original--named-filter-wah-and-envelope-distinctions), November2026 reference; four Filter/two Wah instances, CPU permitting. Touch-Wah follows level; Auto-Wah uses an LFO; Ladder self-oscillation is not note-tracking synthesis. Installed equivalence untested. |
| Processing / named delay and flanger | [27 Delay/31 Flanger names](#fm3-original--named-delay-flanger-and-held-repeat-boundaries), November2026 reference; two instances each, CPU permitting. FM3 Delay maximum8s; Diffused Delay/Zephyr excluded. HOLD closes input, STACK keeps it open; not separate looper memory or tested retention. |
| Processing / named chorus and compressor | [27 Chorus and 19 Compressor choices](#fm3-original--named-chorus-and-compressor-reference), November2026 reference; two instances each, CPU permitting. Chorus voice count is not synth polyphony; compressor Look-Ahead 0–2ms delays wet and dry. Original-model installed equivalence remains untested. |
| Processing / named pitch | [16 named reference types](#fm3-original--november-named-pitch-and-note-handling); Chromatic NOTES/CHORDS, monophonic Diatonic, polyphonic Virtual Capo ±24semitones; one CPU-limited Pitch block. November2026 reference, not installed verification. |
| Special processing / vowel and speaker effects | [Formant ten-vowel morphing and Rotary drum/rotor controls](#fm3-original--formant-vowels-and-rotary-speaker-controls); two instances each on FM3, CPU permitting. Filtering/speaker simulation remain distinct from synthesis. |
| Special processing / resonator and ring modulation | [Manual/chordal comb filtering and three Ring Mod types](#fm3-original--resonator-and-ring-mod-processing-boundaries), November2026 reference; two Resonator and one Ring Mod blocks, CPU permitting. These are not certified polyphonic synth trackers. |
| Processing / EQ and mixing boundaries | [Graphic EQ18 headline versus16 described choices; Mixer four stereo inputs](#fm3-original--graphic-eq-accounting-and-four-input-mixer). FM3 allows two GEQ and four Mixer blocks, CPU permitting; input/band counts are not extra blocks. |
| Categories / choices | Includes amp,cab,drive,modulation,pitch,dynamics,EQ,delay,reverb,synth,looper androuting/control. Exact FM3 per-category choice census remains unverified;shared guide TYPES column not treated as current FM3 totals. Dated table excludes Crossover,Dynamic Distortion,IR Player,RTA,Tone Match,Vocoder. [Exact-column census](#fm3-original--dated-block-inventory-and-looper). |
| Processing / firmware10 migration | **10.0,May30,2025:** older factory presets may exceed80% CPU,especially Standard/non-Turbo;Plate Reverb Echo Density can reduce load. Replacement factory presets are separate,not automatically installed. Current support dates the firmware10-or-newer banks June4,2025. This is a dated migration qualification,not a measured firmware13 failure. [Manufacturer-authored release history,PDFp7](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf);[current manufacturer preset listing](https://www.fractalaudio.com/fm3-downloads/),checked2026-11-01. |
| Expression / firmware-qualified controller fixes | **11.0,October1,2025:** reduced rear-pedal filtering for faster response andcorrected External-controller activity sensing/FC-pedal modifier startup. **12.0,January19,2026:** fixed Pedal1/2 MIDI-CC control broken in11.0. These distinct local/FC/MIDI paths do not establish global analog-volume endpoints,held-position recall orall-output coverage. Installed behavior untested. [Manufacturer-authored release history,PDFpp5–7](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),checked2026-11-01. |
| Preset memory | **512 editable locations; eight scenes per preset**. Standard-covered **7.x manual p41 documents the first384 factory-filled**, all overwritable. The remaining128 are an arithmetic difference,not a verified blank-state guarantee. Original1.x evidence below left filling unknown; current shipping allocation and installed contents remain unverified. Not512 plusfactory. [Standard-covered manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01. [Original memory documentation](#fm3-original--initial-memory-dsp-and-current-support). |
| Synth / acoustic | Three-voice **monophonic tracking synth**,notthree-note polyphony. [November tracking/generator modes](#fm3-original--synth-tracking-and-generator-modes) distinguish fixed, envelope-only and pitch-following operation. Acoustic input support is not electric-to-acoustic conversion;conversion remains unverified. [Original synth evidence](#fm3-original--initial-memory-dsp-and-current-support). |
| Audio I/O | Mono unbalanced¼-inch instrument input;stereo balanced¼-inch Input2/return;stereo balanced XLR Output1;stereo unbalanced¼-inch Humbuster Output2;¼-inch stereo phones documented butearly hardware availability unresolved. [Inventory](#fm3-original--connector-inventory-and-usb-signal-paths). |
| Routing / conditional global Output2 Copy | **Input1, Output1 or None; works only when the current preset has no Output2 block.** Separate USB playback destination controls computer audio mixing at Out2. This is global audio copying, not a guaranteed all-preset pedal-volume route;[Standard-covered details](#fm3-original--conditional-output-2-copying-and-usb-mix). |
| Control / digital I/O | Two shared pedal/switch inputs;FASLINKII forFC controllers,notMFC-101 FASLINK;MIDI In/Out-Thru;48kHzS/PDIF out;USB;grounded AC inlet. **USB-B connects the computer;USB-A is documented unused** (7.x p25). Phantom tolerance unknown. [Inventory](#fm3-original--connector-inventory-and-usb-signal-paths). |
| USB audio / MIDI | **4×4 audio**,record/playback/reamping;explicitly notDAW USB-MIDI. Record1/2=Output1 block,3/4=dryInput1 orInput2;play1/2 mixes atOutput1/phones,3/4 selectsInput1 block orOutput2. Editor communication is separate. **Output1 Mode MUTE suppresses local processing but leaves USB playback audible;Output2 has no MUTE option in7.x**. [Exact mute scope](#fm3-original--output-mode-mute-and-usb-playback). GlobalEXP coverage unknown. [Routing](#fm3-original--connector-inventory-and-usb-signal-paths). |
| Audio / global EQ source conflict | **Standard-covered7.x manual p101** first says global EQ affects analog outputs only, excluding S/PDIF and USB; the following paragraph includes signals routed to USB/digital outputs in its scope. These statements conflict. Analog/headphone applicability is documented, but digital coverage is unresolved here. Global EQ/its gain fader is a separate process from global Input/Output Volume assignment; neither paragraph establishes EXP attenuation of computer playback. Current firmware13 behavior untested. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01. |
| Memory / system versus preset backup | **7.x Standard-covered manual,p111:** SYSTEM contains allSETUP andFC settings,**not presets orcabs**. Presets back up in128-entry banks orindividually;allbanks are needed forfullpreset coverage. Restore sends each backup file separately andrequires immediate reboot afterSYSTEM. Manual-era1,024-cab bank wording doesnot supersede firmware12’s512-slot capacity. |
| Editor / backup MIDI direction | Samep111: **backup/dumping over5-pinMIDI unsupported**;sending backup files intoFM3 overMIDI is possible butslow anddiscouraged. This directional distinction doesnot establish general USB-MIDI support. [Own Standard-covered manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),checked2026-11-01;no transfer orreboot performed. |
| Power | **90–264VAC,47–63Hz,<40W**. CR2032 is backup;operating battery/USB power unknown. DC polarity/adapter-current fields notapplicable tothis AC specification. [Specifications](#fm3-original--shared-manual-global-volume-and-hardware-scope). |
| IR / loading | **1,024 manual-era user cab slots;512 from firmware12.0**,contrasting withlaunch2000+. The update removes slots513–1024 andtheir contents; [firmware-qualified capacity](#fm3-original--firmware-qualified-user-cab-capacity) below. 7.x gives16 scratchpads andup totwo IRs inCab. Summary .ir/.syx/.wav versus .syx transfer procedure retained. UserCabs separate fromSYSTEM backup. [Format/capacity qualifications](#fm3-original--ir-capacity-transfer-formats-and-editor-platforms). |
| NAM / capture | NativeNAM,convertedNAM andproprietary amp-capture import unverified. Dated absence ofToneMatch block doesnot settle all import workflows. [Distinctions](#fm3-original--ir-capacity-transfer-formats-and-editor-platforms). |
| Editor / platforms | FM3-Edit **1.07.17,August25,2026**:macOS10.13+,Windows10+64-bit;32-bitbuild link separately qualified. Windows editing depends on audio+serial drivers. Mobile editor/current architecture tests unknown. Fractal-Bot backup/updater distinct. [Current listing](#fm3-original--ir-capacity-transfer-formats-and-editor-platforms). |
| Firmware / cabinet-data prerequisite | **FM3 firmware12.0+ requires DynaCabs1.09** in the manufacturer support table. [Hardware errors versus stale editor lists](#fm3-original--dynacab-version-prerequisite-and-editor-refresh) remain separate; no update performed. |
| Firmware / driver scope | Manufacturer13.0 explicitly supports Original/MKII,July16,2026. [November4,2026 bundle](#fm3-original--november-driver-and-editor-reconciliation): audio6.20+serial1.3, both required; Windows10+ x86/x64/ARM. Earlier June audio6.16 listing retained as history; legacy7/8 uses1.1. Driver availability noteditor support. No software installed. [Current support](#fm3-original--initial-memory-dsp-and-current-support). |
| Looper / drums / live | Dated guide:stereo,max120s;Undo while stopped erases all. Record2ndPress Overdub/Play/Stop,tempo quantization. Retention/current revision unverified. Drums unknown. **Configurable onboard preset−1/+1 documented**;PC Mapping can redirect selections;factory pair unverified. [Navigation scope](#fm3-original--configurable-preset-navigation-and-mapping). Default bank navigation remains separate. [Looper](#fm3-original--dated-block-inventory-and-looper). |
| Used IDR | No exact-original-revision,condition-confirmed Shopee ask established. |
| New IDR | No exact-original-revision,condition-confirmed Shopee ask established. |
| IDR revision-unverified hardware | **Rp29.030.000**,behaviouristy,Kab.Banyuwangi,[shop1435419712/item29175380674](https://shopee.co.id/Fractal-Audio-Systems-Fm3-Amp-Modeler-And-Multi-Fx-%28Ready-Stock%29-i.1435419712.29175380674),five-month index checked2026-11-01;service unavailable. GenericFM3 title leaves Original/MKII unresolved despite ReadyStock. Condition,working state,bundle,adapter,warranty andcheckout unknown;excluded fromexact-revision new/used ranges andlive-stock claims. No voucher applied. |

### FM3 original — conditional Output 2 copying and USB mix

Checked **2026-11-01** in the [manufacturer 7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), cover explicitly including **FM3 Standard**, printed pp102–103. This uses direct original-model applicability, not a hardware inference from MKII.

| Field | Documented routing / limit |
|---|---|
| Routing / global Output 2 Copy | Select **INPUT 1, OUTPUT 1 or NONE**. Copying Out1 duplicates its signal at Out2 with separate physical level knobs and Global EQs; copying In1 provides a DI path. **Copy operates only if the current preset has no Output2 block.** It therefore avoids adding that block to each preset only under this condition; it is not unconditional routing across every existing preset. |
| USB / mixing at Output 2 | The manual pairs **Output2 Copy=OUTPUT1** with **USB1/2 Playback Destination=OUTPUT2** to hear processed audio and computer playback there. These are separate routes. The existing direct-USB converter bypass remains; this combination does not establish global expression attenuation of all audio. |

No numeric global-volume endpoint, held-pedal recall or independent-copy-path mute guarantee follows. The two global controls—audio copying and pedal assignment—must remain distinct. No pedal connected, preset edited, local file downloaded or hardware test performed.


### FM3 original — factory LCD views and Master Layout exception

Checked **2026-11-04** in the [manufacturer7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), cover expressly including Standard, printed pp78–80,82,85. Historical factory layout evidence; current firmware13 or installed layouts untested.

| Field | Exact-model documented behavior |
|---|---|
| Display / physical versus virtual | Eight editable layouts contain12 switch definitions each; views expose subsets on three physical footswitch LCDs. Preset layout displays three presets; outer holds bank down/up. Scene views expose1–3,4–6,then7–8 plus tuner. Virtual definitions do not add physical screens. |
| Footswitch / middle-hold exception | Factory layouts1–6 use middle hold for Master Layout Menu; **example Layout7 has no MLM-return switch**. Home knobE can change layout, or the user can add a return assignment. The manual’s broad middle-hold wording is therefore qualified by its explicit example exception. |
| Memory / placeholders and layout backup | Per-Preset layout exposes12 placeholders through views, requiring saved per-preset definitions. Layouts are included in SYSTEM backup and can be managed separately through FM3-Edit. This does not create additional presets or establish global volume. |
| Live / independent connected controller | FM3 and connected FC can use different views/layouts; Layout Links can coordinate them. Optional FC hardware is separate from the three onboard screens. |

<!-- comparison evidence ends -->

### FM3 original — partial historical LCD discovery

Checked **2026-11-01**; **partial lead outside active model counts**. Separate original hardware from MKII Turbo. [Fractal’s April23,2019 announcement](https://www.fractalaudio.com/fm3-old/) explicitly documents **three footswitches,each with a mini LCD**,plus a color main screen. Variable-color LED rings do not establish LCD color;mini diagonal,resolution andtouch remain unknown. Eight switch layouts are software configurations,not extra screens.

The announcement describes a normal instrument input,4×4USB audio,two pedal/switch jacks,FM3-EDIT andFractal-Bot. These are historical claims,not current firmware or global analog-volume proof. The [manufacturer timeline](https://www.fractalaudio.com/about/) dates announcement toApril2019 andshipping toFebruary2020;announcement is not the shipping date. Complete original-revision controls,ports,headphone hardware variants,memory,power,dimensions,category census andvolume behavior still require model-specific review. MKII screen dimensions andperformance are not transferred.

**IDR revision-unverified hardware lead:** [Shopee shop1435419712/item29175380674](https://shopee.co.id/Fractal-Audio-Systems-Fm3-Amp-Modeler-And-Multi-Fx-%28Ready-Stock%29-i.1435419712.29175380674),behaviouristy,Kab.Banyuwangi,**Rp29.030.000**,five-month index;shipping service unavailable. GenericFM3 title does not establish original versusMKII,condition orcurrent stock despite“Ready Stock”. Bundle,adapter,warranty,working state andcheckout total unknown;excluded from exact-revision new/used ranges. Earlier placement as an original-FM3 offer is therefore qualified,not confirmation of its revision. No local download,visual inspection,purchase ordevice operation.

### FM3 original — shared-manual global volume and hardware scope

Checked **2026-11-01** in the [manufacturer 7.x manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), whose cover explicitly includes Standard and MKII Turbo. This follow-up resolves selected earlier gaps; the profile remains partial.

| Field | Documented scope |
|---|---|
| Direct global volume | pp12–13: two TRS inputs accept linear10–100kΩ pedals. SETUP→MIDI/Remote→Other assigns PEDAL1/2 to Input1/2 or Output1/2 Volume without preset edits. Input changes drive; output scales tails. Avoid double-assigning the pedal as an External Controller. Calibration is separate. |
| Physical / controls | p140: **281W×236D×103H mm;3.22kg;8 knobs,12 separate buttons**. Five knobs additionally push;these are not included in the12 named buttons. [Census correction](#fm3-original--separate-button-count-and-knob-push-functions). The original launch separately documents three footswitches. No visual census. |
| Power | p140: **90–264VAC,47–63Hz,<40W**. CR2032 is backup,not operating-battery proof. DC polarity and adapter-current figures do not apply to this AC specification. USB-powered operation remains unverified. |

Numeric volume endpoints,held-position recall,bypass,headphone,USB andrecorded-loop coverage remain unresolved. Headphone hardware variants still need primary confirmation. No local download orhardware test;current installed firmware untested.

### FM3 original — initial memory, DSP and current support

Checked **2026-11-01**. [Manufacturer-authored 1.x manual reproduction](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual),original document body only,not generated FAQ: cover identifies manual1/firmware1.x;change log identifies first edition February2020. Its original three-switch architecture,12×4 grid andUSB4×4 agree with the [manufacturer2019 announcement](https://www.fractalaudio.com/fm3-old/);this predates MKII.

| Field | Revision-qualified evidence |
|---|---|
| Memory | pp7,39,47: **512 editable preset locations**,including overwritable factory presets;no separate protected factory bank established. Eight scenes per preset are not additional preset memories. Factory-filled count unknown. |
| Processing | pp42,48: four stereo grid rows do not require parallel paths for stereo. Historical allowable CPU load is **approximately80%**;exceeding it disables processing with CPU LIMIT–Muted. Insertion can be refused before overload. This is a1.x limit,not a current13.0 measurement. |
| Synth | p44 explicitly describes a **three-voice monophonic tracking synth**. Voice count is not polyphonic note tracking. Acoustic conversion remains unverified. |

The **2026-11-01 observation** of [manufacturer downloads](https://www.fractalaudio.com/fm3-downloads/) explicitly lists **firmware13.0,July16,2026,for Original andMKII Turbo**. Installation requires the latest FM3-Edit;missing current DynaCabs produce a boot error requiring the linked recovery instructions. This does not establish installed firmware. Separate June10,2026 Windows bundle lists audio6.16+serial1.3,both required forWindows10+ includingARM;Windows7/8 use legacy1.1. Driver availability is not editor compatibility.

Headphone-less early units remain a secondary-source lead:official-forum search yielded no readable manufacturer confirmation. Existing documented headphone socket is not a guarantee for every original unit. No local download,installation ordevice operation. Full category-choice census,I/O andheadphone variants remain open;profile stays outside active counts.

### FM3 original — connector inventory and USB signal paths

Checked **2026-11-01** in the [original 1.x manual reproduction](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual), pp21–26; identity established above. Historical documentation, not inspection of every hardware revision.

| Field | Documented inventory / routing |
|---|---|
| Analog audio | Mono unbalanced¼-inch instrument input; stereo balanced XLR Output1; stereo balanced¼-inch Input2/FX-return; stereo unbalanced¼-inch Humbuster Output2. Headphones:¼-inch stereo,monitoring Output1;early-hardware availability remains unresolved. |
| Control / other ports | Two pedal/switch inputs; FASLINKII forFC controllers; MIDI In/Out-Thru;48kHz S/PDIF output;USB;grounded AC inlet andpower switch. FASLINKII does not work with MFC-101 FASLINK. |
| USB function | **4×4 audio**,recording/playback/reamping; explicitly **not a DAW USB-MIDI device**. FM3-Edit/Fractal-Bot use separate USB communications. Connector subtype unverified. |
| Recording | Computer inputs1/2 take Output1 block. Inputs3/4 select dry instrument input (mono duplicated) orstereoInput2. Instrument DI requires Input1 Source=ANALOG. |
| Playback | Computer outputs1/2 mix with grid audio at Output1/phones. Outputs3/4 select Input1 block forprocessing orOutput2. Grid-only attenuation therefore does not prove control ofdirect computer playback;global-pedal coverage remains unverified. |

No local download ordevice operation. This completes the named connector inventory for this manual revision;phantom tolerance,exact subtype/electrical details andearly headphone variants remain open.

### FM3 original — IR capacity, transfer formats and editor platforms

Checked **2026-11-01**. [Original 1.x manual,p107](https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual),identity established above,documents **1,024 user cab locations**,contrasting with the preserved [2019 launch claim of2000+](https://www.fractalaudio.com/fm3-old/). No hardware-capacity change is inferred.

| Field | Evidence / qualification |
|---|---|
| IR / capacity | [Manufacturer7.x manual,pp2,118](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),explicitly covering Standard,also gives **1,024 user locations**,16 scratchpads andup to two IRs inCab. Its factory wording is2,048 choices plus189Legacy;retain the wording without manufacturing a reconciled installed total. |
| IR / file workflow | 7.x summary lists **.ir,.syx,.wav** compatibility,but p118 transfer instructions require **SysEx .syx** anddescribe .IR as Cab-Lab remix material. Original1.x gives the same transfer distinction. FM3-Edit Manage Cabs orFractal-Bot transfers cabs;source-format compatibility does not establish identical direct hardware loading. |
| IR / backups | Original1.x p107 separates User Cabs fromSYSTEM backup;restoringSYSTEM does not overwrite them. Preset backup alone is not a verified complete cab backup. |
| NAM / capture | IR loading does not establish nativeNAM,convertedNAM orproprietary amp-capture import. Those workflows remain unverified. |

The [current manufacturer FM3-Edit page](https://www.fractalaudio.com/fm3-edit/) lists **1.07.17,August25,2026**,forMac andWindows: **macOS10.13+**; **Windows10+,64-bit**,withWindows7 explicitly unsupported although it may work. The page also links a32-bit1.07.17 build;that link alone does not override its stated supported requirements. Windows editing depends on both audio andserial drivers. Editor functions include preset/block editing,templates andlibrary management;driver andfirmware utilities remain separate. Mobile editor support andcurrent Apple/Windows architecture testing remain unverified.

No downloads,installation ordevice operation. Full category-choice census,looper details,headphone variants andvolume endpoints/recall/coverage remain open;this is still a partial lead outside active counts.

### FM3 original — output-mode MUTE and USB playback

Checked **2026-11-01** in the [Standard-covered7.x manufacturer manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),printedpp26,103. Output Mode offers stereo/sum/copy processing;**MUTE is available only for Output1**. It removes locally processed audio for DAW monitoring while USB playback remains audible. The text explicitly exempts USB audio from Output Mode because it reaches the converters directly.

This is an output-mode setting,not a whole-device bypass or a test of global Input/Output Volume assignment. It does not resolve expression attenuation of computer playback,headphones,tails orrecorded loops. Do not transfer FM9’s separately documented Output1/2 MUTE options to FM3. Current firmware13 equivalence andinstalled settings remain untested. No downloads ordevice operation.

### FM3 original — USB connectors and published electrical ratings

Checked **2026-11-01** in the [Standard-covered7.x manufacturer manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),printedpp25,139. **USB-B is the computer connection;USB-A is unused**. Its presence does not establish flash-drive hosting orcontroller support. USB audio is Class2.0 compliant,4×4 at fixed48kHz;this does not change the documented absence of general DAW USB-MIDI.

The specification table gives instrument input **1MΩ,+16dBu maximum**;Input2 **1MΩ,+20dBu maximum**;both output pairs **600Ω,+20dBu maximum**. The headphone row states **35Ω impedance**,without an output-power figure orrecommended headphone-load range. Do not reinterpret35Ω as a required load. These are published specifications,not measurements orproof of identical early hardware. The headphone-less batch question remains unresolved by primary evidence. No downloads ordevice operation.

### FM3 original — firmware-qualified user cab capacity

Checked **2026-11-01**. The [manufacturer-authored FM3 release history](https://manuals.plus/m/7de5caf1ac45bf1cdf36c9adfdb9d248e0cfeebd9524cbad9fbd8d3f94baf9eb.pdf),PDFp3, **12.0,January19,2026**,reduces user cab storage **1,024→512** to accommodate DynaCabs1.09. It explicitly warns that slots513–1024 andtheir contents are removed by the update and directs users to back them up beforehand. This is user-IR storage,not preset capacity or an amp-capture facility.

The document’s13.00 heading matches the [manufacturer download listing](https://www.fractalaudio.com/fm3-downloads/),which explicitly supports **Original and Mark II Turbo**. The generic capacity change is not marked MKII-only;the same history separately labels MKII-specific LCD changes. Therefore the original model’s active summary now carries the firmware qualification. Older1.x/7.x1,024-slot andlaunch2000+claims remain dated evidence. This is not proof of installed firmware,successful backup orhardware operation;no file was downloaded.

### FM3 original — dated block inventory and looper

Checked **2026-11-01**, [manufacturer Blocks Guide,June2023,pp3,50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicitly covering FM3. Counted the exact FM3 column,not Axe-Fx III allowances.

| Instances per preset | Guide’s block identifiers |
|---|---|
| 1 | AMP,CAB,LPR,MGT,MTD,MBC,PIT,PLX,REV,RNG,MIDI,SYN,TTD |
| 2 | CHO,CMP,DLY,DRV,ENH,FLG,FOR,GTE,GEQ,IN,MUX,OUT,PEQ,PHA,RES,RTN,ROT,SND,TRM,VOL,WAH |
| 4 | FLT,MIX |
| 0 | XVR,DND,IRP,RTA,TMA,VOC |

**36 available classes;63 summed inventory instances**,including routing/control blocks. This is not63 simultaneously runnable effects:the48-cell grid andDSP limits still apply. The shared TYPES column is not independently verified as an exact FM3/current-firmware choice census. Multiplexer hasfour channels onFM3 despite the shared six-channel entry. Tone Match is absent inthis dated table;that does not resolve every capture-import workflow.

**Looper:** stereo,max120seconds;Undo during playback removes/restores thelatest layer,butUndo while stopped erases all data. Separate Erase requires stopped playback. Record2ndPress chooses Overdub,Play orStop;quantization aligns length totempo beats. Playback/dry levels are separate;global-pedal coverage,preset/power retention andcurrent firmware equivalence remain unknown.

No downloads ordevice tests. Full category-choice census remains open;this partial lead is not yet an active model.

### FM3 original — configurable preset navigation and mapping

Checked **2026-11-01**,[manufacturer Footswitch Functions Guide,v1.3,April2022,pp2,5–6](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf). FM3 onboard switches explicitly use its FC functions. **Preset Inc/Dec** supports−1/+1,wrap andlower/upper limits,assigned through EZ orEdit Layout/Switch. Thus configurable sequential navigation is documented without an external controller;the untouched factory pair remains unverified.

The guide says enabled **PC Mapping** redirects lower FC preset selections through the custom map,andmay select another preset/scene;it describes the map as off by default. Therefore stepping selection numbers is not an unconditional guarantee of adjacent stored-preset playback when mapping is enabled. Preserve the guide’s “first127” versus “above#127” wording without inventing a corrected boundary. Current firmware13 behavior,installed maps andglobal expression coverage remain untested. No download ordevice operation.


### FM3 original — pedal wiring and startup-value boundary

Checked **2026-11-01** against the [own7.x manual,cover explicitly Standard andMKII Turbo,printedpp12,104,106](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf). This applies to the original Standard without borrowing MKII-only hardware.

| Field | Manufacturer documentation / qualification |
|---|---|
| Expression / local wiring | TRS cable: **tip supplies the full control voltage,ring returns the position-dependent voltage,sleeve is ground**. Linear10–100kΩ remains the published pedal requirement. A TRS plug alone does not prove compatible wiring for a third-party pedal/controller;no M-VAVE wiring oradapter compatibility inferred. |
| Expression / startup fallback | MIDI/Remote General’s sixteen **External Control Initial Value** settings persist until controller data arrives. The manual explicitly restricts them to **MIDI CC-assigned controllers**,excluding local andFC pedals/switches. Setting100% for a missing MIDI controller therefore does not prove held-position recall orfallback for a directly connected analog pedal. |

Calibration remains separate from assignment andvolume endpoints. Local pedal startup/preset-change recall,bypass/headphone/USB/recorded-loop coverage andcurrent firmware13 equivalence remain untested. No download,rewiring ordevice operation.


### FM3 original — separate-button count and knob-push functions

Checked **2026-11-01** against the [manufacturer7.x manual,Standard-covered,printedpp21–22,140](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf). The specification lists12buttons and8knobs,withfive knobs also having push functions. The named panel descriptions independently enumerate **HOME,EDIT,STORE,TEMPO(4),NAV up/down/left/right(4),ENTER/EXIT(2),PAGE left/right(2):12 separate buttons**. The three footswitches are described separately.

The eight rotaries are two output levels,A–E andVALUE;A–E are the five push-knobs. Thus **K/F/B=8/3/12** retains the established total while correcting the earlier claim that five knob presses were included in12. Each rotary still counts once. Rear power/ground-lift switches remain separate. This is a text-derived inventory,not a new visual census orhardware inspection;no MKII-only physical specification transferred. All older sources andother verification gaps remain. No local download ordevice operation.

### FM3 original — November driver and editor reconciliation

Checked **2026-11-05**, [manufacturer FM3 downloads](https://www.fractalaudio.com/fm3-downloads/), which explicitly identifies **FM3 Original** alongside Mark II Turbo. Its **November 4, 2026** Windows bundle lists **audio 6.20 plus serial 1.3**, both required for USB operation on **Windows 10+ x86/x64/ARM**. This replaces the June audio 6.16 listing as the current retrieved bundle; the older observation above remains dated history. Windows 7/8 points to legacy driver 1.1, not current editor support. No driver release notes were inspected, so no specific fix or audio-routing change is claimed.

The separate [FM3-Edit listing](https://www.fractalaudio.com/fm3-edit/) remains **1.07.17, August 25, 2026**: macOS 10.13+, main Windows 10+ 64-bit installer, plus a separate 32-bit link with unresolved runtime requirements. Windows editor needs both drivers. ARM driver support does not establish a native ARM editor or compatibility with every host. No downloads, installation or device operation; global-volume and original-hardware display gaps remain unresolved.

### FM3 original — November reference category and instance comparison

Checked **2026-11-05**, [manufacturer Blocks Guide,November2026,printed pp3,31](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The FM3 column applies to the family; Standard applicability is corroborated by [current manufacturer support](https://www.fractalaudio.com/fm3-downloads/), which names Original and Mark II. Installed equivalence and introduction versions remain unverified. Earlier June2023 evidence is retained.

| Category | Reference choices | FM3 instance ceiling, CPU permitting |
|---|---|---:|
| Chorus | 27 | 2 |
| Compressor | 19 | 2 |
| Delay | 29 shared;27 after explicit FM3 exclusions | 2 |
| Drive | 87 | 2 |
| Enhancer | 3 | 2 |
| Filter | 20 | 4 |
| Flanger | 31 | 2 |
| Gate/Expander | 4 | 2 |
| Graphic EQ | 18 headline; [16 chapter-described choices](#fm3-original--graphic-eq-accounting-and-four-input-mixer), two unidentified | 2 |
| Megatap | 22 | 1 |
| Multi-Delay | 39 | 1 |
| Phaser | 19 | 2 |
| Pitch | 16 | 1 |
| Plex | 45 | 1 |
| Reverb | 79 | 1 |
| Ten-Tap | 2 | 1 |
| Tremolo/Panner | 7 | 2 |
| Volume/Pan | 2 | 2 |
| Wah | 9 | 2 |

Other instance ceilings: Amp1,Cab1,Formant2,Input2,Looper1,Mixer4,Multiband Compressor1,Multiplexer2,Output2,Parametric EQ2,Resonator2,Return2,Ring Mod1,Rotary2,Scene MIDI1,Send2,Synth1. Together: **36 supported rows,63 summed allowances**, including utilities; not simultaneous capacity.

**Diffused Delay and Zephyr are explicitly unavailable on FM3**. Shared table headlines are not complete named inventories; Graphic EQ and Reverb counts retain their existing qualifications. Crossover,Dynamic Distortion,IR Player,RTA,Tone Match andVocoder show zero FM3 instances; NAM Player is Axe-Fx-III-only here. No sibling-only block or capture workflow is assigned. Source read remotely; no download or device test.

### FM3 original — November named pitch and note handling

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,76–86](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). [Manufacturer support](https://www.fractalaudio.com/fm3-downloads/) explicitly includes Original; this is a family-reference check, not installed-firmware testing or an introduction date.

**16 types:** Dual Detune; Dual Detune Delay; Quad Detune; Dual Chromatic; Quad Chromatic; Quad Chromatic Delay; Dual Diatonic; Quad Diatonic; Quad Diatonic Delay; Custom Shifter; Arpeggiator; Classic Whammy; Advanced Whammy; Octave Divider; Crystal Echoes; Virtual Capo.

Chromatic types distinguish NOTES/CHORDS; Diatonic harmony is monophonic. Virtual Capo explicitly supports polyphonic transposition **±24semitones** and selects100% wet; audible physical strings do not prove dry leakage. Stereo routing and generated-voice counts are separate from note handling. Arpeggiator sequences intelligent pitch shifts, not a separate synthesis engine.

Dual Chromatic feedback repeatedly shifts echoes; Quad Chromatic has no feedback; Quad Chromatic Delay feeds back after shifting, preserving each echo’s shifted pitch. One Pitch block is allowed, CPU permitting; sixteen choices are alternatives, not sixteen simultaneous blocks. Other category inventories, tracking performance and original headphone variants remain unresolved. No download ordevice operation.


### FM3 original — named chorus and compressor reference

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,25–29](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [support includes Original](https://www.fractalaudio.com/fm3-downloads/). Family reference, not an introduction date or installed-firmware test.

| Category | Named choices |
|---|---|
| Chorus:27 | Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Japan CE-2; Warm Stereo; 80’S Style; Triangle Chorus; 8-Voice Stereo; Tape Chorus; Dimension 1; Dimension 2; Dimension 3; 4-Voice Analog; 8-Voice Analog; Stereo Tri-Chorus; Dual Chorus; Tape Flanger; Japan CE-1 Chorus; Japan CE-1 Vibrato; Japan CH-1; MX234; Small Copy; Japan CE-2 Bass; Vibrato; Rockguy; MX134 Stereo |
| Compressor:19 | Modern VCA Compressor; Classic VCA Compressor; VCA FF Sustainer; VCA Bus Compressor; VCA FB Sustainer; Analog Compressor; Analog Sustainer; Compander; Dynami-Comp Classic; Dynami-Comp Modern; Dynami-Comp Soft; Dynamics Processor; JFET Studio Compressor; JFET Pedal Compressor; Optical Compressor; Econo-Dyno-Comp; Vari-Mu Tube Compressor; Rockguy Compressor; Citrus Juicer |

Dimension1/2/3 count separately. FM3 permits **two instances of each block**, CPU permitting. Chorus voices are delayed audio copies, not synth-note polyphony. More than two require a sine LFO; selecting another waveform resets voices to two. Compressor **Look-Ahead 0–2ms delays wet and dry**. Other inventories and hardware gaps remain open. No download or device operation.


### FM3 original — named delay, flanger and held-repeat boundaries

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,31–32,48](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference, not installed verification.

| Category | Named choices |
|---|---|
| Delay:27 | Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Mono Tape; Stereo Tape; Ping-Pong; Dual Delay; Reverse Delay; Sweep Delay; Ducking Delay; Vintage Digital; 2290 w/ Modulation; Ambient Stereo; Deluxe Mind Guy; Mono BBD; Stereo BBD; Lo-Fi Tape; Stereo Mind Guy; Graphite Copy Delay; Worn Tape; DM-Two Delay; Stereo Trem Delay; Wandering Delays; Pan Delay; Dual Head Tape; Surround Delay |
| Flanger:31 | Analog Mono; Analog Stereo; BBF-2; Binary Flange; Cancel Flange; Count of Flanging; Cuda Flange; D/AD 185; Deluxe Mystery; Digital Mono; Digital Stereo; Electric Mystery; FAS Flanger; Harmonoflange; Hemisflange; Lofty Flange; Manual Thru-Zero Flanger; Melodic Flange; MXF-117; Pop Flanger; Scion Stereo Flange; Spirit Flange; Starship Flanger; Step Flanger; Stereo Jet; Thru-Zero; Trippy Flanger; Tubular; Vowel Flanger; Zero Flanger; 80’s Rack Flanger |

**Diffused Delay and Zephyr are unavailable on FM3**. Delay maximum is **8seconds**, not Axe-Fx III/FM9’s16. Two instances per category remain CPU-limited. Repeat HOLD closes input; STACK leaves input open. Their feedback100% sustains repeats; lower values fade them. This is held delay audio, not separate looper memory or proven preset/power retention. Other inventories and hardware gaps remain open. No download or device operation.


### FM3 original — named filter, wah and envelope distinctions

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,45–46,110](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference, not an introduction date or installed-firmware test.

| Category | Named choices |
|---|---|
| Filter:20 | All-Pass; Auto-Wah; Band-Pass; Envelope Filter; Feedback Comb; Feedforward Comb; High-Pass; High-Shelf; High-Shelf 2; Ladder Filter; Low-Pass; Low-Shelf; Low-Shelf 2; Notch; Null; Peaking; Peaking 2; Tilt EQ; Touch-Ladder; Touch-Wah |
| Wah:9 | FAS Wah; Clyde; Cry Babe; VX846; Color-Tone; Funk Wah; Mortal; VX845; Paragon |

FM3 ceilings are **four Filter and two Wah instances**, CPU permitting. Envelope Filter responds to note attacks; Touch-Wah follows input level through decay. Auto-Wah instead uses an LFO. Ladder Filter offers low-pass/band-pass and12/24dB-per-octave modes; high resonance can self-oscillate. Touch-Ladder substitutes envelope control. These are filtering behaviors, not proof of tracked synth-note polyphony. Null retains gain/phase/pan controls without changing frequency response. Other inventories and hardware gaps remain open. No download or device operation.


### FM3 original — remaining modulation, dynamics and utility types

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,44,52,73,103,106,109](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference; installed equivalence untested.

| Category / FM3 ceiling, CPU permitting | Choices |
|---|---|
| Phaser:19; two instances | Digital Mono; Digital Stereo; Script 45; Script 90; Block 90; Classic Vibe; Stereo 8-Stage; Barber Pole; Stripe 90; Naughty Rock; FAS Vibe; Treadle Phaser; Virtuoso Phaser; Borg Phaser; Ultra-Super-Mega Phaser; Mutated Twin-Phaser; Modern Vibe; Hoodoo Vibe; RT Vibe |
| Tremolo/Panner:7; two instances | Tremolo; Bias Trem; Harmonic Trem; Optical Trem 1; Optical Trem 2; Neon Trem; Panner |
| Ten-Tap:2; one instance | Ten-Tap Delay; Rhythm Tap Delay |
| Gate/Expander:4; two instances | Classic Expander; Classic Gate; Modern Expander; Modern Gate |
| Enhancer:3; two instances | Modern Enhancer; Classic Enhancer; Stereoizer |
| Volume/Pan:2 described modes; two instances | Simple volume control (exact UI type label unverified); Auto-Swell |

Ten-Tap uses **one to ten echoes and Decay rather than feedback**; Rhythm Tap adds custom timing. Modern Gate and Auto-Swell can create slow attacks; neither establishes global expression-volume assignment. Classic Enhancer’s channel delay can cause cancellation on mono summing. Remaining category names and hardware gaps stay open. No download or device operation.


### FM3 original — named Plex types and sustained-tail processing

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,87–89](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference; installed equivalence untested.

| Group | Named choices |
|---|---|
| Core:5 | Plex Delay; Plex Detune; Plex Shift; Plex Verb; Shimmer Verb |
| Variants:40 | Ambient Depths; Bronze Harps; Cacophonizer; Celestial Shimmer; Critters; Dancing Detune; Delay Swell; Demi-Semi Delay; Detuned Space; Detuned Space 2; Discrete Echoes; Dissolving 16ths; Echo Hall; Econo Shimmer; Econo Shimmer 2; Ganymede; Gnome Shifter; Gold Harps; Golden Delay; Golden Detune; Golden Shimmer; Granular Echoes; Gritty Shimmer; Helium Shimmer; Intrigue; Lunar Detuner; Melting Delays; Mod Wash; Occult Verb 1; Occult Verb 2; Ping-Pong Reverse; Plex Tape Echoes; Reverse Oct 4; Reverse Oct 8; Reverse Plex; Sample/Hold Delay; Scintillation; Sirocco; Subtone Shimmer; The Cytherians |

**One FM3 Plex block**, CPU permitting. Plex Detune offers **±50cents/voice**; Plex Shift adds **±24semitones/voice**. Eight internal delay/shifter voices are not eight blocks or input-note polyphony. HOLD closes input while sustaining the tail; STACK admits new audio. These process audio, not a separate tracking synth or phrase-loop memory. Other inventories and hardware gaps remain open. No download or device operation.


### FM3 original — named Multi-Delay types and internal processing

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,62–68](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference; installed equivalence untested.

| Group | Named choices |
|---|---|
| Core:6 | Quad-Tap Delay; Quad Parallel Delay; Quad Series Delay; Quad Diffusor; Quad Tape Delay; Quad Tap Band Delay |
| Variants:33 | 1210; A.H. Clean Long; A.H. Clean Short; A.H. Lead Long; A.H. Lead Short; A.H. Swell Long; A.H. Swell Short; Aerosol; Ambient Quad Tape; Ambient Tape Delay; Aurora Delay; Camera Obscura; Centaurus X-3; Circular Delays; Comb Filter Delay; Dub Echo; Filtered Mod Band Delay; Kilimanjaro; L-C-R-C; Matterhorn; MD Chorus; Mono Diffuser; PCM Circular; PCM Pan; Pealing Bells; Quad Chorus; Rhythmic Bands; Shadows Taps; Space Tape; Stereo Shadows; Strange Things; Swing Ping; Ya-Ya Delay |

FM3 allows **one Multi-Delay block**, CPU permitting. Quad Parallel and Quad Series include ring modulation and comb filtering; Quad Parallel also includes diffusion/bandpass processing. **Quad Tape excludes the separate chorus subsection**. Internal taps/processors are not separate blocks or proof of synth-note polyphony. VP4-specific variants/renames are not transferred. Other inventories and hardware gaps remain open. No download or device operation.


### FM3 original — Megatap limits and Reverb pitch exclusion

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,57–58,93–95](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Family reference; installed equivalence untested.

| Block | Exact FM3 boundary |
|---|---|
| Megatap | **Four-second line,1–64 taps on FM3**, plus up to1s predelay. The last tap defines Delay Time; Feedback Tap selects the feedback point. One instance, CPU permitting. Table headline22; chapter says20+ settings without listing their names. |
| Reverb | **Integrated pitch shifting unavailable on FM3** because of CPU limits; some types consequently differ. One instance, CPU permitting. Headline79 is not a completed named census. Nine groups: Chamber,Cloud,Echo,Hall,Huge,Plate,Room,SFX,Spring; groups are not individual algorithms. |

Reverb HOLD closes input while sustaining the tail; STACK admits new audio. This does not establish phrase-loop memory or preset/power retention. Reverb’s exclusion doesnot remove the separate Pitch or Plex processing. Other categories and hardware gaps remain open. No download or device operation.


### FM3 original — Drive census and lo-fi processing

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,39–42](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf); [Original support](https://www.fractalaudio.com/fm3-downloads/). Direct family-reference check, not installed-firmware verification.

The source reconciles **87 choices:21+42+24**, expanding Timothy Up/Down/Mid into three selections. The [full shared named list](#fm9-mkii-turbo--named-drive-inventory-source-details) already transcribed elsewhere in this brand document matches these source pages. Only those names are reused: **FM3 permits two Drive blocks**, CPU permitting, rather than FM9’s three. Older dated inventories remain history. Introduction versions and installed equivalence are unverified.

**Bit Crusher**, Bit Reduce and Sample Rate establish lo-fi processing. Bit Reduce subtracts from24-bit resolution;20 produces4-bit effect processing. Sample Rate deliberately adds aliasing. Neither specifies the hardware converters or establishes synthesis. **Shimmer Drive is a boost**, not shimmer reverb. NoAmp Bass Pre removes NoAmp Bass DI’s modeled speaker emulation; these names add no physical DI connector. Other category-list and hardware gaps remain open. No download or device operation.


### FM3 original — Megatap texture and stereo-control boundaries

<a id="fm3-original--megatap-texture-and-stereo-control-boundaries"></a>

Checked **2026-11-05**, [manufacturer Blocks Guide,November2026,p58](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), explicitly covering FM3. This is a shared reference,not an installed-firmware test orintroduction-version claim.

- **Time Shape:** EXP/LOG,SIGMOID,COSINE,SINE. Time Alpha50% evenly spaces taps;lower values shorten successive gaps,higher values lengthen them. Time Randomize scatters tap positions. Amplitude shaping separately changes tap levels.
- With **Pan Shape CONSTANT**, Pan Alpha0% is left and100% right. Megatap’s **Stereo Spread0%** follows the selected pan pattern;unlike a generic width control,it does not inherently mean mono. Values close to zero can cancel some taps,according to the guide.
- **Diffusion Mix/Time** soften the input before the tap network;diffuser LFO modulation adds chorus-like movement. These are controls inside Megatap,not extra Reverb/Chorus block instances. The input envelope follower creates swells rather than universal analog expression-volume control.

Retain the FM3’s separate64-tap/four-second limits,one-block CPU ceiling andunresolved22-name inventory. Actual phase behavior,preset spillover andall-output pedal coverage remain untested.

### FM3 original — mini-display name and channel-label options

<a id="fm3-original--mini-display-name-and-channel-label-options"></a>

Checked **2026-11-05**, [manufacturer Footswitch Functions Guide,v1.3,April2022,pp6–10](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf), explicitly covering FM3 onboard functions. Historical function documentation;current installed behavior untested.

| Label role | Documented display behavior |
|---|---|
| Preset/Scene Name | First **10 characters** of the target name;number andcustom-label alternatives are offered selectively. This is not a universal10-character custom-label limit. |
| Effect labels | Long Name combines a10-character effect-name version andinstance;Short Name uses a3-character abbreviation andinstance. Channel variants can show the **current** channel or **destination** channel. Toggle labels bracket the selected channel;neither selected uses a slash. |
| Tempo | Can show function,currentBPM orcustom text. Its LED ring flashes tempo;this doesnot establish LCD color. Tap timing registers onpress even with aHold assignment. |

**Additional operating limits**, same guide pp9–10, checked2026-11-05:

| Action | Scope and practical limitation |
|---|---|
| Long Name +Channel | Some names leave no room for instance/channel suffixes;the guide recommends Short Name +Channel in those cases. A missing suffix isnot evidence the block lacks channels. |
| Reveal Hold — momentary/latching | Replaces tap labels with hold-function labels. In latching mode,a tap executes a displayed hold action andnormally exits Reveal Hold;Sticky keeps it active until switched off. This remaps access,not extra switches orscreens. |
| Amp Level & Save / Scene Level & Save | Changes the selected amp/current-scene level in steps from−2 to+2dB and **saves the entire preset**,including other unsaved parameters/bypass states. This isnot merely a temporary output trim orglobal expression-volume assignment. |

These options change content on theexisting three mini LCDs,not their count,size,resolution ortouch capability. Firmware13 equivalence andfull custom-label character capacity remain unverified. No layout edited ordevice operated.

### FM3 original — DynaCab version prerequisite and editor refresh

Checked **2026-11-05** in the [manufacturer DynaCab recovery article](https://support.fractalaudio.com/en-US/how-to-resolve-dyna-cabs-not-installed-or-incorrect-version-286538). Its FM3 table specifies **firmware12.0+ → DynaCabs1.09**. The [current FM3 download page](https://www.fractalaudio.com/fm3-downloads/) explicitly supports Original and Mark II Turbo with13.0; this is not a transfer of MKII screen or processor specifications. DynaCab data, firmware, editor and Windows drivers have separate version numbers.

The article associates **Dyna-Cabs Not Installed** and **Incorrect Dyna-Cab File Version** with required cabinet-data updating. It separately addresses a cleared hardware error with missing cabinets in the editor: update the editor and use **Refresh After New Firmware**. An editor-list omission therefore does not by itself establish absent hardware data. This is manufacturer troubleshooting guidance, not a diagnosis of this owner’s unit or proof that every similarly worded error has one cause. Installed versions and actual recovery remain untested; no file downloaded, software installed or device operated. Existing firmware12 user-slot reduction remains independently qualified.

### FM3 original — Synth tracking and generator modes

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, printed3,102](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). [FM3 support](https://www.fractalaudio.com/fm3-downloads/) includes Original; this family reference does not certify installed13.0 equivalence or introduction versions.

The **monophonic, three-oscillator Synth** offers per-voice **OFF** tracking (manual frequency/level), **ENV ONLY** (input controls level), **PITCH+ENV** (input controls pitch/level), and **QUANTIZE** (pitch snaps to notes). GUITAR/BASS selects the tracking range; BASS reaches approximatelyF♯0. These are tracking modes, not four synthesis engines or chord support.

Waveform choices are SINE, TRIANGLE, SQUARE, SAWTOOTH, RANDOM, WHT NOISE and PINK NOISE; a separate oscillator OFF conserves CPU. Oscillator OFF and tracking OFF differ. Each voice has its own filter and level. **One Synth block** is allowed on FM3, CPU permitting; three oscillators are not three tracked input notes. Actual latency and tracking quality remain unmeasured. No local download or device operation.

### FM3 original — Resonator and Ring Mod processing boundaries

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, printed3,92,97](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Family reference applicable to FM3; installed firmware and introduction versions remain unverified.

**Resonator:** four parallel comb filters; MANUAL tunes100–10,000Hz. CHORDAL sets Major, Major6, Dominant7, Major7, Minor, Minor6, Minor7, Diminished or Augmented, with root50–5,000Hz. MONO sums both inputs; STEREO routes left to resonators1–2 and right to3–4. Two FM3 instances, CPU permitting. Selected chord resonances are not input-chord recognition.

**Ring Mod:** CLASSIC, SSB UPPER and SSB LOWER. Oscillator2–2,000Hz, multiplier0.25–4×; optional pitch following with GUITAR/BASS range. One FM3 instance, CPU permitting. Chord-tracking support remains unverified; frequency shifting and ring modulation are distinct from the dedicated Synth. No local download or device test.

### FM3 original — Formant vowels and Rotary speaker controls

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, printed3,51,98](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), FM3 family reference. Installed equivalence and introduction firmware remain unverified.

**Formant** filters audio through vowel resonances, morphing between Start/Middle/End selections: **AAA, EEE, III, OHH, OOO, EHH, AHH, AWW, UHH, ERR**. A modifier can control the morph; stereo channels process independently. Three morph positions are not three oscillators or tracked notes. FM3 permits two Formant blocks, CPU permitting.

**Rotary** models drum and horn motion. Rate0 parks rotation; Low Rate Multi changes relative drum speed, and separate low/high time constants govern acceleration/deceleration. Minimum Hi Depth gives drum-only modulation. Mic Spacing0 simulates one mono microphone; Stereo Spread0 makes the effect mono. FM3 permits two Rotary blocks, CPU permitting. This processes an existing tone; it does not generate an organ instrument by itself or establish synth-note polyphony. No local download or device test.

### FM3 original — Graphic EQ accounting and four-input Mixer

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, printed3,53,59](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM3 family reference; installed equivalence and introduction versions remain unverified.

**Graphic EQ:** the chapter describes **16 choices**: 10/8/7/5-band Constant-Q or Variable-Q (eight); passive 5-band Mark,5-band,4-band,3-band and3-band Console (five);4-Band JMPre-1 (one);7 Band Pedal and7 Band Bass Pedal (two). Each band spans ±12dB. The comparison headline remains **18**; two choices are unidentified, not invented or assigned from another model. FM3 permits two GEQ instances, CPU permitting.

**Mixer:** explicitly **four stereo inputs on FM3**, tied to the four grid rows immediately left of the block, including empty rows. Four instances are allowed, CPU permitting. Per-input alignment delay reaches64samples; output can be stereo or summed mono. Mixer cannot be bypassed. The generic six-row labels do not add FM3 inputs, physical ports or simultaneous blocks. No local download or device test.

### FM3 original — headphone-variant attribution still requires original posts

Checked **2026-11-05**: the community-maintained [Fractal Audio Wiki, FM3 specifications](https://wiki.fractalaudio.com/wiki/index.php?title=Axe-Fx_III%2C_FM9%2C_FM3) supplies a more specific secondary lead, not manufacturer-authenticated hardware evidence. Its reference **82** qualifies headphone availability by production batch; attributed quote **87** describes the first run as lacking both jack and headphone circuitry, while quote **91** describes the circuit as unchanged between headphone variants. Their scope cannot be reconciled from the indexed text alone.

The search index exposed these passages, but direct page access returned403, preventing inspection of the linked original posts, authors, dates and context. Preserve all three reference numbers for recovery; do not infer serial-number boundaries, production dates, retrofit capability or identical circuitry. The existing manual describes a headphone-equipped configuration and does not establish every original unit has that socket. **Primary confirmation remains unresolved**; no new Yes/No headphone classification, stock claim or active-inventory change. No download or device operation.

### FM3 original — published environmental limits and ventilation

Checked **2026-11-05** against the [manufacturer FM3 Owner’s Manual, firmware7.x, printedp140/PDF146](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf). The cover explicitly includes **FM3 Standard and Mark II Turbo**;this is direct original-model coverage,not a sibling-only transfer. Published **operating temperature0–50°C (32–122°F)**,**storage−30…70°C (−22…167°F)** and**maximum90% non-condensing humidity** are separate environmental ratings. Storage limits do not authorize operation at those extremes.

The specifications identify an **onboard fan with side and bottom ventilation**,and require keeping those vents unobstructed. This doesnot establish fan activation thresholds,acoustic noise,water/dust protection ormeasured thermal performance. No local download,case opening ordevice test;current installed firmware andhardware condition remain unknown.

### FM3 original — switch timing and tempo averaging

Checked **2026-11-05**: [FM3 owner’s manual for7.x,explicitly covering Standard andMark II Turbo](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf),printedpp80,96,100; [Footswitch Functions Guide1.3,April2022,p10](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf). Original-FM3 applicability is explicit;installed13.x equivalence untested.

| Field | Finding / qualification | Evidence |
|---|---|---|
| Footswitch / tap and hold timing | Without Hold assigned,tap fires onpress. With Hold assigned,tap fires onrelease before timeout;holding past timeout invokes Hold without tap. **Hold Function Timeout0.25–2.00s**,default0.50s. **AUTOMATIC** fires Hold after timeout;**SWITCH UP** waits forrelease. These are command-trigger rules,not measured audio switching latency orscreen refresh. | Own7.x pp80,96 |
| Footswitch / tempo exception and averaging | Utility Tap Tempo registers the downstroke even with Hold assigned. **AVERAGE** uses10taps;**LAST TWO** uses only the last interval. More forgiving/slower changes versus more precision/faster changes are manufacturer-described trade-offs,not measured accuracy. Mini LCD may show function,BPM orcustom label;LED ring separately flashes tempo. | Guide1.3 p10;own7.x p100 |

These settings add no physical screens,extra processing slots orglobal expression-volume assignment. Custom-label character ceiling,mini-LCD dimensions andcurrent revision-specific behavior remain unverified. No switches configured,firmware downloaded ordevice operated.


### FM3 original — switching expression accessory and Stand-In scope

Checked **2026-11-05**. Mission’s [SP-1 manufacturer listing](https://missionengineering.com/shop/sp-1/) explicitly names **FM3** compatibility. The indexed manufacturer body (three-month crawl) specifies **10kΩ linear expression, TRS tip-to-wiper**, a separate **TRS latching switch** output, and two output jacks. Direct retrieval returned a privacy shell; this is retained indexed accessory evidence, not current stock or a device test. Do not substitute the momentary SP1-RJM specification.

**Accessory cable requirements:** Mission’s [EP-1/SP-1 Quick Start Guide](https://missionengineering.com/wp-content/uploads/2022/06/Mission-EP1_SP1_QS-Guide.pdf), indexed original manufacturer text rechecked2026-11-05, identifies **OUT1=expression and OUT2=footswitch**. It requires **TRS-to-TRS cables on both**, explicitly excluding mono TS and mixed TS/TRS insert cables; OUT2 may be omitted when switching is unused. The PDF endpoint returned a service-provider error on direct opening; indexed original prose supplies this dated evidence. The guide is undated; its2022/06 URL directory is not a verified revision date. It also describes passive expression with no battery/external supply, not analog audio-volume operation. Cable type is now documented, but switch-contact mapping and the expression-wiper contradiction below remain unresolved.

**Expression wiring conflict:** the same FM3 manual’s printedp12 specifies **tip=full supply voltage, ring=position return, sleeve=ground**, contrary to Mission’s indexed tip-to-wiper claim. Neither a product revision, switched wiring nor a required adapter is established by these sources. The compatibility statement does not resolve the conflicting contacts; no cable or rewiring recommendation is certified.

The [FM3 firmware7.x owner manual](https://www.fractalaudio.com/downloads/manuals/FM3/FM3-Owners-Manual.pdf), cover explicitly including **Standard**, printedpp14,88,104, documents the receiving controller separately:

- Each local Pedal socket is configured for expression, one tip/sleeve switch, or two switches using tip/sleeve and ring/sleeve. **One-switch mode disables Ring** as a source. Separate expression and switch leads therefore need separate available sockets; the socket is not documented as carrying both simultaneously. The SP-1 switch contact pinout is not specified by the checked listing, so the documented TRS cable type does not certify the switch-contact mapping.
- **Follow Hardware** preserves a latching switch’s latching behavior. **Virtual Toggle** makes momentary presses toggle; applying it to a physical latching switch can require multiple presses. Normal polarity expects momentary-make; Reverse accommodates momentary-break. These are switch settings, not expression-wiper reversal or pedal calibration.
- **Stand-In Switches** point an external switch at a programmed layout/switch, including its Tap/Hold and per-preset behavior. Editing the referenced switch changes the Stand-In’s function. This adds remote access, not another physical mini-LCD or independent audio block.

This establishes a manufacturer-listed switching-expression option and documented host configuration. It does not establish automatic wah/volume switching, global volume endpoints/recall, headphone/bypass/USB/tail/looper coverage, or current firmware equivalence. Those remain separate from calibration and switch assignment. No hardware connected, setting changed or file downloaded locally.


## FM9 MKII Turbo

<!-- firmware-pitch:Fractal Audio::FM9 MKII Turbo begins -->
### Firmware and pitch audit — Fractal Audio FM9 MKII Turbo

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-02 (manufacturer announcement month proxy). Manufacturer timeline dates Mark II Turbo announcement to February2024. Announcement month used as a release proxy; exact first shipment day unverified. [launch 1](https://www.fractalaudio.com/about/) |
| Firmware / latest verification | 12.0 — Located; latest status unverified. Current MKII Turbo product page links to this FM9 download. Firmware12.0 dated July7,2026 labels compatibility Original and Turbo without separately spelling out MKII; exact-variant installation not tested. Separate USB firmware1.04 and November2026 driver are not the main DSP firmware. [firmware 1](https://www.fractalaudio.com/fm9-downloads/) [firmware 2](https://www.fractalaudio.com/fm9/) |
| Firmware / release date | 2026-07-07 (day precision) |
| Firmware / release-to-update duration | 2.35–2.43 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo is documented polyphonic, ±24 semitones. Dedicated Pitch includes detune, chromatic/intelligent/custom harmony, whammy and octave modes with mode-specific tracking. Current family guide permits one Pitch block on FM9; polyphony is not claimed for every subtype. [pitch 1](https://www.fractalaudio.com/fm9/) [pitch 2](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) [pitch 3](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 512 writable presets, eight scenes per preset, up to four block channels; settings/subtypes recalled through channels/scenes. Family manual predates MKII; current MKII product identifies same FM9 processing family. Hardware recall untested. |
| Pitch / DSP resources | One Pitch instance shares finite resources; no verified Virtual Capo CPU percentage located. Family firmware3.x manual recommends about80% on its meter and describes excess-load muting/block-insertion safeguards. Amp, Delay and Reverb run on dedicated cores and barely affect that meter, so it is not total device utilization. MKII over10% DSP increase over original is hardware capacity, not pitch cost. |
| Pitch / qualifications | No tracking, latency, CPU or installation measurements. Family-manual resource policy is revision-qualified, not certified behavior on firmware12.0. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fractal Audio product timeline](https://www.fractalaudio.com/about/) — February2024 MKII Turbo announcement, used as release proxy. (Manufacturer timeline read).
- [FM9 MKII Turbo manufacturer overview](https://www.fractalaudio.com/fm9/) — Exact MKII page links FM9 downloads; over10% DSP versus original; pitch effects including Virtual Capo. (Manufacturer exact-model page read).
- [FM9 downloads](https://www.fractalaudio.com/fm9-downloads/) — Main firmware12.0, July7,2026; Original/Turbo compatibility label. USB firmware and driver separate. (Manufacturer current page read).
- [FM9 Owner’s Manual, firmware3.x, August2022](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) — Original/Turbo family preset/scenes/channels and CPU policy; some effects use dedicated cores. Predates MKII. (Manufacturer original PDF text read, pp2,39,48).
- [Fractal Audio Blocks Guide, November2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — FM9 one Pitch block; Virtual Capo explicitly polyphonic ±24 semitones. (Manufacturer original PDF text read previously in this research session, pp3,76–86).

<!-- firmware-pitch:Fractal Audio::FM9 MKII Turbo ends -->

<!-- model-images:Fractal Audio::FM9 MKII Turbo begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**FM9 MKII Turbo — powered-on top view**

[![FM9 MKII Turbo — powered-on top view](images/fractal-audio-fm9-mkii-turbo-top-cd9d946608dc.png)](images/fractal-audio-fm9-mkii-turbo-top-cd9d946608dc.png)

[Image source](https://shop.fractalaudio.com/products/fm9-mark-ii-turbo-amp-modeler-multi-fx-floor-unit). Official exact-model product photograph. Straight top view shows Mark II panel marking, Turbo main display, nine larger illuminated mini-displays and colored footswitch rings. Promotional display content is not evidence of installed firmware or factory-preset contents.

**FM9 MKII Turbo — rear connections**

[![FM9 MKII Turbo — rear connections](images/fractal-audio-fm9-mkii-turbo-rear-efa7dc5ad105.png)](images/fractal-audio-fm9-mkii-turbo-rear-efa7dc5ad105.png)

[Image source](https://shop.fractalaudio.com/products/fm9-mark-ii-turbo-amp-modeler-multi-fx-floor-unit). Official rear photograph supplied on the exact MKII Turbo listing; rear label itself says FM9 and does not independently identify revision. Readable: instrument IN1, balanced stereo IN2/IN3, OUT1 XLR and quarter-inch, OUT2 XLR, OUT3 quarter-inch, ground lifts, phones, PDL1–3, FASLINK II, S/PDIF in/out, USB-B, MIDI in/out-thru and AC inlet/switch. No USB channel count or electrical pinout inferred from the photo.

</details>
<!-- model-images:Fractal Audio::FM9 MKII Turbo ends -->


Partial record checked **2026-10-17**. Exact MKII Turbo offer;original/MKI seller item remains separate. Current product/store establish revision. Linked2022 manual covers original/Turbo but predates MKII display revision;historical physical figures below require current corroboration.

| Required field | Evidence / qualification |
|---|---|
| Routing / internal feedback | [November guide](#fm9-mkii-turbo--internal-feedback-pairs-and-extended-routing):two matched Send/Return pairs can recirculate processing orjoin grid sections;not physical loop jacks orphrase-loop memory. CPU/routing andglobal-volume coverage remain qualified. |
| Processing / bypass dry-path controls | [November common controls](#fm9-mkii-turbo--bypass-dry-path-and-global-mix-scope): MUTE FX IN/OUT retain Mix, Level and Balance on dry audio; THRU disengages block parameters. Mode availability varies by block. Not proof of all-output EXP attenuation. |
| Routing / Crossover split | [November reference](#fm9-mkii-turbo--crossover-routing-and-frequency-scope): two stereo two-way XVR blocks, CPU permitting; fourth-order Linkwitz-Riley filters,40–800Hz or400Hz–8kHz with×10. Separate low/high L/R levels and pans support band-specific processing, not note-tracking synthesis. |
| Manufacturer identity / revision | Four DSP cores;**10+% extra processing over original**,larger switch displays with nearly double viewing area. [Product][f9-p]. |
| Built-in / external / toe expression | No built-in treadle;**three external pedal/switch sockets**. Toe configuration unresolved. [Product][f9-p];[Store][f9-s]. |
| Knobs / footswitches / buttons | Current:**nine footswitches** and **five main-display push encoders**, explicitly named by exact MKII Turbo manufacturer store2026-10-31. Five describes editing encoders,not all rotary controls or push functions. Historical manual:**9/9/12**,six push-knobs counted once; power/ground lifts separate. Current full MKII rotary/button totals remain unverified. [Product][f9-p];[Store][f9-s];[Manual][f9-m] p.128. |
| Display | **Nine individual mini LCDs, one per onboard footswitch**, plus a separate color main display. Current exact MKII Turbo product confirms enlarged strips with almost twice the original viewing area; checked2026-10-31. Colored LED rings are separate from LCD technology. Historical main800×480; diagonal/touch unverified. [Current manufacturer](https://www.fractalaudio.com/fm9/);[Store][f9-s];[Manual][f9-m] p.128. |
| Display / historical layout views | [Own3.x manual](#fm9-mkii-turbo--historical-layout-views-and-stand-in-pointers): 12 switch definitions versus nine visible; View2 exposes three remaining definitions plus fixed return. Stand-In pointers reuse actions without extra LCDs. Current MKII/12.0 equivalence unverified. |
| Display / historical appearance controls | **August2022 firmware3.x manual,p91:** Mini-Display Contrast adjusts onboard strips;Mini-Display + Ring Brightness adjusts their combined master brightness;Invert Mini Displays selects light text on dark. These do not specify current MKII numeric ranges or independent strip brightness. [Own manual][f9-m],checked2026-10-31. |
| Display / historical tap-hold labels | [Manufacturer manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf), August2022,firmware3.x,printedpp9,78: a strip normally labels Tap; pressing the switch immediately reveals Hold,even if released before Hold executes. This is label feedback,not proof the displayed action fired. Custom labels and Reveal Hold are separate options. MKII/current-firmware equivalence remains unverified. Checked2026-11-03;no visual/device test. |
| Display / historical preset override boundaries | [Footswitch Functions Guide v1.3,April2022,pp16–17](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf),explicitly covering FM9: each preset has **24 switch definitions** controlling Tap/Hold,LCD text,ring color andlayout links. Definitions can override chosen global-layout switches or feed numbered placeholders. Globally disabling overrides is distinct from removing placeholders;both use the same24 definitions. Store the preset to retain edits. This is switch behavior,not global expression-volume assignment;MKII/firmware12 equivalence remains unverified. Checked2026-11-03. |
| Footswitch / firmware mapping compatibility | **9.0 migrates older FC Effect assignments for Multitap Delay2**; [versioned settings/restore boundaries](#fm9--effect-switch-migration-and-system-backward-compatibility). Software mappings, not extra physical switches or screens; installed version unverified. |
| Display / system-reset layout loss | [Own August2022/firmware3.x manual,printedpp73,101](#fm9--system-reset-versus-preset-erasure): **Reset System Parameters preserves presets but clears all footswitch layouts**. Clear All Presets is a separate irreversible operation. Layout restoration is separately available in FC Controllers/Onboard Switches. Current MKII/12.0 equivalence unverified;preserve customized layouts independently. |
| Controls / historical action timing | Same original/Turbo3.x manual,pp72,89–90: Tap without Hold fires on press;with Hold it fires on release before timeout. Hold normally fires after timeout (**default0.5s;adjustable0.25–2.00s**);SWITCH UP instead waits for release. These are switch-action rules,not measured audio switching latency. The manual explicitly has **eight layouts plus Master Layout Menu (Layout9)**,a historical counting distinction that may explain eight-versus-nine marketing figures but does not prove their current counting basis. |
| Expression / exact MKII regional hardware rating | [Okada’s exact FM9 MARK II Turbo specifications](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo),checked **2026-11-01**,list **three¼-inch TRS pedal jacks**,**center-wiper10–100kΩ**,andnormally-open/closed,latching/non-latching switch support. Center-wiper wording alone does not map tip/ring/sleeve;the historical manual’s wiring remains independently qualified. This corroborates current exact-model connector/resistance support regionally,not global-volume firmware equivalence orM-VAVE compatibility. |
| Expression / historical switch wiring and mode | Original/Turbo3.x manual **pp12,96**: a single external switch makes/breaks **tip–sleeve**,using a TS guitar cable. Select SWITCH rather than EXPRESSION;match OPEN/CLOSED polarity andchoose FOLLOW HARDWARE or VIRTUAL TOGGLE (momentary behaves as toggle). Switches need no pedal calibration. This does not establish combined continuous expression + toe on one jack orcurrent MKII/firmware12 equivalence. [Original manual][f9-m],indexed original text checked2026-11-03. |
| Expression / startup-value boundary | **Same manual p98:** External Control1–16 Initial Value applies only to MIDI CC assignments and explicitly excludes local/FC pedals or switches. It cannot prove analog-pedal startup recall. Global volume endpoints and current MKII/firmware12 behavior remain unverified. |
| Expression / increment versus continuous volume | **Historical3.x manual,p100:** Output1/2 Volume Increment/Decrement changes the current block MAIN by **1dB per trigger and saves the preset**,including other unsaved edits. Intended momentary MIDI values:127on/0off. Manufacturer warns an expression sweep may produce **±20dB** changes;this is not a continuous pedal range. Separate global Input/Output Volume roles remain distinct. Exact MKII/firmware12 equivalence unverified. [Own manual][f9-m],checked2026-11-03;no commands sent. |
| Dimensions / weight | **513W×237D×89H mm;5.44kg**, large, now explicitly published for **MKII Turbo by regional distributor Okada**. Its exact-model page also says body dimensions/mass are unchanged from Turbo. Historical manufacturer figures match; direct current manufacturer MKII physical certification and measured plug clearance remain unverified. [Okada exact model](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo), checked2026-10-31;[historical manual][f9-m] p128. |
| Simultaneous blocks / category choices | Two amp blocks,four channels each;**325+ amp choices**,57+drive,50+reverb current product headlines. CPU-dependent concurrency,current category census unresolved. [June2023 FM9 type/instance table](#fm9--historical-block-inventory) is retained below,not current MKII certification.2022manual instead59+drive/60+reverb;retain revision/source conflict.14×6grid is not84 guaranteed effects. [Product][f9-p];[Manual][f9-m] p.2. |
| Preset / factory / user memory | **512 presets,8 scenes,four channels in most blocks**. Historical manual permits overwriting every location. Current manufacturer support documents **384 factory-loaded editable locations for the FM9 family**,not an additional protected bank;exact MKII shipping/installed contents remain unverified. [Factory-filling qualification](#fm9-mkii-turbo--manufacturer-family-factory-filling);[Store][f9-s];[Manual][f9-m] p.39. |
| Categories / newer guide | **November2026** reference choices/FM9 instance ceilings now [tabulated separately](#fm9--november-2026-block-comparison);37 supported block rows. Not summed concurrency orinstalled firmware census. EarlierJune2023 figures remain historical. |
| Category choices / Phaser | [November guide’s 19 named types](#fm9-mkii-turbo--named-phaser-types-and-stepped-modulation-source-details), with two FM9 block instances, CPU permitting. Stereo phasing, stepped LFO and Barber Pole are modulation/filter processing; no synth-tracking inference. Current installed-library equivalence unverified. |
| Category choices / Chorus and Compressor | [Named November inventories](#fm9-mkii-turbo--named-chorus-and-compressor-source-details): 27 Chorus selections (Dimension1/2/3 counted separately), 19 Compressor selections; two instances of each, CPU permitting. Chorus delay voices are not synth polyphony. Compressor Look-Ahead0–2ms delays wet and dry. Installed-content equivalence unverified. |
| Category choices / Delay and Flanger | [Named November inventories](#fm9-mkii-turbo--named-delay-and-flanger-source-details): 29 Delay and31 Flanger types; two instances each, CPU permitting. Delay HOLD/STACK captures a repeat buffer with different input behavior; not a separate looper. Installed-library equivalence unverified. |
| Category choices / Filter and Wah | [Named November inventories](#fm9-mkii-turbo--named-filter-and-wah-source-details): 20 Filter types/four FM9 instances; nine Wah types/two instances, CPU permitting. Envelope and stepped filters differ from synth tracking; installed-library equivalence unverified. |
| Category choices / Gate and Enhancer | [Named November types](#fm9-mkii-turbo--named-gate-and-enhancer-source-details): four Gate/Expander types/four FM9 instances; three Enhancer types/two instances, CPU permitting. Automatic gate swells are not expression-volume assignment; widening modes have different mono-summing behavior. Installed-library equivalence unverified. |
| Category choices / Tremolo and Ten-Tap | [Named November inventories](#fm9-mkii-turbo--named-tremolo-and-ten-tap-source-details): seven Tremolo/Panner types and two Ten-Tap types; two FM9 instances of each, CPU permitting. Triggered modulation and rhythmic echoes are not synth tracking; installed-library equivalence unverified. |
| Special processing / Reverb hold and pitch | [November reference limits](#fm9-mkii-turbo--reverb-hold-and-pitch-source-details): HOLD closes input; STACK keeps input open. Spring lacks pitch/modulation controls; Plate lacks Pitch Position. Guide headline79 choices is not a completed named census. Two FM9 instances, CPU permitting; installed equivalence unverified. |
| Category choices / Plex Delay | [45 named November choices](#fm9-mkii-turbo--named-plex-delay-source-details): five core types plus40 variants; one FM9 block, CPU permitting. Plex Detune±50cents versus Plex Shift±24semitones; eight internal lines/voices are not eight blocks or input-note polyphony. Installed equivalence unverified. |
| Category choices / Multitap Delay | [39 named November choices](#fm9-mkii-turbo--named-multitap-delay-source-details): six core types plus33 variants; two FM9 instances, CPU permitting. Quad Parallel/Series offer comb and ring processing; Quad Tape excludes the individual chorus section. Installed equivalence unverified; VP4-specific variants not transferred. |
| Category choices / Drive | [87-choice November reconciliation](#fm9-mkii-turbo--named-drive-inventory-source-details): grouped Timothy Up/Down/Mid expanded to three selections; three FM9 instances, CPU permitting. Bit/sample-rate reduction is distortion processing; not synthesis. Installed equivalence unverified; older counts retained. |
| Routing / Mixer and Multiplexer | [Source-qualified routing](#fm9-mkii-turbo--mixer-multiplexer-and-historical-count-conflicts-source-details): Mixer combines sources; Multiplexer selects one. Historical Mixer4-input versus November6-input descriptions remain unresolved. Four Mixer/two Multiplexer instances, CPU permitting; shared-guide Input4 is not an FM9 connector. |
| Category choices / Megatap and Volume-Pan | [November reference limits](#fm9-mkii-turbo--megatap-and-volume-pan-source-details): Megatap22 types/two instances, with64 taps on FM9; Volume/Pan two types/four instances. CPU limits apply. Auto-Swell is envelope processing, not global pedal assignment; installed equivalence unverified. |
| Special processing / Megatap texture | [November pattern and envelope controls](#fm9-mkii-turbo--megatap-pattern-and-envelope-boundaries) distinguish shaped echoes, input-only swells and tap panning; Spread0% is not a forced-mono setting. CPU/firmware qualifications remain. |
| Category choices / Graphic EQ evidence gap | [November prose versus table](#fm9-mkii-turbo--graphic-eq-count-gap-source-details): table18/four FM9 instances, but chapter prose accounts for16 described choices. Two remaining names unverified; no complete18-name census claimed. Stereo EQ±12dB/band; Q shapes bandwidth, not note tracking. CPU/firmware qualifications retained. |
| IR / NAM / captures | **2200+factory cabs,1024user IRs**,UltraRes/DynaCab.2022manual lists WAV/IR/SYX import and16scratchpads. [Cab-Lab 4 conversion/export](#fm9-mkii-turbo--cab-lab-4-conversion-and-persistent-ir-storage) explicitly names FM9 and permits mono deconvolved WAV at any source rate/depth,exported as .syx/.ir through FM9-Edit. This narrows the computer-workflow gap;universal direct-hardware formats,length limits andMKII firmware minima remain unresolved. Native NAM,converted NAM,user amp capture import unverified. [Store][f9-s];[Manual][f9-m] p.2. |
| Synth / acoustic | **Three-oscillator monophonic Synth**,one block/four stored channels inJune2023 guide;[waveforms andtracking modes](#fm9--oscillator-synthesis-versus-polyphonic-tracking). [November guide’s QUANTIZE andoscillator controls](#fm9-mkii-turbo--november-synth-tracking-and-oscillator-controls) extend the reference,not input polyphony. Acoustic/piezo routing documented historically;dedicated acoustic simulation remains unverified. Current MKII equivalence untested. [Product][f9-p];[Manual][f9-m] p.38. |
| Special sound / filtering | [Formant, Resonator and Ring Mod distinctions](#fm9--formant-resonator-and-ring-mod-distinctions), November2026 reference; not extra Synth engines or installed-firmware verification. |
| I/O | Instrument¼-inch input;two balanced stereo¼-inch input pairs;three stereo outputs:Out1 XLR+Humbuster¼-inch,Out2 XLR,Out3 Humbuster¼-inch;phones;three pedal jacks;FASLINKII;S/PDIFin/out48kHz. Manual addsUSB-B,MIDIDINin/out-thru,mains. Humbuster is not ordinary balanced output. [Product][f9-p];[Manual][f9-m] pp.21–22,128. |
| I/O / revision-qualified electrical ratings | [Okada exact MKII specifications](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo), checked **2026-11-03**, give **1MΩ** inputs: instrument maximum **+16dBu**, Inputs2/3 **+20dBu**. Outputs1/2/3 each list **600Ω,max+20dBu**. [Own Original/Turbo3.x manual,PDFp133][f9-m] corroborates these figures historically; regional MKII data is not direct current manufacturer certification or our measurement. |
| I/O / headphone rating scope | Same two sources specify **¼-inch stereo,35Ω output impedance**. This is source impedance, not a headphone-load recommendation. Minimum/recommended load,power and universal EXP attenuation remain unverified. |
| I/O / regional connector conflict | Okada's Out2 row additionally lists **Humbuster¼-inch jacks**. The [current MKII-headed manufacturer I/O description][f9-p] instead specifies one XLR auxiliary pair and one¼-inch auxiliary pair;the older manual assigns **Out2=XLR only,Out3=¼-inch**. Retain that manufacturer-backed inventory;do not add regional extra jacks without primary corroboration. |
| USB functions | **8×8audio plusUSB MIDI**,record/play/reamp;computer playback1/2→main outs,3/4→Out2,5/6→Input1 block,7/8→USB grid block. Direct output playback and grid processing are different routes;see [routing qualification](FRACTAL-AUDIO.md#fm9--usb-playback-and-record-routing). Distinct from FM3 proprietaryCOMM-only MIDI limitation. USB audio does not prove USB power. [Product][f9-p];[Store][f9-s]. |
| Power / battery / USB operation | Historical manual:**90–264VAC,47–63Hz,<40W**;CR2032backs memory,not operating battery. **Exact MKII regional corroboration:** [Okada](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo) specifies **90–264VAC,47–63Hz,≤40W**,checked2026-11-01. Preserve its inclusive≤40W versus the historical manual’s<40W;neither is our measurement. Direct current manufacturer confirmation andactual draw remain unverified. DCpolarity/current not applicable to mains inlet;USB/battery operation unverified. [Manual][f9-m] p.128. |
| Editor platforms / drivers | **FM9-Edit Mac/Windows**,full editor/librarian. Current1.03.22,2026-08-25;macOS10.13+Intel/M1. Windows page requires10+ and says **64-bit only**,but also links **32-bit Version1.03.22**;supported32-bit scope unresolved. Windows7may work but is officially unsupported. Driver ARM support does not certify a native ARM editor. Mobile/Linux editor unresolved. [Editor][f9-e],rechecked2026-10-31;no installer fetched. |
| Firmware / software revision | Downloads list**12.0,2026-07-07**,original/Turbo compatible;requires latest editor. [MKII product-linked downloads](#fm9-mkii-turbo--current-product-linked-driver-listing) now list WindowsUSBdriver6.20,2026-11-04,Windows10+x86/x64/ARM;older7/8need5.12. Earlier6.16 listing retained below. Factory presets9.02,2025-06-04,target9.x+. USBfirmware1.04separate hardware-revision update. Installed firmware unknown;manual remains3.x. [Downloads][f9-d]. |
| IR / newer processing limits | [November2026 guide](#fm9--november-guide-cabinet-and-looper-limits):two cabs perCab block,1024-sample DynaCabs,FullRes unsupported. Individual IR blend differs from Cab master Level;source-file imports/storage remain separately qualified. |
| Firmware / DynaCab data compatibility | Current support table specifies **FM9 firmware11.0+ → DynaCabs1.09**;the downloads page currently lists firmware12.0. Missing/incorrect DynaCab data can produce a startup error. This is cabinet-data compatibility,not a firmware version,additional user-IR capacity or amp-capture format. Support uses FM9-Edit’s embedded Fractal-Bot for transfer;the latest editor and Refresh After New Firmware are advised if hardware is updated but editor cabinets remain absent. No file downloaded,update performed or device tested. [Manufacturer support](https://support.fractalaudio.com/en-US/how-to-resolve-dyna-cabs-not-installed-or-incorrect-version-286538);[downloads][f9-d],checked2026-10-31. |
| Footswitch / bank loading and LCD scope | [Manufacturer Footswitch Functions Guidev1.3,April2022,pp3–4](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf),checked2026-11-04,explicit FM9 scope,predatingMKII: global **Bank Size1–12** groups presets for footswitch access,not extra storage banks. Bank Select/Toggle/Inc-Dec **Preset Load=None** only changes bank;**First** loads its first preset;**Current** loads the corresponding active within-bank position. Bank Inc/Dec offers step,wrap andlimits;limits are globally disabled bydefault andrequire Bank Switch Limits enabled. Mini labels can show current/destination bank,custom text,action orboth toggle numbers. These are configurable behaviors,not a fixed factory preset−/+ pair;currentMKII/firmware12 equivalence unverified. |
| Controls / current factory navigation | Current **MKII-headed product page**,checked2026-10-31,describes an out-of-box preset-selection layout,one-switch access to Scenes,Tap/Tuner,and Master Layout Menu access to effects/looper layouts;OMG9-style setup is an option. This corroborates current navigation capabilities,not a dedicated factory preset−/+ pair or unchanged2022 switch mapping. Current page/store text publish no dimensions;historical figures remain qualified. [Current product][f9-p];[Store][f9-s]. |
| Practical features | Current product lists**two-minute looper**,eight tap/hold switch layouts,up to twoFC6/FC12controllers;store claims gapless switching; [firmware6.00 prerequisites](#fm9--gapless-switching-prerequisites) now documented, not an unconditional all-preset guarantee. The [November2026 guide](#fm9--november-guide-cabinet-and-looper-limits) documents stereo,120seconds andFULL/HALF playback;HALF lowers pitch an octave,not a proven doubled recording capacity. Drums,loop retention andinstalled behavior remain unverified. [Historical spillover requirements](#fm9--historical-spillover-requirements-and-channel-memory) are separate from gapless switching. [Product][f9-p];[Store][f9-s]. |
| Bass capability | Exact MKII Turbo store explicitly supports guitar/bass;shared bass,not inferred from amp controls. [Store][f9-s]. |

### FM9 — historical block inventory

Checked2026-10-31: [manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),June2023,p3,linked by current FM9 page. **Historical FM9 column**,not firmware12/MKII certification. Types are choices; instances are per-type ceilings subject to DSP,not an additive simultaneous guarantee.

| Block | Types | Instances |
|---|---:|---:|
| Amp | 309+ | 2 |
| Cab | 2150+ | 2 |
| Chorus | 17 | 2 |
| Compressor | 16 | 2 |
| Crossover | 1 | 2 |
| Delay | 27+ | 2 |
| Drive | 65+ | 3 |
| Enhancer | 3 | 2 |
| Filter | 15 | 4 |
| Flanger | 31 | 2 |
| Formant | 1 | 2 |
| Gate/Expander | 3 | 4 |
| Graphic EQ | 16 | 4 |
| Input | 1 | 4 |
| Looper | 1 | 1 |
| Megatap | 20 | 2 |
| Mixer | 1 | 4 |
| Multi-Delay | 34+ | 2 |
| Multiband Comp | 1 | 2 |
| Multiplexer | 1 | 2 |
| Output | 1 | 3 |
| Parametric EQ | 1 | 4 |
| Phaser | 16 | 2 |
| Pitch | 16 | 1 |
| Plex Delay | 44 | 1 |
| Resonator | 1 | 2 |
| Return | 1 | 2 |
| Reverb | 66+ | 2 |
| Ring Mod | 1 | 1 |
| Rotary | 1 | 2 |
| Scene MIDI | 1 | 1 |
| Send | 1 | 2 |
| Synth | 1 | 1 |
| Ten-Tap Delay | 2 | 2 |
| Tremolo | 5 | 2 |
| Volume/Pan | 1 | 4 |
| Wah | 8 | 2 |

That revision lists zero FM9 instances for Dynamic Distortion,IR Player,RTA,Tone Match,Vocoder. Later availability requires checking; absence here is not a current No. Published amp prose290+ versus Types309+ conflicts internally. Current57+drive/50+reverb headlines remain separate.

### FM9 MKII Turbo — separate IDR asking-price evidence

| Condition / access | Amount | Exact hardware offer / qualifications |
|---|---:|---|
| Condition-unverified indexed retail ask | **Rp44.395.000** | [Hurtrock Music Store Bandung,seller11170212/item25331147281](https://shopee.co.id/Fractal-FM9-MKII-Turbo-Amp-Modeler-Multi-FX-i.11170212.25331147281). KotaBandung;two-week search index exactMKII Turbo title;direct reader JavaScript shell. Checked2026-10-17;current stock,new/used,variant,bundle,warranty,voucher,authenticity andinstalled firmware unverified. Late-delivery compensation not an applied discount. |
| Separate Indonesian retailer; condition/stock unresolved, checked2026-11-03 | **Rp43.200.000** | [Melodia exact FM9 MKII Turbo,SKU FAS-019](https://www.melodiamusik.com/product/fractal-fm9-mkii-turbo-amp-modeler-multi-fx-copy-2/). Opened last-month product snapshot says **Pre-order** and asks customers to check stock;[catalogue search snapshot](https://www.melodiamusik.com/shop/tag/fractal/) says **Tersedia**,with two same-title entries. Branch/variation equivalence and snapshot chronology are unresolved;neither proves live stock. Rp54.000.000 crossed reference,20% label and432000M-Points are not independently validated savings. New/used condition,working state,bundle,accessories,warranty region,installed firmware,voucher,shipping/tax andcheckout total unverified. Non-Shopee ask;retailer specifications do not replace manufacturer evidence. |
| Verified new IDR | ? | Retail identity does not establish new condition. |
| Verified used IDR | ? | No qualified offer. |

Rp36m seller1354606623/item43322190869 titlesFM9MKI and has inconsistent oldFM3 URL slug;not a Turbo offer. Preset packs and accessories excluded.

[f9-p]: https://www.fractalaudio.com/fm9/
[f9-s]: https://shop.fractalaudio.com/products/fm9-mark-ii-turbo-amp-modeler-multi-fx-floor-unit
[f9-m]: https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf
[f9-d]: https://www.fractalaudio.com/fm9-downloads/
[f9-e]: https://www.fractalaudio.com/fm9-edit/

Official sources read2026-10-17;manual2022-08,firmware3.x,original/Turbo cover. No file/software/firmware downloads or hardware operations. Remaining:MKIIphysical corroboration,category/concurrency census,display,IRlimits,NAM/captures,looper qualifications,drums,power-operation andqualified condition/stock evidence. One new partial record,not full verification.

### FM9 MKII Turbo — revision-qualified global-volume screening (2026-10-28)

[Own FM9 manual][f9-m], August2022 firmware3.x, printed pp10–11: MIDI/Remote→Other assigns PEDAL1/2/3 to global Input1/2/3 or Output1/2/3 Volume, without per-preset modifiers. Output control includes tails; input control changes gain-dependent behavior. Cover specifies original/Turbo, not MKII: **current MKII/firmware12 equivalence remains unverified**. This is FM9 evidence, not borrowed FM3 behavior.

Own pedal specification: TRS10–100kΩ; tip supply/ring return/sleeve ground. Volume endpoints, position recall, bypass/phones/recorded-loop coverage remain unknown. Existing513W×237Dmm exceeds preference;the later Okada exact-MKII finding supplies regional corroboration,while direct current manufacturer confirmation remains open. Dedicated phones are already documented; sequential onboard preset down/up is not newly verified. No device operated or firmware installed.

### FM9 — preset navigation and mini-display functions

Checked2026-10-31: [manufacturer Footswitch Functions Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf),**v1.3,April2022,printedpp2,5–6**,explicitly includes FM9 onboard switches. It predates MKII;current firmware12 equivalence and default assignments remain unverified.

| Field | Documented capability / qualification |
|---|---|
| Controls / configurable preset down-up | **Preset Increment/Decrement** supports step**+1 or−1**,configurable wrap and lower/upper preset limits. This is a documented sequential-preset function distinct from Bank Inc/Dec;assign through EZ or Edit Layout/Switch. It does not prove an untouched factory layout already supplies a dedicated down/up pair. |
| Display / preset-switch labels | Available labels depend on function: target name/number,bank position,custom text,toggle-pair numbers,current/destination name or number,and action/step size. Names use the **first10characters**. A configurable label is not another physical LCD or a published strip diagonal. |

### FM9 — USB playback and record routing

Checked **2026-10-31**,current [MKII-headed manufacturer product page][f9-p]. Channel direction below is from the computer viewpoint;not physical input numbering.

| Direction / channels | Documented route |
|---|---|
| Record1/2 | Processed main outputs |
| Record3/4 | Output2 |
| Playback1/2 | Main outputs,mixed with preset-processed audio |
| Playback3/4 | Second physical stereo output |
| Playback5/6 | Input1 grid block,reamp route |
| Playback7/8 | Special USB grid block,for routing/reamping |

Product text also permits recording Input1 DI and either stereo auxiliary input,but does not assign their channel numbers in this paragraph. Do not infer those assignments. Direct output playback does not establish passage through a preset Volume block;global analog-pedal coverage of USB playback,phones,bypass,tails and recorded loops remains unverified. No interface/device test or download.

Exact Hurtrock Shopee item rechecked2026-10-31:search still showsRp44.395.000 in a last-month cache;direct page remains JavaScript-only. This corroborates the historical ask,not current stock,condition or checkout price.

### FM9 — historical stereo-looper and level boundaries

Checked2026-10-31 against [manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),June2023,printedpp50–51. It explicitly includes FM9;this is historical documentation,not current MKII/firmware12 verification.

| Field | Evidence / qualification |
|---|---|
| Looper / stereo and editing | Stereo looper,**120seconds maximum for FM9**,with reverse,trim,threshold recording,beat quantization andundo/redo of the latest layer during playback. **Undo while stopped erases all loop data**;ordinary Erase is available only while stopped. No inferred half-speed duration,nonvolatile storage orpreset-change retention. [Guide pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). |
| Looper / level and filter boundaries | Playback Level controls recorded-loop output;Dry Level controls signal passing through;Overdub Level attenuates older layers during overdubbing. **0dB prevents deliberate layer decay,but accumulated layers can clip**. Low/High Cut filter playback only,not newly recorded material. These are block controls,not proof ofglobal analog-pedal attenuation ofloops,phones orUSB. [Guide p51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). |


### FM9 — manufacturer family-table scope and capture distinctions

Checked 2026-10-31 against the [manufacturer family comparison](https://www.fractalaudio.com/family/). Its column says **FM9 Turbo**, not explicitly MKII; its older amp/count wording is not a firmware12 inventory.

| Field | Published distinction / qualification |
|---|---|
| IR / capture creation versus loading | The table says **No onboard IR Capture or Tone Matching for FM9**, but permits loading IRs captured on Axe-Fx III and exported Tone Match captures. This is documented cabinet/filter-data interoperability, not native NAM, a NAM converter or an onboard nonlinear amp-cloning engine. Exact current MKII format/length and firmware equivalence remain unverified. [Family table](https://www.fractalaudio.com/family/). |
| Controls / Global Blocks distinction | FM9’s **Global Blocks:No** is a different feature from the MIDI/Remote global Input/Output Volume roles in its own manual. Do not convert it into No global pedal-volume assignment. [Family table](https://www.fractalaudio.com/family/). |
| Display / layout-count conflict | Family table says **nine sets of switch layouts**, while the current FM9 product page says **eight layouts**. These are switch configurations, not extra LCDs; counting convention/revision is unresolved. Nine physical switches/LCDs remain separately documented. [Family table](https://www.fractalaudio.com/family/);[FM9 product](https://www.fractalaudio.com/fm9/). |

The family table repeats513W×237D×89Hmm and5.44kg for its FM9 Turbo column;this is additional manufacturer corroboration for that named version,not an explicit MKII physical specification. No downloads ordevice test.

### FM9 — layout count, LCD functions and preset overrides

Checked **2026-10-31** in the [manufacturer Footswitch Functions Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf),v1.3,April2022,pp10–11,16–17,23. FM9 is explicitly included;current MKII/firmware12 equivalence is not established.

| Field | Documented distinction / qualification |
|---|---|
| Display / hold-function reveal | Reveal Hold displays hold actions across the mini LCDs. Momentary and latching modes are available;ordinary latching exits after executing an action,while Sticky keeps it active. These are alternate displayed functions,not additional screens. |
| Controls / ninth-layout basis | Disabling the **Master Layout Menu** makes that slot available as **Layout9**. This supplies a historical counting basis for eight ordinary layouts versus nine including the menu slot;it does not prove the current family/product pages use this convention. |
| Controls / preset overrides | Layouts are global,but presets hold **24 switch definitions**,usable as overrides or numbered placeholders. They can change tap/hold actions,labels,ring colors andlinks. Overrides can be disabled globally;placeholders are a separate mechanism. Neither establishes global analog-volume assignment. |
| Controls / linked layout timing | FM9 offers three layout-link targets:onboard switches andtwo external FC controllers. A link executes after its primary action,on switch release;it is not a configurable delay. |

Exact MKII dimensions,mass andcomplete physical control count remain unverified. No download,device operation orpreset modification.


### FM9 — continuous volume versus saved level steps

Checked **2026-10-31**,[own FM9 manual][f9-m],August2022 firmware3.x,printedp100. Original/Turbo scope;current MKII/firmware12 equivalence remains unverified.

| Field | Documented distinction / qualification |
|---|---|
| Expression / continuous global role | Input1–3 and Output1–3 Volume control corresponding block levels globally. These roles differ from the separate Output1/2 Volume Increment/Decrement functions. |
| Expression / saved output-level steps | Increment/Decrement changes the currently loaded preset’s output-block MAIN level in **1dB steps and saves the preset**,including other unsaved parameters/bypass states. The manual specifies momentary-switch CC127/0 control and explicitly excludes expression-pedal use,which can cause a large level change in one sweep. These steps do not establish continuous pedal endpoints or a universal minimum/maximum. |

No device was operated or preset saved. The current support page still links this2022 manual;its newer factory9.02 package listing alone does not prove factory-filled count.

### FM9 — historical USB recording selectors and clock

Checked **2026-10-31**, [own manual][f9-m], August2022 firmware3.x Original/Turbo, printed pp26,29,94,96,128. Current MKII/firmware12 equivalence remains unverified.

| Field | Documentation / qualification |
|---|---|
| USB / recording selectors | Re-amping tutorial records the unprocessed Instrument input on **computer Input5**, separately from processed1/2. **USB7/8 Record Source selects analog Input2 or Input3**. This fills the historical channel mapping omitted by the current product paragraph; do not infer a current MKII default. |
| USB / playback and clock | USB Output Mapping can swap playback1/2 and3/4 between physical Out1 andOut2. USB Audio Class2.0,8×8,**fixed48kHz**; S/PDIF external clock requires a valid48kHz input stream. |
| USB / level controls | Four playback-pair trims span **−40 to+20dB**. OUT1 hand control adjusts processed audio and computer playback together in the documented monitor setup. These controls do not prove global analog-EXP attenuation of USB returns,headphones,bypass or recorded loops. |

No file downloaded, driver installed or device operated.

### FM9 MKII Turbo — regional physical and mini-display specifications

Checked **2026-10-31**, [Okada’s exact MKII Turbo page](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo). This is regional-distributor evidence, not a newly revised manufacturer manual or a hardware measurement.

| Field | Published distinction / qualification |
|---|---|
| Display / mini-display dimensions | Reports enlargement from **36×12.5mm (1.4×0.5in)** to **50×17.5mm (1.9×0.7in)**; displayed character height4.6→9.2mm. These are two-axis dimensions, not diagonals. Active-area boundaries, color depth and touch remain unverified. Manufacturer’s own MKII page independently confirms almost twice the viewing area, without these exact dimensions. |
| Body / exact revision | Explicit MKII specification **513W×237D×89Hmm;5.44kg**, and unchanged body dimensions/weight versus Turbo. This narrows the earlier exact-model corroboration gap on a distributor-qualified basis. It exceeds200W×140Dmm; current direct manufacturer corroboration remains open. |

Earlier unknowns above retain their historical source scope; this supplement supplies the new regional evidence. No sibling-model transfer, download or device test.

### FM9 — headphone route and conditional output copying

Checked2026-10-31 in the [manufacturer FM9 manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf), August2022 firmware3.x Original/Turbo, printedpp21,95,100. Current MKII/firmware12 equivalence remains unverified.

Headphones monitor **Output1**. Combined with the documented global Output1 Volume target at the Output1 block, this supports a **routing inference** that processed grid audio reaching that block is attenuated in headphones. A looper routed through that block should follow the same control; alternate routes are not covered. Neither inference proves numeric endpoints, pedal-position recall, bypass behavior or attenuation of separately mixed direct USB playback. No device test confirms it.

**Output2 Copy Output1** creates an extra copy with its own front-panel level control, but **only when the preset has no Output2 block**. It explicitly excludes USB audio. Therefore enabling this global switch alone does not certify identical Out2 routing or volume coverage across arbitrary presets. Output mode (stereo/sum/copy-left) also excludes direct USB audio, while nominal Output1/2 level selection does affect USB levels. These are separate controls and routes.

No download, preset edit or hardware operation.


### FM9 MKII Turbo — firmware-qualified LCD contrast

Checked2026-10-31. The [manufacturer-authored release-notes PDF reproduced on Manuals+](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf) identifies FM9 firmware12.00,2026-07-07,DynaCabs1.09, matching the [current manufacturer listing](https://www.fractalaudio.com/fm9-downloads/). Evidence comes from the original PDF text, not the host’s shortened HTML summary or generated answers.

- **12.00**,PDFp2: FM9 Mk II footswitch-LCD contrast default changed **50%→60%**. This establishes a revision-specific default, not the complete adjustment range, independent brightness or physical measurement.
- **11.00**,PDFp5: Mk II mini-LCD contrast adjustment changed for finer control over a more usable range. Numeric endpoints remain unspecified.
- **10.00**,PDFp6: reduced rear-panel pedal-input filtering for faster response to rapid movement. No timing figure or changed wiring/volume-assignment scope is established.
- **12.00**,PDFp2: fixes rare muting during preset/scene/channel changes. This is a release-note claim, not a hardware validation of tail, bypass or global-volume coverage.

Installed firmware remains unknown. Global pedal-volume endpoints and recall remain unresolved; absence of a change in selected release sections does not certify historical behavior across all later revisions. No package downloaded, firmware installed or device operated.


### FM9 — gapless switching prerequisites

The [manufacturer-authored release PDF](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf), whose12.00 identity was checked above, records **6.00,2024-02-09** (PDFp21) introducing gapless preset/scene/channel switching.

Global Settings offers **Off**, **Channel & Scene**, and **All**. For gapless preset changes, the notes require **All**, Global Spillover **All**, and presets saved under the running firmware. They require resaving even without other edits and warn that the resulting preset is no longer compatible with earlier firmware. This documents conditions, not a guarantee for arbitrary unconverted presets or physical testing of a current MKII.

Gapless transition, delay/reverb spillover, looper continuity and global analog-volume assignment are separate capabilities. This finding does not establish retained loop recordings, continuous pedal endpoints, startup recall or universal output coverage. Historical manual3.x remains separately qualified. No save, update, download or hardware operation was performed.


### FM9 — historical spillover requirements and channel memory

Checked **2026-11-04**, [manufacturer manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf), **August2022,firmware3.x,Original/Turbo,printedpp91,121**. Current MKII/12.0 equivalence unverified;the later6.00 gapless prerequisites above retain separate scope.

- Block bypass: **MUTE FX IN**,or **MUTE IN** in parallel,preserves tails. Channels share effect memory;changing delay time/reverb size can disturb tails.
- Preset changes: enable the global spillover option anduse the same block type **and instance number** in both presets. Settings,grid placement,bypass state/mode also matter;different delay times can reshape existing echoes.
- The3.x menu is **Off/Delay/Reverb/Both**,defaultOff;it doesnot govern scene/individual-switch spillover. Do not silently substitute these old labels for6.00’s **All** prerequisite.

This narrows switching behavior,not analog-pedal coverage,loop retention ormeasured seamless performance. No device/settings operation.

### FM9 — scene recall and channel-specific Scene Ignore

Checked **2026-11-04**, [manufacturer FM9 manual,August2022 firmware3.x,printedpp55–56,97–98](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Cover explicitly includesOriginal andTurbo;MKII/current12.0 equivalence untested.

- **Scene Revert Off**,default,retains unsaved scene changes while staying in thepreset. **On** discards changes when another scene loads andrecalls saved state onreturn. Changing/reloading presets can also discard edits;this is not automatic persistent saving orpedal-position recall. SETUP changes need noSTORE,unlike preset edits.
- **Scene Ignore**,introduced3.0,is **per channel**. Anignored block no longer accepts scene bypass/channel commands butremains manually controllable. Entering anignored channel can therefore prevent subsequent scenes fromselecting another channel until manual control intervenes. It isnot adevice-wide scene disable ormore processing capacity.
- **Ignore Redundant PC** is separate. With itOff,aPC reloading thecurrent preset discards edits;On ignores redundant PCs. WithPC mapping,an altered scene can still return tothe mapped scene without reloading thepreset. This is MIDI recall behavior,not aclaim ofgapless audio oruniversal state retention.

No settings changed orMIDI sent. Global expression-volume endpoints/output coverage,current library andqualified exact-revision offers remain open;otherqueues retained.

### FM9 — November 2026 block comparison

Checked **2026-11-03**: [manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), **November2026**, p3. **Reference type choices / FM9 instance ceiling**, CPU-limited;not summed concurrency orinstalled inventory. The column names FM9,not a specific MKII firmware. EarlierJune2023 evidence remains historical.

| Block | Types/instances |
|---|---:|
| Amp | 330+/2 |
| Cab | ∞/2 |
| Chorus | 27/2 |
| Compressor | 19/2 |
| Crossover | 1/2 |
| Delay | 29/2 |
| Drive | 87/3 |
| Enhancer | 3/2 |
| Filter | 20/4 |
| Flanger | 31/2 |
| Formant | 1/2 |
| Gate/Expander | 4/4 |
| Graphic EQ | 18/4 |
| Input | —/4 |
| Looper | —/1 |
| Megatap | 22/2 |
| Mixer | —/4 |
| Multi-Delay | 39/2 |
| Multiband Comp | —/2 |
| Multiplexer | —/2 |
| Output | —/3 |
| Parametric EQ | —/4 |
| Phaser | 19/2 |
| Pitch Shift | 16/1 |
| Plex Delay | 45/1 |
| Resonator | —/2 |
| Return | —/2 |
| Reverb | 79/2 |
| Ring Mod | —/1 |
| Rotary | —/2 |
| Scene MIDI | —/1 |
| Send | —/2 |
| Synth | —/1 |
| Ten-Tap Delay | 2/2 |
| Tremolo | 7/2 |
| Volume/Pan | 2/4 |
| Wah | 9/2 |

Dash means no numerical type count;∞ is not unlimited user storage. Dynamic Distortion,IR Player,RTA,Tone Match,Vocoder show zero FM9 instances. NAM’s FM9 cell is blank in extracted text;no support inferred from Axe-Fx III’s footnote. No download ordevice test.

### FM9 — November guide cabinet and looper limits

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), pp19–21,55–56. FM9 named explicitly; revision-specific firmware minima unstated.

| Field | Source-qualified finding |
|---|---|
| IR / processing limits | **Two cabs per Cab block;1024-sample DynaCabs;FullRes unsupported on FM9**. These are processing limits,not source-file acceptance oruser-storage capacity. Axe-Fx III’s FullRes slots are not transferred. |
| IR / level scope | Individual IR Level changes normalized blend;with one IR it has no effect. Cab **Mix-page master Level** controls overall block level. Neither establishes global analog expression-volume assignment orendpoints. |
| Looper / current documentation | **Stereo,120seconds maximum**. FULL/HALF speed;HALF plays an octave lower. No explicit longer recording capacity derived from half-speed playback. EarlierJune2023 evidence retained. |
| Looper / automatic record boundary | **November2026 guide,pp55–56:**Max Loop Time sets a recording length;first reaching it invokes **Record2ndPress**,choosing Overdub (playback+overdub),Play (playback only),orStop. This setting is not extra recording capacity. Record Threshold **above−80dB** arms recording until input exceeds the threshold;blinking Record becomes solid on start. |
| Looper / ONCE state behavior | From stopped,ONCE plays from the beginning thenstops;during playback it schedules a stop atloop end,andanother press retriggers fromthe start. During recording,ONCE stops the loop. These are state-dependent actions,not saved-loop retention orMIDI-clock guarantees. [Manufacturer November2026 guide,pp55–56](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),checked2026-11-03;no device test. |

The newer guide corroborates the documented looper ceiling and narrows cabinet restrictions;it doesnot verify installed content,per-preset loop continuity,power-cycle retention orpedal attenuation ofUSB/phones/loops. Exact current stock,global-volume endpoints andheld-position recall remain unresolved. No download ordevice operation.

### FM9 — named firmware12 model additions

Checked2026-10-31 in the [manufacturer-authored release PDF](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf),12.00 dated2026-07-07,PDFp1. Original-document identity and matching manufacturer listing are established above.

| Field | Release-specific entries / qualification |
|---|---|
| Category choices / new amps | **Five:** Brit JVM Crunch Green, Brit JVM Crunch Orange, Brit JVM Crunch Red, PVH6160 Block Clean, Deluxe Tweed Normal. Existing Deluxe Tweed is renamed **Deluxe Tweed Bright**;that rename is not a sixth added model. |
| Category choices / new drive | **Swedish Metal Drive**,based on HM-2. Its diode option for other models is a parameter choice,not another independent drive model. |
| Category choices / chorus updates | Nine listed new models: Japan CE-1 Chorus, Japan CE-1 Vibrato, Japan CH-1, MX234, Small Copy, Japan CE-2 Bass, Vibrato, Rockguy, MX134 Stereo. Japan CE-2 is separately remastered;do not count that as another new entry. |

These are documented update increments,not complete current category totals,simultaneous instances or proof of installation. They do not certify that every older model remains unchanged or that all models can run together. Product325+/57+/50+ headlines and the historical block inventory retain separate scope. No download,update ordevice operation.

### FM9 — firmware11 bass models and tracking

Checked **2026-10-31**, [manufacturer-authored original release history](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf), **11.00,2026-01-19**,PDFpp3–5. Exact FM9 document;its12.00 heading matches the current manufacturer download listing.

| Field | Version11 additions / qualification |
|---|---|
| Category choices / bass drives | **Four:** PI Fuzz–Bass;NoAmp Bass DI;NoAmp Bass Pre;Royal Bass DI. NoAmp Bass Pre bypasses the modeled speaker emulation and can feed a Cabinet block or boost an Amp. DI model names do not add physical XLR inputs oroutputs. |
| Category choices / other additions | Amp **Deluxe6G3**;compressor **Citrus Juicer**;Graphic EQ **7 Band Pedal,7 Band Bass Pedal**;Delay **Surround Delay**. These are named processing choices,not additional simultaneous blocks. |
| IR / DynaCab additions | **1×8 Princetone,1×12 Black Magick,8×10 SV Bass**,with corresponding impedance curves. Included DynaCabs are distinct from user-IR slots oramp captures. |
| Synth / bass tracking | **Synth and Ring Mod** gain Guitar/Bass Tracking Mode. Bass shifts detection down an octave,to approximately **F♯0**;this does not establish polyphonic oscillators ortracking accuracy on every instrument. |

These are release-specific increments,not a full current census orproof of installed content. No download,update ordevice test.


### FM9 — setlist memory and LCD navigation

Checked2026-10-31,[manufacturer mini manual](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Setlists-Songs-Mini-Manual.pdf),v1.04,2023-10-30,PDFpp1–4. It explicitly requires FM9 firmware3.0+;predates MKII,current firmware12 behavior untested.

| Field | Documented capability / qualification |
|---|---|
| Memory / setlists (2023 guide) | **128 songs**,six sections each;**four setlists**,up to32 song positions each. Sections select a preset andscene1–8 orDEFAULT;NONE disables a section. Names allow10characters. These are references,not extra preset slots. |
| Display / song navigation (2023 guide) | Setlist,Song andSection switch functions offer select,toggle andincrement/decrement;empty entries are skipped. Mini-display options label these actions. FM9 sample layout8 assigns six sections plus previous/next song andtap-tempo/hold-tuner;it lacks active-setlist switching. Song stepping differs from sequential preset down/up. |
| Live / setup and source conflict (2023 guide) | Assignments require configured songs/setlists/layouts. Changes apply immediately andenter System backup. P4 calls layout8 factory-default for3.0+,then describes it as empty by default in import instructions;retain that conflict. Neither current factory assignments nor untouched MKII setup is certified. |

No layout package,installer orfirmware downloaded;no device settings changed.

### FM9 — historical metronome and tempo scope

Checked **2026-11-01**,[own FM9 manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf),August2022 firmware3.x,printedpp69,85–86. Exact Original/Turbo scope;current MKII/firmware12 equivalence remains unverified.

| Field | Documented practice/control boundary |
|---|---|
| Practice / metronome | Tempo-page metronome has selectable output levels. Levels **persist across presets butreset OFF at power-on**. This establishes a historical click source,not a drum-pattern library ornonvolatile loop storage. |
| Live / tempo precedence | **20–250BPM,whole-number values**. Each preset’s **Tempo To Use** selects GLOBAL orPRESET;loading a preset-specific tempo does not erase the background global tempo. Manual tempo changes update global tempo too. Controllers-block channels can store different choices. This is tempo scope,not volume assignment. |
| MIDI / clock direction | Manual explicitly allows clock reception over **DIN orUSB** andsays FM9 **does not transmit MIDI Clock**. This is historical clock-direction evidence;[8.01 adds transmission](#fm9--firmware-qualified-pedal-response-and-midi-clock). |

Preset/factory occupancy,global pedal endpoints/recall andcurrent revision compatibility remain open. No download ordevice operation.

### FM9 — firmware-qualified pedal response and MIDI clock

Checked **2026-11-01**, [manufacturer-authored release history](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf),12.00 identity matching the [current manufacturer listing](https://www.fractalaudio.com/fm9-downloads/).

| Field | Revision-qualified change |
|---|---|
| Expression / response | **5.00,2023-08-07,p28:** reduced MIDI/Remote Input/Output volume-pedal filtering for quicker response;no numeric latency orendpoints. |
| Expression / presence detection | **8.01,2024-10-11,pp15–16:** activity sensing prevents Auto-Engage with disconnected local/FC pedals orcontrollers. **9.0,p13** fixes local pedal jacks configured as switches being ignored by sensing. Neither establishes analog startup-position recall. |
| MIDI / superseding historical clock limit | **8.01,p15:** Send MIDI Clock supports DIN,USB,both oroff;default DIN. USB transmission requires **USB firmware1.03+**. Receive selects DIN,USB oroff. This supersedes the3.x manual’s no-transmission statement. |

Installed versions andcurrent MKII pedal range/output coverage remain unverified. No download ordevice operation.


### FM9 — oscillator synthesis versus polyphonic tracking

Checked **2026-11-01**, [manufacturer Blocks Guide,June2023,pp3,91](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicit FM9 column;[own FM9 manual3.x,p44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) independently describes three-voice monophonic synthesis. Historical Original/Turbo documentation,not current MKII firmware12 testing.

| Field | Documented synthesis / limit |
|---|---|
| Synth / architecture | **One Synth block,four stored channels,three oscillators**;tracks single-note playing. Three generated voices do not establish polyphonic input tracking orthree simultaneous Synth blocks. |
| Synth / waveform choices | **Seven:** Sine,Triangle,Square,Sawtooth,Random,White Noise,Pink Noise;OFF disables a voice to conserve CPU. These are oscillator choices,not seven independently loaded effects. |
| Synth / tracking modes | **OFF** manually sets frequency/level;**ENV ONLY** follows input level with manual frequency;**PITCH+ENV** follows input pitch andlevel. Each voice has its own filter andlevel. This establishes an oscillator synth,not merely a synth-like filter oramp capture. |

Later firmware11 Guitar/Bass tracking selection remains separately qualified above. Current complete category inventory,global EXP endpoints/recall andexact MKII physical corroboration remain open. No download ordevice operation.

### FM9 — output mute, tuner mute and global EQ coverage

Checked **2026-11-01**;original manufacturer text only,no device test orlocal download. These routes are distinct from continuous analog-pedal volume.

| Field | Revision-qualified boundary |
|---|---|
| Live / output MUTE andUSB | [Manufacturer-authored release history](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf),**2.01,2022-04-15,PDFp39**,incorporating2.0beta notes:Output1/2 Mode **MUTE silences processed audio while USB playback remains audible**. This is not an all-source mute,whole-device bypass orproof of EXP attenuation. Document12.00 identity matches the current manufacturer listing already checked above. |
| Live / tuner INPUT mute | Same original history,**5.00,2023-08-07,PDFp29**:tuner INPUT mute affects **only the selected input source**. Do not extend it to every input,USB return orrecorded loop. |
| I/O / global EQ coverage | [Own FM9 manual,August2022 firmware3.x,printedp93](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf):global output EQ/level applies to analog balanced,unbalanced andheadphone outputs,**excluding USB/digital outputs**. This defines that separate process,not global expression-volume coverage. Original/Turbo scope;current MKII equivalence remains untested. |

Global EXP numeric endpoints,held-position recall andbypass/direct-USB coverage remain unresolved. Earlier headphone/loop routing inferences retain their stated scope.

### FM9 MKII Turbo — manufacturer family factory filling

Checked **2026-11-01**, [manufacturer Installing Factory Presets support article](https://support.fractalaudio.com/en-US/installing-factory-presets-1410465). It explicitly groups Axe-Fx,FM9 andFM3 and documents **384 presets initially occupying000–383**,or001–384 with Display Offset. They may be edited or overwritten. This supplies FM9-family factory-filling evidence where the earlier exact-MKII record left the subset unknown;the article does not distinguish Original,Turbo andMKII or certify any particular unit’s installed contents.

The512 editable locations remain the total capacity;384 are not extra protected slots. Reinstalling the complete factory set overwrites Banks A,B,C;selected-bank installation is also supported. Preset version numbers identify their target firmware: newer sets are not backward-compatible and can appear blank on older firmware;forward compatibility may still need adjustments. These are storage/compatibility statements,not a reset-content guarantee,an effect count or global expression assignment. No preset package downloaded,device connected or settings changed.

### FM9 MKII Turbo — Cab-Lab 4 conversion and persistent IR storage

Checked **2026-11-01**: [manufacturer Cab-Lab 4 manual](https://www.fractalaudio.com/downloads/manuals/cab-lab/4p0/Cab-Lab-4-Manual.pdf), **v1.01, October 30, 2025, pp2,12–13**, explicitly names FM9; MKII-specific firmware minima are unstated.

| Field | Documented workflow / boundary |
|---|---|
| IR / conversion inputs and exports | Computer utility Wav2Syx takes **mono, deconvolved WAV at any sample rate or bit depth**. Standard exports .syx; UltraRes exports .syx plus .ir. FM9-Edit imports the resulting files; this does not certify universal direct-hardware WAV acceptance or length limits. |
| Memory / persistent User Cab | A mix sent to a numbered User Cab remains until overwritten or removed. Presets must select that location in their Cab blocks; storage is not automatic all-preset insertion. |
| Editor / software versus hardware | Standalone sends mixes directly to FM9; plugin exports files without direct hardware connection. Four software mixer channels do not establish four simultaneous hardware IRs. |

The [current exact MKII store](https://shop.fractalaudio.com/products/fm9-mark-ii-turbo-amp-modeler-multi-fx-floor-unit) separately lists **1,024 user slots**; do not transfer FM3’s reduction. Existing onboard-capture and NAM qualifications remain. No download, conversion or hardware operation.

### FM9 — November pitch-type names and tracking distinctions

Checked **2026-11-03**,[manufacturer November2026 Blocks Guide,printedpp76–77](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Shared chapter andFM9 comparison column support this **16-type reference inventory**,not a tested installed-firmware census or16 simultaneous blocks. VP4-specific renamed/unique types are not transferred.

| Group | Named reference types |
|---|---|
| Detune3 | Dual Detune;Dual Detune Delay;Quad Detune |
| Chromatic3 | Dual Chromatic;Quad Chromatic;Quad Chromatic Delay |
| Diatonic3 | Dual Diatonic;Quad Diatonic;Quad Diatonic Delay |
| Other7 | Custom Shifter;Arpeggiator;Classic Whammy;Advanced Whammy;Octave Divider;Crystal Echoes;Virtual Capo |

| Field | Tracking / routing boundary |
|---|---|
| Processing / polyphony distinctions | Chromatic types support fixed mono/polyphonic shifting;Diatonic types use **monophonic intelligent tracking**. Virtual Capo ispolyphonic transposition;Octave Divider isintended forsingle notes. Multiple harmony voices do not themselves establish chord tracking. |
| Routing / stereo voice assignment | Pitch normally sums inputs tomono. InSTEREO,Dual Detune/Chromatic feedleft→voice1,right→voice2;Quad Detune/Chromatic/Chromatic Delay feedleft→voices1+3,right→2+4. Stereo channel processing isdistinct from polyphonic note detection. |

Earlier reference counts,CPU limits andrevision qualifications remain. No local download,device test orglobal-volume conclusion.

### FM9 — versioned pitch tracking and arpeggiator triggering

Checked **2026-11-03** against the [manufacturer-authored FM9 release history,12.00 edition](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf),PDFpp2,4,6. Its **12.00 /2026-07-07** heading matches the [manufacturer download listing](https://www.fractalaudio.com/fm9-downloads/). Original release text on a mirror,not host advice.

| Field | Firmware-qualified capability / limitation |
|---|---|
| Pitch / category choices and tracking | **10.00,2025-10-01:**Off/Chords/Notes tracking choices apply to **chromatic types,including whammy**. Chords trades latency for stability with multiple notes;Notes reduces latency but complex chords may be difficult. **Diatonic types require single notes and automatically use Notes**. This does not establish polyphonic Synth tracking ormeasured latency. |
| Pitch / changed controls and arpeggiator | **11.00,2026-01-19:**Notes/Chords optimization retained,**Tracking Adjust removed** because handled automatically. Arpeggiator gains threshold triggering when Threshold is notOFF;after completing the sequence it resets to the first step rather than stopping on the last. Trigger threshold is not input-note polyphony or an additional algorithm. |
| Pitch / latest documented range | **12.00,2026-07-07,PDFp2:** manufacturer reports tracking extended to approximately **2,500Hz** and improved low-frequency shifting,including bass. This is a pitch-processing claim,not a measured full tracking range,latency orSynth-polyphony specification. |
| Processing / Plex pitch controls | Same12.00 notes: **Plex Master Pitch now affects pitch only;Master Detune remains detune-only**. This is a control-behavior change,not another algorithm orinput-tracking mode. |

Installed firmware andactual tracking remain untested. Preserve the older2022 manual andNovember2026 reference inventory separately;do not instruct a current user to adjust aparameter removed in11.00. Global analog-volume endpoints,held-position recall,complete output coverage andqualified Shopee stock remain unresolved. No local download,software installation ordevice operation.

### FM9 — external-switch wiring and manual count wording

Checked **2026-11-03** in indexed original [FM9 Owner’s Manual][f9-m], August2022,firmware3.x,printed pp12,96. A switch replaces the expression pedal at its local jack;use tip–sleeve make/break andconfigure switch type,polarity andbehavior. A momentary switch can act as a virtual toggle;this is software behavior,not a second physical contact orcontinuous volume control.

The p12 introduction says “two” pedal jacks,but its own source list names PEDAL1/2/3 andthe separately verified hardware specification hasthree. Preserve this internal wording inconsistency;it does not reduce the connector census. This section addresses local jacks,not FC-controller wiring. Combined expression/toe wiring,actual M-VAVE compatibility andcurrent MKII/firmware12 behavior remain unverified. Direct full-PDF reopening timed out;indexed manufacturer text was available. No download,calibration ordevice operation.

### FM9 — Formant, Resonator and Ring Mod distinctions

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide, pp3,51,92,97](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 reference ceilings are **two Formant, two Resonator and one Ring Mod**; CPU limits apply. Introduction firmware and installed MKII behavior remain unverified.

| Algorithm | Practical distinction |
|---|---|
| Formant | Stereo vowel filtering, independently processing left/right. Start/Middle/End vowels can morph under Control, including pedal/LFO modifiers; not a microphone-fed vocoder or dedicated tracking synth. |
| Resonator | Four parallel feedback delays form tuned comb filters. MANUAL sets individual frequencies; CHORDAL chooses major, major6, dominant7, major7, minor, minor6, minor7, diminished or augmented. Generated chord resonance does not demonstrate tracking input chords. Stereo feeds left→resonators1/2, right→3/4. |
| Ring Mod | **CLASSIC, SSB UPPER, SSB LOWER**; single-sideband modes yield frequency-shifter effects. Optional pitch tracking changes the modulation oscillator; Guitar/Bass range selection is separate from note polyphony. Earlier firmware11 tracking evidence remains qualified above. |

No local download/device test. Exact Shopee hardware still returns a JavaScript shell; current condition/stock remains unverified. The Zikinf URL labeled MarkII contains the same **August2022,3.x Original/TURBO** manual, not new MKII certification. Preserve earlier sources, global-volume gaps and independent queues.

### FM9 — effect-label truncation and Smart Bypass indications

Checked **2026-11-04** in the [manufacturer Footswitch Functions Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf), **v1.3, April 2022, printed pp8–9**, explicitly covering FM9. This predates MKII; current firmware12 equivalence remains unverified.

| Field | Historical documented behavior / qualification |
|---|---|
| Display / effect-name and channel visibility | **April2022 guide; current MKII/12 unverified:** **Long Name** uses a ten-character effect/instance representation. **Long Name + Channel** can omit the instance/channel suffix for longer names; **Short Name + Channel** uses the three-character abbreviation, instance and channel. This is label-format behavior, not a mini-LCD pixel or diagonal specification. |
| Controls / channel selection and Smart Bypass | **April2022 guide; current MKII/12 unverified:** Channel Select can make a second press select the previous channel or engage/bypass the selected effect with **Smart Bypass**. With second-press OFF/Previous, ring OFF means bypassed **or absent**. With Smart Bypass, bypassed is **dim** and absent is **OFF**; bright indicates the selected active channel. LED interpretation depends on the assigned function, not merely screen count. |
| IDR / existing hardware cache | [Hurtrock Music Store Bandung,11170212/25331147281](https://shopee.co.id/Fractal-FM9-MKII-Turbo-Amp-Modeler-Multi-FX-i.11170212.25331147281) again indexes **Rp44.395.000**, last-month crawl. This repeats the older exact-MKII ask; stock, condition, bundle and checkout remain unverified. No new availability claim or voucher deduction. |

No local download or device operation. Existing physical-display, global-volume and market uncertainties remain; no inventory or instrument-membership change.

### FM9 MKII Turbo — named Phaser types and stepped modulation source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide, printed pp3,73–75](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The FM9 column permits **two Phaser blocks**; the shared chapter names **19 types**. This supplements the MKII profile’s reference census, without certifying minimum firmware or installed contents.

**Digital Mono; Digital Stereo; Script 45; Script 90; Block 90; Classic Vibe; Stereo 8-Stage; Barber Pole; Stripe 90; Naughty Rock; FAS Vibe; Treadle Phaser; Virtuoso Phaser; Borg Phaser; Ultra-Super-Mega Phaser; Mutated Twin-Phaser; Modern Vibe; Hoodoo Vibe; RT Vibe.** Spacing normalized from guide typography; these are selectable types, not19 simultaneous blocks.

The stereo-in/out block uses **2–12 all-pass stages**, selected in increments of two. Stage count is not another algorithm count. Vibe modes emulate Uni-vibe behavior; Barber Pole has sweep direction and Filter Q controls. **LFO Quantize** turns smooth modulation into steps; this is modulation shaping, not sample playback or synth-note tracking. At Depth0, Manual controls the sweep; at maximum Depth, Manual has no effect. LFO Reset on Bypass defaults Off, so modulation cycles while bypassed; optional phase resets alter engagement behavior rather than proving audio-tail carryover. No download or device operation. Named inventories for other categories and current-firmware reconciliation remain open.

### FM9 MKII Turbo — named Chorus and Compressor source details

Checked **2026-11-04** against the [manufacturer November2026 Blocks Guide, printed pp3,25–29](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 reference ceilings are two Chorus and two Compressor blocks, subject to CPU. Minimum firmware/current installed contents remain unverified.

**Chorus27:** Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Japan CE-2; Warm Stereo; 80’S Style; Triangle Chorus; 8-Voice Stereo; Tape Chorus; Dimension 1; Dimension 2; Dimension 3; 4-Voice Analog; 8-Voice Analog; Stereo Tri-Chorus; Dual Chorus; Tape Flanger; Japan CE-1 Chorus; Japan CE-1 Vibrato; Japan CH-1; MX234; Small Copy; Japan CE-2 Bass; Vibrato; Rockguy; MX134 Stereo. The guide groups Dimension1/2/3; expanding those selections reconciles27. These are type choices, not simultaneous blocks. More than two delay voices forces a sine LFO; selecting another waveform resets voices to two. Delay-line count is not input-note polyphony.

**Compressor19:** Modern VCA Compressor; Classic VCA Compressor; VCA FF Sustainer; VCA Bus Compressor; VCA FB Sustainer; Analog Compressor; Analog Sustainer; Compander; Dynami-Comp Classic; Dynami-Comp Modern; Dynami-Comp Soft; Dynamics Processor; JFET Studio Compressor; JFET Pedal Compressor; Optical Compressor; Econo-Dyno-Comp; Vari-Mu Tube Compressor; Rockguy Compressor; Citrus Juicer. Sustainer variants raise quieter signal levels; they do not establish freeze or synth generation. **Look-Ahead0–2ms adds latency to wet and dry**, distinct from attack/release timing. Controls differ by type; no blanket availability or measured system latency is inferred. Named inventories for other categories and firmware reconciliation remain open. No download or device operation.

### FM9 MKII Turbo — named Delay and Flanger source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide, printed pp3,31–33,48–50](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 reference: two instances each, CPU permitting; minimum firmware/installed contents unverified.

**Delay29:** Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Mono Tape; Stereo Tape; Ping-Pong; Dual Delay; Reverse Delay; Sweep Delay; Ducking Delay; Vintage Digital; 2290 w/ Modulation; Ambient Stereo; Deluxe Mind Guy; Mono BBD; Stereo BBD; Lo-Fi Tape; Stereo Mind Guy; Diffused Delay; Graphite Copy Delay; Worn Tape; Zephyr; DM-Two Delay; Stereo Trem Delay; Wandering Delays; Pan Delay; Dual Head Tape; Surround Delay.

**Flanger31:** Analog Mono; Analog Stereo; BBF-2; Binary Flange; Cancel Flange; Count of Flanging; Cuda Flange; D/AD 185; Deluxe Mystery; Digital Mono; Digital Stereo; Electric Mystery; FAS Flanger; Harmonoflange; Hemisflange; Lofty Flange; Manual Thru-Zero Flanger; Melodic Flange; MXF-117; Pop Flanger; Scion Stereo Flange; Spirit Flange; Starship Flanger; Step Flanger; Stereo Jet; Thru-Zero; Trippy Flanger; Tubular; Vowel Flanger; Zero Flanger; 80’s Rack Flanger.

Delay maximum is16seconds; controls vary by type. **HOLD closes input; STACK leaves input open** for layering.100% hold/stack feedback sustains the captured buffer; this doesnot establish separate looper storage orpreset continuity. Flanger feedback spans−100…+100 andcan self-oscillate. Thru-Zero/Vowel names do not establish tracking synthesis. Other categories remain incomplete. No download/device operation.

### FM9 MKII Turbo — named Filter and Wah source details

[Manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), November2026, printed3,45–47,110; checked2026-11-04. Shared FM9 reference, not an installed-firmware certification; older inventories remain above.

- **Filter20:** All-Pass; Auto-Wah; Band-Pass; Envelope Filter; Feedback Comb; Feedforward Comb; High-Pass; High-Shelf; High-Shelf 2; Ladder Filter; Low-Pass; Low-Shelf; Low-Shelf 2; Notch; Null; Peaking; Peaking 2; Tilt EQ; Touch-Ladder; Touch-Wah.
- **Wah9:** FAS Wah; Clyde; Cry Babe; VX846; Color-Tone; Funk Wah; Mortal; VX845; Paragon.
- FM9 permits four Filter/two Wah instances, CPU permitting. Null changes gain/phase/pan without frequency-response filtering. Auto-Wah follows an LFO; Envelope Filter reacts to attacks; Touch-Wah follows level/decay. Touch-Ladder uses envelope control. Ladder resonance can self-oscillate; this establishes neither pitch tracking nor polyphonic synthesis. Quantized LFO motion is stepped filtering.
- Wah position accepts pedal, LFO or manual control. Its frequency endpoints concern filtering, not global volume assignment. Taper describes the control response, not physical expression wiring.
### FM9 MKII Turbo — named Gate and Enhancer source details

[November2026 manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,44,52; checked2026-11-04. Shared FM9 reference, not installed-firmware certification.

- **Gate/Expander4:** Classic Expander; Classic Gate; Modern Expander; Modern Gate. Four FM9 instances, CPU permitting. Input blocks also have noise gates. Attack can produce automatic swells; this does not assign global expression volume. Sidechain filters shape detection rather than output tone.
- **Enhancer3:** Modern Enhancer; Classic Enhancer; Stereoizer. Two FM9 instances, CPU permitting. Classic uses short channel delay and can suffer mono cancellation; Modern uses frequency separation without that stated risk. Stereoizer distributes alternating frequency bands. These are widening processors, not tracking synths.

### FM9 MKII Turbo — named Tremolo and Ten-Tap source details

[November2026 manufacturer Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,103–104,106–107; checked2026-11-04. Shared FM9 reference; installed content and introduction firmware remain unverified. Two FM9 instances of each block, CPU permitting. Older counts are retained.

- **Tremolo/Panner7:** Tremolo; Bias Trem; Harmonic Trem; Optical Trem 1; Optical Trem 2; Neon Trem; Panner. Harmonic Trem modulates two frequency bands; Bias/Harmonic may distort. Optical2 is choppier than Optical1. Trigger Threshold restarts the modulation cycle on playing; Off runs freely. Ducking reduces modulation depth during harder playing. These are amplitude/panning effects, not pitch-tracking synths.
- **Ten-Tap2:** Ten-Tap Delay; Rhythm Tap Delay. Ten-Tap provides1–10 echoes, shaped by Decay and individual levels rather than feedback. Rhythm Tap accepts millisecond intervals, quantized divisions or tapped LEARN input; its feedback repeats the complete pattern. Mono permits twice the per-tap delay of stereo. Neither type establishes a separate performance looper or unconditional preset-tail continuity.

### FM9 MKII Turbo — Reverb hold and pitch source details

[Manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,93–96; checked2026-11-04. Shared FM9 reference:79 types/two instances, CPU permitting. The chapter names nine families—Chamber, Cloud, Echo, Hall, Huge, Plate, Room, SFX, Spring—not79 individually enumerated choices. Complete named census, introduction firmware and installed equivalence remain open; historical66+ is retained.

- **HOLD** sustains the current tail while excluding new input; **STACK** sustains it while admitting new layers. Neither establishes separate looper storage, global expression control or unconditional preset continuity.
- The integrated shifter has two generated voices, selectable forward/reverse grain playback and Input/Matrix/Feedback placement. **Plate lacks Pitch Position; Spring lacks pitch and modulation controls.** Generated voices do not establish input-note polyphony. Do not transfer these controls to FM3: the guide expressly excludes its Reverb pitch shifting.
- Economy/Normal/High/Ultra-High trade processing cost against complexity. Reverb EQ affects the wet signal; ducking reduces wet volume above threshold. These controls do not establish dry-path muting or global analog-volume coverage.

### FM9 MKII Turbo — named Plex Delay source details

[Manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,87–90; checked2026-11-04. Shared FM9 reference: one CPU-limited block;45 choices reconcile as five core types plus40 variants. Historical44 retained; introduction firmware and installed equivalence unresolved.

**Core5:** Plex Delay; Plex Detune; Plex Shift; Plex Verb; Shimmer Verb.

**Variants40:** Ambient Depths; Bronze Harps; Cacophonizer; Celestial Shimmer; Critters; Dancing Detune; Delay Swell; Demi-Semi Delay; Detuned Space; Detuned Space 2; Discrete Echoes; Dissolving 16ths; Echo Hall; Econo Shimmer; Econo Shimmer 2; Ganymede; Gnome Shifter; Gold Harps; Golden Delay; Golden Detune; Golden Shimmer; Granular Echoes; Gritty Shimmer; Helium Shimmer; Intrigue; Lunar Detuner; Melting Delays; Mod Wash; Occult Verb 1; Occult Verb 2; Ping-Pong Reverse; Plex Tape Echoes; Reverse Oct 4; Reverse Oct 8; Reverse Plex; Sample/Hold Delay; Scintillation; Sirocco; Subtone Shimmer; The Cytherians.

Plex Delay has no pitch effects; Plex Detune adds eight shifters±50cents; Plex Shift extends to±24semitones. Internal lines/voices do not establish input-note polyphony. HOLD closes input; STACK admits layers. These tail controls do not establish separate looper storage or unconditional preset continuity.

### FM9 MKII Turbo — named Multitap Delay source details

[Manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,62–68; checked2026-11-04. Shared FM9 reference:39 choices = six core types +33 variants; two instances, CPU permitting. Historical34+ retained; installed library/introduction firmware unresolved.

**Core6:** Quad-Tap Delay; Quad Parallel Delay; Quad Series Delay; Quad Diffusor; Quad Tape Delay; Quad Tap Band Delay.

**Variants33:** 1210; A.H. Clean Long; A.H. Clean Short; A.H. Lead Long; A.H. Lead Short; A.H. Swell Long; A.H. Swell Short; Aerosol; Ambient Quad Tape; Ambient Tape Delay; Aurora Delay; Camera Obscura; Centaurus X-3; Circular Delays; Comb Filter Delay; Dub Echo; Filtered Mod Band Delay; Kilimanjaro; L-C-R-C; Matterhorn; MD Chorus; Mono Diffuser; PCM Circular; PCM Pan; Pealing Bells; Quad Chorus; Rhythmic Bands; Shadows Taps; Space Tape; Stereo Shadows; Strange Things; Swing Ping; Ya-Ya Delay.

Core algorithm selection changes available controls. Quad Parallel/Series offer comb filters and ring modulation; Quad Tape lacks the individual chorus section. Quad Tap Band Delay puts bandpass filters outside feedback. Internal taps are not extra blocks or synth voices. VP4-only simplifications/renamings are not added to FM9.

### FM9 MKII Turbo — named Drive inventory source details

[Manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,39–42; checked2026-11-04. Shared FM9 reference:87 choices, three CPU-limited instances. The grouped **Timothy Up/Down/Mid** row is expanded below into three positions:21+42+24=87. This is a reference reconciliation, not an inspected device menu; installed equivalence/introduction firmware remain unresolved. Older inventories retained.

**Page39 (21):** 77 Custom OD; Angry Chuck; BB Pre; BB Pre AT; Bender Fuzz; Bit Crusher; Blackglass 7K; Blues OD; Bosom Boost; Box o’ Crunch; Colortone Booster; Colortone OD; Compulsion Dist HP; Compulsion Dist LP; DS1 Distortion; DS1 Distortion Mod; Esoteric ACB; Esoteric Bass RCB; Esoteric RCB; Eternal Love; Face Fuzz.

**Page40 (42):** FAS Boost; FAS LED-Drive; Fat Rat; FET Boost; FET Preamp; Full OD; Gauss Drive; Griddle Cake; Guardian Photon Speed; Hard Fuzz; Heartpedal 11; Hoodoo Drive; Horizon Precision Drive; Integral Pre; Jam Ray; Klone Chiron; M-Zone Distortion; Master Fuzz; Maxoff 808; MCMLXXXI Drive; Micro Boost; Mid Boost; MOSFET Distortion; NoAmp Bass DI; NoAmp Bass Pre; Nobelium OVD-1; Octave Distortion; OD 250; OD 250 Gray; OD-One Overdrive; Paradigm Shifter; PI Fuzz; PI Fuzz - Bass; PI Fuzz - Ram’s Head; PI Fuzz - Russian; PI Fuzz - Triangle; Plus Distortion; Rat Distortion; Royal Bass DI; SDD Preamp; Shimmer Drive; Shred Distortion.

**Page41 (24, Timothy expanded):** Sonic Drive; Suhr Riot Ge; Suhr Riot LED; Suhr Riot LED/Si; Sunrise Splendor; Sunrise Splendor Hi-Cut; Super Fuzz; Super OD; Swedish Metal; T808 Mod; T808 OD; Tape Distortion; Timothy Up; Timothy Down; Timothy Mid; Tone of Kings; Treble Boost; TS9DX +; TS9DX Hot; Tube Drive 3-Knob; Tube Drive 4-Knob; Tube Drive 5-Knob; Valve Screamer VS9; Zen Master.

Bit Reduce subtracts from24-bit resolution; its displayed20 produces4-bit processing. Sample Rate intentionally adds aliasing. These are distortion controls, not converter specifications or tracking synthesis. Model-specific controls differ. NoAmp Bass Pre removes the modeled speaker emulation of NoAmp Bass DI; neither name adds a physical DI connector.

### FM9 MKII Turbo — Graphic EQ count gap source details

[Manufacturer November2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed3,53; checked2026-11-04. Shared FM9 table gives18 types/four CPU-limited instances. Chapter53 describes16 selections when its grouped options are expanded; this does not resolve the complete18-name census. Historical16 remains revision-qualified, not silently replaced.

**Normalized descriptive expansion16 (not a literal device-menu transcription):** 10-band Constant Q; 10-band Variable Q; 8-band Constant Q; 8-band Variable Q; 7-band Constant Q; 7-band Variable Q; 5-band Constant Q; 5-band Variable Q; 5-band Mark; 5-band Passive; 4-band Passive; 3-band Passive; 3-band Console; 4-band JMPre-1; 7 Band Pedal; 7 Band Bass Pedal.

The stereo block permits±12dB per band; outer bands are shelving. Variable-Q bandwidth changes with boost/cut, while Master Q scales bandwidth across bands. Five bands are adjusted at once with A–E; NAV changes the visible range. These controls neither add physical knobs nor establish synthesis/global expression assignment. Installed-library equivalence remains unverified.

### FM9 MKII Turbo — Megatap and Volume-Pan source details

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,57–58,109](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf).

Megatap: **4-second delay,1–64 taps on FM9**, not Axe-Fx III’s128. Predelay adds up to1second. The22-type headline lacks a named census here. Tap timing, level and panning can be shaped; an input envelope follower supplies swells. These are echoes, not synth voices or looper storage.

Volume/Pan selects **simple volume control or Auto-Swell**. Assigning a modifier controls Volume; Auto-Swell uses input threshold/attack/release, with Hysteresis setting retrigger behavior. Input Select offers Stereo/Left Only/Right Only. Bypass Mode can pass or mute; Output Level is separate from Volume. This does not establish every-preset assignment or coverage of headphones, tails and recorded loops. Guide ceilings: two Megatap/four Volume-Pan blocks, CPU permitting; installed MKII behavior untested.

### FM9 MKII Turbo — Mixer, Multiplexer and historical count conflicts source details

Checked **2026-11-04**, [November2026 manufacturer Blocks Guide,pp3,59–61](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf): FM9 ceilings **four Mixer, two Multiplexer, two Multiband Compressor** blocks, CPU permitting.

Mixer combines six stereo grid rows; empty rows retain their index. Each row has gain/balance and up to64samples alignment delay. Mixer cannot be bypassed. Multiplexer selects one source, rather than mixing sources; its shared chapter offers grid rows and direct physical/USB sources without separate Input blocks. It has no bypass. The shared Input1–4 list is not an FM9 connector census: exact-model hardware has Input1–3. Installed menu equivalence remains unverified.

Multiband Compressor independently processes low/mid/high bands; crossover slopes12/24dB per octave and RMS/Peak detection are processing options, not extra block instances.

The [FM9 Original/Turbo owner manual,August2022 firmware3.x,p44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) instead describes **four stereo Mixer signals** and a **40-tap Megatap**. Preserve those historical claims alongside November’s six-input Mixer and64-tap FM9 Megatap. Neither comparison establishes an introduction firmware, tested capacity or guaranteed current MKII behavior.

### FM9 MKII Turbo — November synth tracking and oscillator controls

Checked **2026-11-04** against the [manufacturer November2026 Blocks Guide,pp3,102](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 has **one Synth instance**,CPU permitting;the shared chapter remains explicitly monophonic. This supplements the retainedJune2023 inventory without claiming an introduction firmware orverified installed MKII contents.

**QUANTIZE** adds nearest-note snapping to pitch/envelope tracking. OFF uses manual frequency/level;ENV ONLY follows envelope level with manual frequency;PITCH+ENV follows both. GUITAR/BASS selects tracking range for all three oscillators;BASS reaches approximatelyF♯0. That lower bound is a reference claim,not measured tracking reliability.

Each oscillator has semitone Shift,**Tune±50cents**,Pan,post-oscillator low-pass cutoff/resonance andinput-envelope Attack. Triangle/Square Duty Cycle changes symmetry/pulse width. Separate voice levels mix the generated oscillators;they do not establish three-note input polyphony. OFF waveform can conserve CPU. Existing seven waveform choices remain.

Reference controls do not establish acoustic-instrument simulation,global expression assignment orsimultaneous availability with every effect. [Current FM9 support](https://www.fractalaudio.com/fm9-downloads/) still lists theAugust2022 3.x owner manual;installed firmware andminimum firmware forQUANTIZE remain unverified. No download ordevice operation.

### FM9 — onboard and connected-FC display settings

Checked **2026-11-04** in the [manufacturer August2022 Original/Turbo3.x manual, printedp91](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). This corrects the earlier appearance-control citation to p90, which covers the preceding FC menu page. Current MKII/firmware12 equivalence remains unverified.

| Field | Historical target and behavior |
|---|---|
| Display / connected-FC number visibility | **Original/Turbo3.x; MKII/12 unverified:** Show Preset Numbers and Show Scene Numbers hide numbers to leave more name characters on a **connected FC main display**. The manual explicitly limits their effect to connected FC hardware. |
| Display / connected-FC name source | **Original/Turbo3.x; MKII/12 unverified:** Main LCD Display Mode can force that FC screen to show preset/scene names rather than Song/Section names. This is not a layout change to the FM9’s nine onboard strips. |
| Display / status-message duration | **Original/Turbo3.x; MKII/12 unverified:** Message Hold controls special-message duration on the FM9 main display or a connected FC display. It is separate from the footswitch Hold-function timeout. No numeric duration is established here. |
| Display / FC LED-state intensity | **Original/Turbo3.x; MKII/12 unverified:** Ring Intensity Bright **25–100%**, Dim **1–50%** are described for **FC LED rings**. They do not establish onboard LCD contrast or brightness limits; separate onboard master-brightness/contrast controls retain their own scope. |

This follow-up used original text only; no panel image was visually inspected, device operated or file downloaded. Current MKII control totals and directly manufacturer-corroborated physical ratings remain open.

### FM9 — system reset versus preset erasure

Checked **2026-11-04**, [manufacturer FM9 owner’s manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf), **August2022,firmware3.x,Original/Turbo**, printedpp73,101. The Utilities reset restores SETUP parameters while preserving presets, but clears footswitch layouts; a separate command erases all presets. Both destructive scopes require confirmation and are described as irreversible. The FC Controllers/Onboard Switches menu separately restores factory layouts. Thus preserved preset memory does not mean preserved customized switch layouts or labels. Current MKII/12.0 equivalence,IR/reset coverage and automatic backup availability are not established. No reset,device operation,local download orsoftware installation performed.

### FM9 MKII Turbo — firmware11 Pitch filter and clock-warning scope

Checked **2026-11-04**, [manufacturer-authored FM9 release-history PDF,11.00 January19,2026,PDFpp4–5](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf). Original41-page FM9 history;12.00 July7,2026 heading matches the preserved manufacturer listing. Mirror-generated summaries excluded.

| Field | Revision-qualified finding / limitation |
|---|---|
| Pitch /11.00 detector and filter | Notes raise the pitch-detector upper range to approximately **F♯6** andextend **High Cut down to200Hz**. Existing presets do **not** update automatically for that filter change. High Cut shapes processed tone;it is not a lowest tracked note,latency measurement orSynth-polyphony specification. The separately recorded12.00 ~2500Hz detector claim remains later evidence. |
| Display /11.00 clock warning | A new **mini-tuner graphic warning** reports an external S/PDIF clock that is absent ornot48kHz;the notes direct users to I/O→Audio→Word Clock. This is a clock-status graphic,not an extra physical LCD,verified text on every switch strip orproof of sample-rate conversion. |

Installed behavior andfull current-firmware equivalence remain untested. Graphic-EQ18-versus16 documentation gap,global volume endpoints/recall/output coverage,exact MKII body corroboration andcondition-qualified Shopee offers remain unresolved. No local download ordevice operation.

### FM9 — effect-switch migration and system backward compatibility

Checked **2026-11-04** in the [manufacturer-authored cumulative FM9 release notes on mirror](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf), headed **12.00,July7,2026**, matching the [manufacturer download listing](https://www.fractalaudio.com/fm9-downloads/). Evidence is original PDF text, not community-wiki prose.

**9.0,April23,2025,PDFp9:** adding **Multitap Delay2** requires updated FC Effect-switch mappings. Firmware9.x or newer migrates them when it detects older settings. The resulting mappings are **not compatible with earlier firmware**; the notes specify reviewing assignments or restoring a system backup from the earlier version after a downgrade. This migration is conditional, not proof that every startup rewrites switches. It changes software assignments, not the nine physical LCDs, block concurrency or global volume.

**4.01,April7,2023,PDFp26:** expanded System Settings format covers Global,I/O,MIDI/Remote,Tuner and Foot Controller settings and is not backward-compatible with earlier firmware. This is a separate historical boundary, not evidence that MKII shipped with4.01. No firmware, settings or hardware were changed.

Current physical-display gaps and the unresolved18-versus16 Graphic EQ names remain explicit.

### FM9 MKII Turbo — Crossover routing and frequency scope

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide, printed pp3,30](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The FM9 column permits **two Crossover blocks**, subject to CPU; this does not certify every current MKII preset combination.

Each XVR is a **stereo two-way split with fourth-order Linkwitz-Riley filters**. Frequency spans **40–800Hz**, or **400Hz–8kHz** with the **×10** multiplier. Low and high bands have separate left/right levels and pans. Cascading two blocks can make a three-way crossover; that uses both available instances rather than adding a third block.

The manufacturer suggests band-specific amp/effect paths such as polyfuzz or low/high chorus. Here polyfuzz describes split-band processing; it does not establish note tracking, pitch shifting or a synth engine. Exact patch CPU cost, installed-firmware equivalence and all-route global volume remain unverified. No local download or device operation.

### FM9 MKII Turbo — bypass dry-path and Global Mix scope

Checked **2026-11-04**, [manufacturer Blocks Guide, November2026, pp3–5](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), explicitly covering FM9. Installed firmware and every block’s available modes remain untested.

**MUTE FX IN** preserves dry audio and decaying tails; **MUTE FX OUT** passes dry audio while silencing wet output, with processing continuing internally. In both, Mix, Level and Balance still affect dry audio. **THRU** instead disengages block parameters. **MUTE OUT** cuts output immediately but keeps processing; **MUTE IN** stops new input while allowing tails, suited to parallel paths.

**Global Mix** opts a block into the system Effects Mix offset, up to±50%; it adjusts wet/dry balance, not universal master volume or analog-pedal assignment. Block Input Gain likewise leaves dry audio unaffected. These distinctions do not resolve global EXP endpoints, recall or headphone/USB/looper coverage. Older spillover qualifications remain.

### FM9 MKII Turbo — historical layout views and Stand-In pointers

Checked **2026-11-04**, [manufacturer FM9 manual,August2022,firmware3.x,printedpp79,81,83](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Explicit Original/Turbo coverage predates MKII; current MKII/12.0 equivalence unverified.

A layout contains **12 switch definitions**,with **nine visible** on FM9. **View2 exposes the remaining three**,plus a hard-coded top-row return to View1. Home knobD or an assigned switch changes view;Devices sets startup layout/view per unit orconnected FC. These are software pages,not extra physical switches orLCDs.

**Stand-In** maps an external switch to a layout/switch pointer,including tap/hold andper-preset behavior. Editing the referenced definition changes that remote action too;it isnot an independent copied assignment orproof ofglobal analog-volume coverage.

The earlier nine-mini-LCD hardware census remains. No source here establishes current MKII fullcontrol totals,screen technology changes,auxiliary diagonal orinstalledbehavior. Same Hurtrock Shopee11170212/25331147281 ask reappeared as last-month Rp44.395.000 cache;not a refreshed price orstock/condition confirmation. No download,device operation orMIDI sent.

### FM9 MKII Turbo — current product-linked driver listing

Checked **2026-11-05**. The exact [FM9 Mk2 Turbo manufacturer product page](https://www.fractalaudio.com/fm9/) has a **Downloads** link that opens [FM9 downloads](https://www.fractalaudio.com/fm9-downloads/). This establishes the manufacturer’s current product-to-support connection; the download page’s firmware heading itself still says **Original and Turbo**, not explicitly Mark II. Preserve that wording rather than treat an older manual as MKII hardware verification.

The linked page lists **Windows USB driver6.20,November4,2026**, for **Windows10+ x86/x64/ARM**, covering audio and MIDI-over-USB. The earlier **6.16,June10,2026** listing remains historical evidence. Driver architecture support does not certify a native ARM FM9-Edit build; no driver-specific fix or audio-routing change is inferred. Windows7/8 uses legacy5.12 per the page.

[FM9-Edit](https://www.fractalaudio.com/fm9-edit/) remains1.03.22; USB firmware1.04 and processing firmware12.0 are separate listings. No binary or release package inspected, downloaded or run. Exact MKII physical ratings, current installed behavior and qualified market offers remain unresolved.

### FM9 MKII Turbo — internal feedback pairs and extended routing

Checked **2026-11-05**, [manufacturer Blocks Guide,November2026,printedpp3,100–101](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 column permits **two Send andtwo Return blocks**. These are internal matched pairs:Send1→Return1,Send2→Return2;both members must exist. They are not physical send/return jacks.

Send passes audio unchanged andcannot bypass. Return Level determines recirculated level;Output Level adds separate gain,andReturn hasbypass controls. Feeding effects back througha pair reapplies their processing oneach pass. Alternatively,pairs canjoin successive grid sections. This is routing,not phrase-loop recording,extra synth polyphony orunlimited DSP. The illustrated28-block/80%CPU example isnot an FM9 guarantee.

Manufacturer warns unstable feedback canclip orproduce excessive output;its setup starts Return Level atzero. No preset wasbuilt ortested. Installed-MKII equivalence,tail/loop attenuation andall-output global volume remain unverified. Earlier guide revisions and Shopee qualifications preserved.

### FM9 MKII Turbo — Rotary motion and input-channel scope

Checked **2026-11-05**, [manufacturer Blocks Guide,November2026,printedpp3,5,98](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The FM9 reference permits **two Rotary blocks**,CPU permitting; no numerical subtype census is supplied. Installed MKII equivalence and introduction firmware remain unverified.

Rotary models a rotating speaker,not an organ generator or tracking synth. Rate can follow tempo or a modifier;0.0 parks rotation. Low Rate Multi changes drum speed relative to the horn; separate low/high time constants govern acceleration/deceleration. Rotor Length affects Doppler movement. Mic Spacing zero models one mono microphone. Input Select defaults to summed L+R but can choose Left or Right; stereo output width does not imply preservation of independent stereo inputs. These controls do not establish global expression-volume assignment.

### FM9 MKII Turbo — Megatap pattern and envelope boundaries

Checked **2026-11-05**, [manufacturer Blocks Guide, November2026, pp3,5,57–58](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Explicit FM9 limit: **64 taps**, up to **two Megatap blocks**, CPU permitting. This does not establish installed MKII firmware equivalence or name all22 headline choices.

| Processing control | Documented distinction |
|---|---|
| Tap timing | Time Shape: **EXP/LOG, SIGMOID, COSINE, SINE**. Alpha50% spaces taps evenly; lower values progressively shorten gaps, higher values lengthen them. Randomize scatters tap positions. These controls are not additional algorithms or synth voices. |
| Tap panning | With Constant shape, Pan Alpha0%=left and100%=right. **Spread0% preserves the shape/alpha positions**; it does not force mono. Small offsets near zero can cancel some taps. |
| Diffusion / envelope | Diffusion acts before the tap network; its LFO modulates the diffuser. Threshold/Attack/Release control an input envelope follower. The shared Input Gain definition explicitly leaves dry audio unchanged. This is automatic effect-input shaping, not global expression volume. |
| Feedback pattern | Feedback Tap selects the recirculation point. Matching the tap count repeats the whole pattern; a lower tap can start overlapping repeats before that pattern finishes. This is not independent phrase-loop storage. |

The guide refers spillover to the owner manual; no unconditional preset continuity follows. Existing four-second delay, predelay, historical40-versus-current64-tap discrepancy and global-volume questions remain qualified separately. Exact-revision Shopee stock and electrical/display gaps remain open; no files downloaded locally or device operated.

## FM9 original

<!-- firmware-pitch:Fractal Audio::FM9 original begins -->
### Firmware and pitch audit — Fractal Audio FM9 original

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2021-08-27 (manufacturer now shipping announcement). Dated manufacturer launch announcement explicitly says now shipping August27,2021; regional availability may differ. Turbo and MKII dates not substituted. [launch 1](https://www.fractalaudio.com/downloads/manuals/FM9/Fractal-Audio-FM9-Press-Release.pdf) |
| Firmware / latest verification | 12.0 — Latest verified. Current manufacturer downloads explicitly names FM9 Original compatibility for main firmware12.0, July7,2026. Separate USB firmware1.04 and November2026 driver are not main DSP firmware; installed version untested. [firmware 1](https://www.fractalaudio.com/fm9-downloads/) |
| Firmware / release date | 2026-07-07 (day precision) |
| Firmware / release-to-update duration | 4.86 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo is documented polyphonic, ±24 semitones. Dedicated Pitch includes detune, chromatic/intelligent/custom harmony, whammy and octave modes with mode-specific tracking. Current family guide permits one Pitch block on FM9; polyphony is not claimed for every subtype. [pitch 1](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) [pitch 2](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 512 writable presets, eight scenes per preset and up to four block channels; settings/subtypes recalled through channels/scenes. Own firmware3.x manual explicitly covers Original and Turbo. Hardware recall untested. |
| Pitch / DSP resources | One Pitch instance shares finite resources; no verified Virtual Capo CPU percentage located. Own firmware3.x manual recommends about80% on its meter and describes excess-load muting/block-insertion safeguards. Amp, Delay and Reverb run on dedicated cores and barely affect that meter, so it is not total device utilization. Original hardware does not acquire Turbo DSP capacity through a firmware update. |
| Pitch / qualifications | No tracking, latency, CPU or installation measurements. Family-manual resource policy is revision-qualified, not certified behavior on firmware12.0. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fractal Audio FM9 launch press release, August27,2021](https://www.fractalaudio.com/downloads/manuals/FM9/Fractal-Audio-FM9-Press-Release.pdf) — Dated launch explicitly says now shipping; original FM9, before Turbo/MKII. (Manufacturer original PDF text read).
- [FM9 downloads](https://www.fractalaudio.com/fm9-downloads/) — Firmware12.0 July7,2026 explicitly names FM9 Original compatibility; separate USB firmware and driver. (Manufacturer current page read).
- [FM9 Owner’s Manual, firmware3.x, August2022](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) — Own Original/Turbo manual: 512 presets, scenes/channels and CPU policy; some effects use dedicated cores. (Manufacturer original PDF text read, pp2,39,48).
- [Fractal Audio Blocks Guide, November2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — FM9 one Pitch block; Virtual Capo explicitly polyphonic ±24 semitones. (Manufacturer original PDF text read previously in this research session, pp3,76–86).

<!-- firmware-pitch:Fractal Audio::FM9 original ends -->

<!-- model-images:Fractal Audio::FM9 original begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Original FM9 — powered-on top view**

[![Original FM9 — powered-on top view](images/fractal-audio-fm9-original-top-cf438d3dfbf3.jpg)](images/fractal-audio-fm9-original-top-cf438d3dfbf3.jpg)

[Image source](https://www.guitarworld.com/news/fractal-audio-fm9). Manufacturer-credited photograph in Guitar World’s August27,2021 launch article, predating both Turbo variants. Straight top view shows the original panel label, nine smaller illuminated mini-displays and colored switch rings. Promotional screen text is not evidence of present firmware or factory contents.

**Original FM9 — rear connections**

[![Original FM9 — rear connections](images/fractal-audio-fm9-original-rear-aa6ebf706839.jpg)](images/fractal-audio-fm9-original-rear-aa6ebf706839.jpg)

[Image source](https://www.guitarworld.com/news/fractal-audio-fm9). Manufacturer-credited rear photograph in the same original-model launch article. Visible: instrument IN1, stereo balanced IN2/IN3, OUT1 XLR and quarter-inch, OUT2 XLR, OUT3 quarter-inch, ground lifts, phones, PDL1–3, FASLINK II, S/PDIF in/out, USB-B, MIDI in/out-thru and AC inlet/switch. Small power print is soft; no precise electrical rating inferred.

</details>
<!-- model-images:Fractal Audio::FM9 original ends -->


Admitted **2026-11-01** as an **active partial guitar/bass model**, distinct from Turbo and MKII Turbo. Not fully verified; no ownership or live-stock assertion. The complete discovery body follows under its old anchor. Earlier outside-inventory statements are historical checkpoints, not the current admission status.

<!-- comparison evidence begins -->

| Field | Evidence / qualification |
|---|---|
| Instrument scope | Original/Turbo 3.x manual explicitly accepts normal guitar and bass at Input1; Inputs2/3 also permit instruments. Vocal suitability unclassified. [Own connector inventory](#fm9-original--connector-inventory-and-usb-boundaries). |
| Built-in / external / toe expression | No built-in treadle in complete panel inventory. Three shared TRS pedal/switch inputs, linear10–100kΩ; tip supply/ring return/sleeve ground. External toe configuration unverified. [Original hardware](#fm9-original--partial-lcd-discovery);[wiring](#fm9-original--global-volume-memory-and-cpu-scope). |
| Expression / global volume | Local PEDAL1/2/3 can globally control Input1/2/3 or Output1/2/3 Volume without preset blocks. Input changes drive; output scales tails. Endpoints, held-position recall, bypass/phones/USB/recorded-loop coverage unknown. Actual M-VAVE wiring untested. [Own setup](#fm9-original--global-volume-memory-and-cpu-scope). |
| Routing / global output EQ coverage | [Own3.x manual,p93](#fm9-original--global-output-eq-and-custom-scale-storage): separate Out1/2/3 EQs apply across presets to analog jacks and headphones, **excluding USB/digital outputs**. EQ master Level is not proof of global analog-pedal assignment; current12.x behavior untested. |
| Pitch / global custom scales | [Same source,p93](#fm9-original--global-output-eq-and-custom-scale-storage): 32 custom scales,12 chromatic entries each,±24semitones; immediate edits without STORE. This is scale storage,not note-polyphony or32 simultaneous voices. |
| Expression / Volume block scope | **November2026 Blocks Guide,p109:** Volume/Pan requires a modifier on Volume for pedal control; bypass passes or mutes input according to Bypass Mode. Its block-local Output Level is independent of Volume. These controls do not supply global Input/Output Volume endpoints or prove coverage across presets. [Scope and taper choices](#fm9-original--volume-block-versus-global-assignment). |
| Knobs / footswitches / buttons | **9 rotary /9 footswitches /12 buttons**. Six knob-push functions included, not extra buttons. Power and ground-lift switches separate. Text count; visual corroboration pending. [Original release/manual](#fm9-original--partial-lcd-discovery). |
| Controls / label preview and action timing | [August2022 Original/Turbo3.x manual,pp72,78,89–90](#fm9-original--label-preview-and-switch-action-timing): displaying Hold is a preview,not proof of activation. Assigning Hold moves Tap activation to release;timeout0.25–2.00s,default0.5s. Current12.x behavior untested. |
| Display | **Nine individual mini LCDs**, one per footswitch, plus **800×480 color main LCD**. Mini diagonal/resolution/color/touch and main diagonal/touch unknown. MKII larger strip dimensions not transferred. [Exact original evidence](#fm9-original--partial-lcd-discovery). |
| Dimensions / weight | **513W×237D×89H mm;5.44kg**, from printed51.3W×23.7D×8.9Hcm. Rounded20.2W×9.3D×3.5Hinches retained independently. Fails preferred200W×140D. [Own specifications](#fm9-original--partial-lcd-discovery). |
| Processing / concurrency | **14×6 grid**,DSP-limited. June2023 FM9 column:37 available classes,84 summed instance allowances, including routing/control; not84 simultaneous effects. Meter recommendation about80%; dedicated Amp/Delay/Reverb cores barely reflected. [Census](#fm9-original--dated-processing-census-synth-and-looper);[CPU scope](#fm9-original--global-volume-memory-and-cpu-scope). |
| Processing / bypass and scene CPU | **Original/Turbo3.x manual,p48:** bypassed blocks generally retain CPU demand;changing scene/channel can raise it. Extreme Amp/Delay/Reverb settings can strain dedicated cores without appearing onthe mainmeter. USB connection itself doesnot increase usage. Not a current-firmware benchmark. [Own manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf),checked2026-11-01. |
| Live / preset spillover requirements | **Same manual,pp91,121:** global Spillover OFF/DELAY/REVERB/BOTH defaultsOFF. Matching numbered Delay/Reverb blocks must exist across presets;settings,placement andbypass matter. Different time/size can glitch orsweep tails. Serial **MUTE FX IN**,parallel **MUTE IN** are documented block-bypass tail paths. Scene switching is separate fromthe global preset-spillover switch. This doesnot prove gapless whole-preset changes,recorded-loop continuity orglobalEXP attenuation. |
| Live / versioned CPU and spillover | **9.0 warns older factory presets may exceed80% CPU, especially non-Turbo;9.01 permits scene-based recovery when load fits.** [Release-qualified limits](#fm9-original--firmware-cpu-limits-and-spillover-source-conflict) retain the manual’s BOTH versus release-history ALL spillover conflict. Neither establishes universal preset-tail continuity. |
| Categories / Parametric EQ | [November reference](#fm9-original--parametric-eq-band-types-and-ranges): four CPU-limited PEQ instances, five bands each; band-dependent filter types, frequency ranges and blocking slopes. Separate from Drive EQ and the Graphic EQ count conflict; installed equivalence unverified. |
| Categories / choices | Amp,cab,drive,modulation,pitch,dynamics,EQ,delay,reverb,synth,looper androuting/control documented. Shared TYPES column andamp290+/309+ conflict retained; exact current FM9 choice census unknown. Historical FM9 excludes DynamicDistortion,IRPlayer,RTA,ToneMatch,Vocoder;not a current universal No. [Dated table](#fm9--historical-block-inventory). |
| Categories / Chorus names | **27 reference types**, counting Dimension1/2/3 separately; two FM9 Chorus instances, DSP-limited. Voice count is internal to a block, not additional simultaneous blocks. [Named list and LFO restrictions](#fm9-original--november-chorus-type-census). |
| Categories / Compressor names | **19 named reference types**; two FM9 instances, subject to DSP. Look-ahead **0–2ms** adds actual wet-and-dry delay. Auto makeup and compression do not establish global analog pedal volume. [Named census and scope](#fm9-original--november-compressor-type-census). |
| Categories / Flanger names | **31 reference types; two FM9 instances**, DSP-limited. Manual/Depth and stepped-LFO controls do not establish tracking synthesis. [Named November2026 census](#fm9-original--november-flanger-type-census); installed firmware equivalence unverified. |
| Categories / Phaser, Filter, Enhancer | **19/20/3 reference choices;2/4/2 FM9 instances**, DSP-limited. [Named November2026 inventories](#fm9-original--november-phaser-filter-and-enhancer-inventories);current installed equivalence unverified. |
| Categories / Gate, Tremolo, Wah | **4/7/9 reference choices;4/2/2 FM9 instances**,DSP permitting. [Named inventories and articulation limits](#fm9-original--november-gate-tremolo-and-wah-inventories): swell gating,triggered modulation andfilter control are separate fromtracking synthesis andglobal volume. |
| Categories / Delay names and hold scope | **29 reference types;two FM9 Delay instances**,DSP permitting. [November2026 named inventory](#fm9-original--november-delay-types-and-capture-boundaries) distinguishes captured repeats,reverse snippets andwet-only modulation;not extra Looper blocks ortracking synthesis. |
| Categories / Multi-Delay special effects | **39 reference choices: six core types plus33 variants;two FM9 instances**, DSP permitting. [Named inventory and type limits](#fm9-original--november-multi-delay-choices-and-internal-processing): internal comb/ring/filter/chorus processing is type-specific, not extra blocks or synth tracking. |
| Categories / Plex special effects | **45 reference choices: five core algorithms plus40 variants; one FM9 Plex block**, DSP permitting. [Named inventory and capture limits](#fm9-original--november-plex-choices-and-voice-count-boundaries) distinguish internal delay lines, pitch effects and held tails from synth tracking. |
| Categories / Pitch names and tracking | **16 reference types;one FM9 Pitch instance**, DSP-limited. ChromaticNotes/Chords;VirtualCapo polyphonic;Diatonic/Octave Divider single-note. [Named November2026 limits](#fm9-original--november-pitch-types-and-note-handling-scope);Synth remains separately monophonic. |
| Categories / Reverb naming and internal echoes | [November reference follow-up](#fm9-original--reverb-families-and-pre-delay-routing) distinguishes nine naming families from the advertised79 types, and documents internal pre-delay echo routing. Not a completed named census or additional free Delay block. |
| Categories / Reverb and Ring Mod | November2026 reference: **79 advertised Reverb types, not a named census; two FM9 instances. Ring Mod: three modes, one instance.** [Hold/Stack and pitch-processing limits](#fm9-original--november-reverb-and-ring-mod-scope);DSP and installed-firmware qualifications apply. |
| Preset memory | **512 editable presets**,including overwritable factory entries; **eight scenes each**. [Current manufacturer FM9-family default:384](#fm9-original--family-factory-preset-default-and-version-scope);original-revision shipping allocation andcurrent unit contents remain unverified. These occupy the512 locations,not extra protected presets. Four preset-bank backups are separate fromSystem/UserCabs; [range typo andbackup scope](#fm9-original--preset-bank-backups-and-source-range-error). [Own memory](#fm9-original--global-volume-memory-and-cpu-scope). |
| Synth / acoustic | **Three-voice monophonic tracking synth**;notthree-note polyphony. Acoustic input support does not establish electric-to-acoustic simulation,which remains unverified. [Original manual evidence](#fm9-original--dated-processing-census-synth-and-looper). |
| Synth / creative comparison revision scope | [August 2022 Original/Turbo 3.x manual, printed p44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) names Synth, Pitch Shift, Resonator and Ring Mod. Three synth voices remain monophonic; resonant comb-filter chords are not chord-tracking synthesis. [Creative index](../CREATIVE-EFFECTS.md) reuses this dated evidence, not a fresh current-firmware audit. |
| Audio I/O | Mono unbalanced¼-inch Input1;separate stereo balanced¼-inch Input2/3 pairs. Out1:balanced stereo XLR plus same-signal¼-inch Humbuster pair;Out2:balanced stereo XLR;Out3:stereo¼-inch Humbuster. Dedicated¼-inch stereo phones monitorOut1. [Complete named inventory](#fm9-original--connector-inventory-and-usb-boundaries). |
| Controls / external switch linkage | [Original/Turbo3.x manual,p81](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf),checked2026-11-03: **Stand-In Switches reference a programmed switch in a chosen layout**,including Tap/Hold andper-preset functions. Changing that target changes the external switch’s behavior. Direct external modifier/global assignments lack these press/hold andlayout/bank capabilities. This is control mapping,not added onboard LCDs,an independent copy ofthe assignment,orcontinuous expression. Currentfirmware behavior untested. |
| Controls / FC expansion limit | Samep82: up to **two FC-6/FC-12**,with **33 simultaneous main footswitches maximum** (nine onboard+twoFC-12). EachFC adds four expression inputs andfour external switches,listed separately from33. FirstFC gets FASLINK power;second requires an adapter. Custom layouts are needed because factory layouts target nine switches. Controller body/power ratings remain separate exact-model records. |
| Control / digital I/O | Three pedal/switch inputs;FASLINKII forFC,notMFC-101;coaxial RCA S/PDIF in/out,fixed48kHz withinternal/external sync;MIDI In/Out-Thru;USB;grounded AC inlet/switch. USB subtype andphantom tolerance unknown. [Own inventory](#fm9-original--connector-inventory-and-usb-boundaries). |
| Routing / conditional output copies | [Original/Turbo3.x setup](#fm9-original--conditional-output-copies-and-usb-levels): Output2 can copy Output1,excluding USB,only without an Output2 block. Output3 can copy Input1 only without an Output3 block. These routes do not establish universal pedal attenuation. |
| USB audio / MIDI | **8×8 audio plus DAW-visible MIDI-over-USB**. Prose confirms processedrecord1/2,monoDIrecord5 andUSB5/6 reamping viaInput1=DIGITAL. [USB7/8 record-source and playback-pair mapping](#fm9-original--conditional-output-copies-and-usb-levels) are now documented from prose; remaining diagram-only channels stay unassigned. Windows driver required;Mac no driver perdated manual. [Routing](#fm9-original--connector-inventory-and-usb-boundaries). |
| Power | **90–264VAC,47–63Hz,<40W**. CR2032 is backup;operating battery/USB power unknown. DC polarity/adapter-current fields notapplicable tothis AC specification. [Original/Turbo specifications](#fm9-original--partial-lcd-discovery). |
| IR / NAM / capture | **1,024 userIR slots**;FM9-Edit imports.wav/.ir alongside.syx transfer. NativeNAM,convertedNAM andproprietary capture-import workflows unverified. [Import evidence](#fm9-original--ir-import-distinction-and-current-editor). |
| Editor / platforms | FM9-Edit **1.03.22,August25,2026**:macOS10.13+,Intel/M1;Windows10+64-bit. Windows7 unsupported;separate32-bit link retained. Mobile/later architecture support unknown. Preset/scene/block/library/footswitch editor distinct fromdriver/updater. [Current listing](#fm9-original--ir-import-distinction-and-current-editor). [November4 Windows USB driver6.20](#fm9-original--november-driver-listing-and-usb-firmware-separation) supports Windows10+ x86/x64/ARM; this is separate from editor architecture and USB firmware1.04. Earlier6.16 evidence remains dated history. |
| Firmware | Manufacturer12.0,July7,2026,explicitly supports Original/Turbo. Installed version andcurrent equivalence ofhistorical behavior untested. [Support](#fm9-original--partial-lcd-discovery). |
| Looper / drums / live | Dated stereo looper,max120s;Undo while stopped erases all. Erase stopped-only;Record2ndPress Overdub/Play/Stop;tempo quantization. Retention andglobal-volume attenuation unknown. Drums unverified. **Configurable onboard preset−1/+1 documented**;untouched factory pair unverified;default five-preset bank stepping separate. [Original-applicable navigation](#fm9-original--configurable-onboard-preset-down-and-up). [Looper](#fm9-original--dated-processing-census-synth-and-looper);[LCD navigation](#fm9-original--partial-lcd-discovery). |
| Used IDR | No original-revision,condition-confirmed Shopee offer established. |
| New IDR | No original-revision,condition-confirmed Shopee offer established. |
| IDR revision-unverified hardware | **Rp36.000.000**,Bersih Jaya Cleaning,KotaSurabaya,[shop1354606623/item43322190869](https://shopee.co.id/Fractal-Audio-Systems-FM9-MKI-i.1354606623.43322190869),four-month index checked2026-11-01;service unavailable. Same item has conflicting FM3-MKII-Turbo URL slug,two-month FM9MKI snapshot andstaleAugust6–8 delivery. Original/Turbo revision,condition,stock,working state,bundle,warranty,adapter andcheckout unknown. Excluded fromexact-revision new/used ranges;voucher compensation notdeducted. [Full conflict](#fm9-original--partial-lcd-discovery). |
| Categories / crossover, multiband and source selection | [November reference](#fm9-original--crossover-multiband-and-multiplexer-boundaries): two instances each, DSP permitting; frequency splitting, three-band dynamics and one-source selection are distinct. |
| Routing / Mixer | [November guide](#fm9-original--mixer-row-routing-and-phase-alignment): four CPU-limited Mixer instances; six stereo row inputs each, with gain/balance and up to64-sample alignment delay. No block bypass; not six hardware inputs or global volume. |
| Categories / Megatap | [November guide limits](#fm9-original--november-megatap-limits-and-texture-controls): 64 taps per block on FM9; two instances subject to DSP. Distinct from Multi-Delay and Plex; 22-type headline is not a complete named census. |
| Categories / Graphic EQ | [November guide count conflict](#fm9-original--november-graphic-eq-count-conflict): 18 advertised versus16 variants described; four FM9 blocks, DSP permitting. Two variants remain unidentified. |
| Categories / Ten-Tap Delay | [Two named types](#fm9-original--november-ten-tap-pattern-and-timing-boundaries): Ten-Tap Delay andRhythm Tap Delay;two FM9 blocks,DSP permitting. Repeat count,Decay andpattern feedback have different roles. |

| Field | Evidence / qualification |
|---|---|
| Categories / Formant andRotary | [November2026 FM9 reference](#fm9-original--formant-vowels-and-rotary-control-scope):one Formant type,ten vowels,two instances;two Rotary instances,DSP permitting. Vowel/speaker processing isnot synthesizedinstrument generation. |
| Controls / utility andvolume-save scope | [Original/Turbo3.x utilities](#fm9-original--utility-display-and-volume-save-boundaries):mainLCD contrast isseparate frommini specifications;systemreset preservespresets butclears layouts. Output1/2 VolumeInc/Dec auto-saves preset edits;not continuous globalvolume. |
| Categories / Resonator modes | [Manual/Chordal controls andchannel routing](#fm9-original--resonator-chord-modes-and-channel-routing): four internal resonators do not establish four blocks orinput-note polyphony. |
| Categories / Drive special processing | [Drive lo-fi and EQ scope](#fm9-original--drive-lo-fi-controls-and-eq-scope): bit reduction and sample-rate aliasing are processing controls, not converter specifications or tracked synthesis. Three FM9 Drive instances remain CPU-limited. |
| Display / mini-screen adjustment | [Original/Turbo3.x controls](#fm9-original--mini-display-contrast-brightness-and-inversion) distinguish contrast,shared screen/ring brightness andtext inversion;physical specifications andcurrent-version equivalence remain unverified. |
| Categories / Drive named inventory | **87 reference variants**:85 printed rows withTimothy Up/Down/Mid expanded tothree. FM9 allows **three Drive instances**,CPU permitting. [Named source inventory](#fm9-original--november-drive-name-census-and-counting-basis);not87 simultaneous effects orinstalled-library verification. |
<!-- comparison evidence ends -->

### FM9 original — partial LCD discovery

Checked **2026-11-01**; **partial discovery outside active model counts**. Separate original FM9,FM9 Turbo andMKII Turbo;shared firmware does not establish identical hardware.

The [manufacturer press release,August27,2021](https://www.fractalaudio.com/downloads/manuals/FM9/Fractal-Audio-FM9-Press-Release.pdf) explicitly gives **nine footswitches,each with a mini LCD andvariable-color LED ring**,plus a color main screen. LCD color,touch,mini diagonal/resolution remain unknown;LED color is separate. It documents instrument input,stereo auxiliary I/O,8×8 USB audio,three pedal/switch jacks andFM9-EDIT. Launch availability is historical,not current stock.

| Field | Exact-revision evidence / qualification |
|---|---|
| Manual scope | [Manufacturer3.x manual,August2022](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) expressly covers **Original andTurbo**;MKII is not named. |
| Controls / display | Printedp128: **9 knobs,12 buttons**,six knobs withpush functions included. Nine footswitches independently documented above. Main **800×480 color LCD**;main diagonal/touch unknown. No visual census;do not transfer MKII knob-press accounting. |
| Dimensions / mass / power | Printedp128: **51.3W×23.7D×8.9H cm =513W×237D×89H mm;5.44kg**. Also prints20.2W×9.3D×3.5Hinches;retain rounded source units. **90–264VAC,47–63Hz,<40W**;CR2032 is backup,not operating-battery evidence. USB power unknown;DC polarity notapplicable toAC specification. |
| Pedal / live display | Printedpp9–10,128: three TRS pedal/switch inputs;linear10–100kΩ pedals. Mini labels show Tap,thenHold while depressed. Default banks step five presets;bank stepping is notindividual preset down/up. Global assignment,endpoints,recall andoutput coverage await exact-model profiling. |

**IDR hardware lead,revision unresolved:** [shop1354606623/item43322190869](https://shopee.co.id/Fractal-Audio-Systems-FM9-MKI-i.1354606623.43322190869),Bersih Jaya Cleaning,KotaSurabaya,**Rp36.000.000**,four-month indexed snapshot withservice unavailable. The same item’s [older conflicting FM3-MKII-Turbo slug](https://shopee.co.id/Fractal-Audio-Systems-FM3-MKII-Turbo-i.1354606623.43322190869) has a two-month snapshot titledFM9MKI,August6–8 delivery text andthe same ask. Title/slug conflict remains;notproof ofOriginal versusTurbo hardware,working condition,new/used status orlive stock. Accessories,warranty,adapter andcheckout total unknown;excluded from exact-revision new/used ranges. Voucher compensation notdeducted.

[Current manufacturer download listing](https://www.fractalaudio.com/fm9-downloads/) explicitly supports Original andTurbo withfirmware12.0,July7,2026. This establishes listed support,not installed firmware orcompatibility ofevery historical behavior. Full processing/category census,memory,synth/acoustic,I/O,IR/NAM/capture,editor requirements andlooper scope remain incomplete. No local download,device operation,purchase orvisual inspection.

### FM9 original — global volume, memory and CPU scope

Checked **2026-11-01**, [manufacturer3.x manual,August2022,pp10–11,39,48](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf);cover explicitly includes Original andTurbo. This resolves selected earlier discovery gaps,not a complete/current-firmware profile.

| Field | Documented boundary |
|---|---|
| Global analog volume | MIDI/Remote→Other assigns local PEDAL1/2/3 to Input1/2/3 orOutput1/2/3 Volume without preset blocks. Input affects drive/dynamics;output scales tails. Avoid assigning the same pedal as both globalVolume andExternalController. |
| Wiring / range / recall | TRS:tip supplies voltage,ring returns position,sleeve ground. Linear10–100kΩ. Calibration is separate;numeric volume endpoints,held-position recall andbypass/phones/USB/recorded-loop attenuation remain unknown. Actual M-VAVE wiring untested. |
| Memory | **512 editable presets**,including overwritable factory entries;**eight scenes each**. Factory-filled count unresolved;not512 plusprotected presets. |
| DSP | **14×6 grid**. Recommended meter load approximately80%;overload mutes processing,insertion can be refused. Amp,Delay andReverb run on dedicated cores andbarely affect this meter;meter percentage is notcomplete capacity. Currentfirmware12 equivalence untested. |

No downloads ordevice operation. This partial profile remains outside active counts;headphone socket andpreset down/up must remain separately tracked.

### FM9 original — connector inventory and USB boundaries

Checked **2026-11-01**, [manufacturer3.x Original/Turbo manual,pp21–26](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Named inventory for this documented revision,not device inspection.

| Field | Documented scope |
|---|---|
| Inputs | Mono unbalanced¼-inch Input1 explicitly accepts guitar/bass. Inputs2/3 are separate stereo balanced¼-inch pairs forline,return orinstrument use. |
| Outputs / phones | Output1:balanced stereo XLR plus simultaneous same-signal¼-inch Humbuster pair. Output2:balanced stereo XLR. Output3:stereo¼-inch Humbuster;unity gain atfully clockwise. Dedicated¼-inch stereo headphones monitorOutput1. |
| Other connectors | Three pedal/switch jacks;FASLINKII forFC controllers,notMFC-101;coaxial RCA S/PDIF in/out fixed48kHz withinternal/external sync;MIDI In/Out-Thru;USB;grounded AC inlet/switch. USB subtype andphantom tolerance unknown. |
| USB / MIDI | **8×8 audio** plus **DAW-visible MIDI-over-USB**,unlike originalFM3. Windows requires driver;Mac doesnot. These are USB requirements,not current editor requirements. |
| USB / verified routing | pp25–26:record1/2=processed main output;DI tutorial records monoInput5. Reamping selectsUSB5/6 asdigital source andInput1=DIGITAL;restoreANALOG afterward. Foot-controller actions are notrecorded inthat DI. Complete remaining channel map notassigned fromflattened diagram. |

Global pedal attenuation ofUSB playback,phones,bypass andrecorded loops remains unverified. No downloads,installation ordevice operation. This remains a partial lead outside active counts.

### FM9 original — IR import distinction and current editor

Checked **2026-11-01**. [Original/Turbo3.x manual,p108](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf): **1,024 userIR slots**;FM9-Edit explicitly imports **.wav/.ir** alongsideSysEx **.syx** transfer. No NAM/capture workflow established.

[Current manufacturer FM9-Edit listing](https://www.fractalaudio.com/fm9-edit/) gives **1.03.22,August25,2026** forMac/Windows. **macOS10.13+**,explicitIntel/M1 compatibility;**Windows10+,64-bit**. Windows7 may work butis unsupported. The separate32-bit download link doesnot override the stated supported requirements. Later Apple/Windows architectures andmobile editing remain unverified.

The editor manages presets,scenes,blocks,templates,libraries andonboard/FC footswitch assignments;it is notmerely a driver orupdater. [Original-compatible firmware listing](https://www.fractalaudio.com/fm9-downloads/) supplies the model-support context. No app,driver,firmware orIR downloaded/installed;no device test. Exact currentcategory choices andlooper behavior remain pending.

### FM9 original — dated processing census, synth and looper

Checked **2026-11-01** against the [manufacturer June2023 Blocks Guide,p3](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The exact FM9 instance column has **37 nonzero block classes,84 summed allowances**,including routing/control. The [complete retained historical table](#fm9--historical-block-inventory) preserves each entry andshared TYPES column. This source predates MKII;current firmware12 equivalence remains unverified.

The84 allowance sum also equals the14×6 grid size,but doesnot prove that all blocks fit their routing orDSP budget simultaneously. Two Amp blocks,three Drives,four Filters andone Synth plusone Looper are examples ofper-class allowances,not algorithm counts. Five classes havezero FM9 instances:Dynamic Distortion,IR Player,RTA,Tone Match,Vocoder. Shared TYPES totals andinternal amp290+/309+ conflict remain qualified;no current exact-choice census claimed.

[Guide pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf):**stereo looper,max120seconds**. Undo while stopped erases everything;during playback it removes/restores thelatest layer. Erase requires stopped playback. Record2ndPress chooses Overdub/Play/Stop;tempo quantization andseparate playback/dry levels documented. Preset/power retention andglobal-pedal attenuation remain unknown.

[Original/Turbo3.x manual,p44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) explicitly describes a **three-voice monophonic tracking synth**;notthree-note polyphony. Acoustic input is separately supported;electric-to-acoustic conversion remains unverified. No downloads ordevice tests. Full comparison summary/admission review remains pending.

### FM9 original — preset-bank backups and source range error

Checked **2026-11-01**,[Original/Turbo3.x manufacturer manual,printedp103](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Presets are backed up as four128-location banks:A0–127,B128–255,C printed **265–383**,D384–511. The printed C range contains119 locations andleaves256–264 uncovered,contradicting the stated128-per-bank organization. **256–383 is the arithmetic expectation,not a corrected quotation orindependently inspected backup file.**

The manual directs backing up all four banks for all presets. SYSTEM separately covers SETUP settings,including FC,Global,I/O,MIDI/Remote andTuner;UserCabs have their own bank. A preset-only backup therefore does not establish complete system/cab preservation. Bank organization doesnot establish factory-filled counts oradd preset capacity. No backup file,firmware orsoftware was downloaded,andno device operation performed.

### FM9 original — configurable onboard preset down and up

Checked **2026-11-01**,[manufacturer Footswitch Functions Guide,v1.3,April2022,pp2,5–6](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf). It explicitly covers FM9 onboard switches. **Preset Inc/Dec** accepts−1/+1 steps,wrap andlower/upper preset limits;assign through EZ orEdit Layout/Switch. This establishes configurable sequential navigation on the original FM9,not merely bank stepping or a requirement for an external FC.

Mini labels can show current/destination names,numbers,custom text oraction;names use the first10 characters. These are readout options,not additional LCDs. The earlier unverified down/up field is superseded only for configurable capability. Untouched factory assignments,current firmware12 behavior andglobal expression coverage remain untested. No download ordevice operation.

### FM9 original — volume block versus global assignment

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide,pp3,109](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The FM9 column allows four Volume/Pan blocks,subject to routing/CPU;not four pedal inputs. The chapter distinguishes simple volume andAuto-Swell. Pedal operation requires a modifier on the block’s Volume parameter; separate Output Level sets block gain. Tapers:Linear,Log30A/20A/15A/10A/5A andS-Taper. Input Select permitsStereo/LeftOnly/RightOnly;Pan Left/Right is separate. Bypass Mode determines pass-through versus mute.

These are **preset-block controls**,not evidence of global assignment,global adjustable endpoints,held-position recall oruniversal bypass/headphone/tail/looper attenuation. The documented global Input/Output assignments remain separate. This dated guide is not an installed-firmware test. No local download ordevice operation.

### FM9 original — November Chorus type census

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide,pp3,25–26](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Complete reference list: Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Japan CE-2; Warm Stereo; 80’S Style; Triangle Chorus; 8-Voice Stereo; Tape Chorus; Dimension 1; Dimension 2; Dimension 3; 4-Voice Analog; 8-Voice Analog; Stereo Tri-Chorus; Dual Chorus; Tape Flanger; Japan CE-1 Chorus; Japan CE-1 Vibrato; Japan CH-1; MX234; Small Copy; Japan CE-2 Bass; Vibrato; Rockguy; MX134 Stereo.

Expanding the grouped Dimension(1/2/3) yields **27 distinct choices**. Up to eight internal voices are described; more than two forces the Sine LFO. Selecting another waveform resets voices to two. Dual Chorus has independent left/right Rate and Depth. These parameters do not establish tracking polyphony. This reference census is not installed-firmware certification; older counts remain dated. No download or device operation.

### FM9 original — November Compressor type census

Checked **2026-11-03**, [manufacturer November2026 Blocks Guide,pp3,27–29](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Complete reference names: Modern VCA Compressor; Classic VCA Compressor; VCA FF Sustainer; VCA Bus Compressor; VCA FB Sustainer; Analog Compressor; Analog Sustainer; Compander; Dynami-Comp Classic; Dynami-Comp Modern; Dynami-Comp Soft; Dynamics Processor; JFET Studio Compressor; JFET Pedal Compressor; Optical Compressor; Econo-Dyno-Comp; Vari-Mu Tube Compressor; Rockguy Compressor; Citrus Juicer.

The19 names reconcile the comparison table’s type count, not an installed-firmware census. Sustainer types raise quieter signals; Dynamics Processor permits downward compression or upward expansion. Look-ahead0–2ms delays both wet and dry audio; it is not measured total hardware latency. Compander combines compression/expansion and lacks a Sidechain page. Parameters vary by type. Older counts and release additions remain dated; do not add them again. No download or device operation.

### FM9 original — MIDI note boundary and backup-battery scope

Checked **2026-11-04** in the [manufacturer August2022 Original/Turbo manual,firmware3.x,printedpp128–129 (PDF134–135)](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf).

- The MIDI matrix marks **Note Number,Note On/Off velocity,aftertouch andPitch Bend unsupported in both directions**. MIDI connectivity therefore does not establish keyboard-note triggering of the Synth block or guitar-to-MIDI note output in this documented revision. This does not describe current12.x/MKII behavior by inference.
- **CC receive/transmit andPC control are supported**. Received CC functions are globally assigned; External Controllers can modify preset parameters. That is control routing,not MIDI-note synthesis or proof of universal analog-pedal volume coverage.
- The specification lists a **CR-2032 backup battery**,with published life greater than ten years. It is not an operating-power battery or a guaranteed remaining-life measurement. Operating supply remains **90–264VAC,47–63Hz,<40W**;USB bus power is not established.

No MIDI sent,battery serviced ordevice operated. Existing nine-display evidence,revision-conflicted Shopee offer andactive membership remain unchanged.

### FM9 original — conditional output copies and USB levels

Checked **2026-11-04** in the [manufacturer August2022 Original/Turbo manual,firmware3.x,printedpp94–96 (PDF100–102)](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf).

- **Output2 Copy Output1** duplicates the mix with separate front-panel level control, but **excludes USB audio** and works only when the preset has no Output2 block. **Output3 Copy Input1** supplies an analog DI only when no Output3 block is present.
- **Output3 Boost/Pad:0,6,12,18dB** pairs a converter-input boost with an output cut, preserving level while reducing noise; increased converter clipping risk remains. This is not extra volume gain or an expression range.
- Separate **USB playback-pair levels range −40…+20dB**. They are not global analog-pedal endpoints.
- **USB7/8 recording source selects Input2 or Input3**. **USB Output Mapping** swaps the first two computer-playback pairs between physical Output1/Output2. This prose resolves those paths without reconstructing the flattened diagram; it does not add channels.

These documented routing exceptions do not resolve pedal-position recall, bypass or all-source attenuation. Current firmware12 behavior remains untested; no device settings changed or files downloaded.

### FM9 original — family factory-preset default and version scope

Checked **2026-11-04** in [Fractal’s Installing Factory Presets support article](https://support.fractalaudio.com/en-US/installing-factory-presets-1410465),which names **FM9** alongside Axe-Fx/FM3 but does not distinguish Original,Turbo orMKII revisions. It states a **384-preset default in000–383**,or001–384 with Display Offset;all are editable. This adds current family-level evidence,not proof of2021 original-model shipping contents or a specific used unit’s filling. The original manual’s512-location total remains separate.

The complete factory set overwrites **Banks A,B,C**;selected-bank loading is separate from an all-four-bank user backup. Newer preset sets are not backward-compatible with older firmware;forward compatibility can still require adjustments. This extends the [already recorded family qualification](#fm9-mkii-turbo--manufacturer-family-factory-filling),not a new package inspection. No preset data downloaded ordevice operated.

### FM9 original — label preview and switch-action timing

Checked **2026-11-04**, [manufacturer August2022 Original/Turbo manual,firmware3.x,printedpp72,78,89–90 (PDF78,84,95–96)](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). **A Hold label appears while pressing,even before its action fires**;Reveal Hold can expose all Hold labels. Displaying a label is not activating that function.

Without a Hold assignment,Tap fires on depression. With Hold assigned,Tap fires on release before timeout;holding past timeout normally fires Hold without Tap. **Hold Function Timeout:0.25–2.00seconds;default0.5seconds.** Optional **SWITCH UP** mode postpones Hold activation until release for musical timing. This is switch-action timing,not audio processing latency.

The global **Per-Preset Overrides** setting can disable presets taking over layout switches;it does not remove the separately defined placeholder mechanism by inference. Current12.x/MKII equivalence andinstalled settings remain untested. Mini-display dimensions,expression coverage andexact-revision Shopee condition remain unresolved. No download ordevice operation.

### FM9 original — current USB driver and separate USB firmware

Checked **2026-11-04** against the [manufacturer FM9 downloads page](https://www.fractalaudio.com/fm9-downloads/),which explicitly identifies Original/Turbo support. **Windows USB driver6.16,June10,2026**,requires Windows10+ and lists **x86,x64,ARM** for USB audio and MIDI-over-USB;Windows7/8 instead use legacy5.12. This is driver support,not native ARM FM9-Edit certification.

**USB firmware1.04,June2,2023**,supports an internal hardware revision change. The manufacturer says it is **not required if1.03 is already installed**,although it can be installed over1.03. This version is separate from main processing firmware12.0 and the Windows driver. No package downloaded,installed ordevice updated;installed versions andcurrent OS behavior remain untested.

### FM9 original — November Flanger type census

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,48–50](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Reference choices (**31**): Analog Mono; Analog Stereo; BBF-2; Binary Flange; Cancel Flange; Count of Flanging; Cuda Flange; D/AD 185; Deluxe Mystery; Digital Mono; Digital Stereo; Electric Mystery; FAS Flanger; Harmonoflange; Hemisflange; Lofty Flange; Manual Thru-Zero Flanger; Melodic Flange; MXF-117; Pop Flanger; Scion Stereo Flange; Spirit Flange; Starship Flanger; Step Flanger; Stereo Jet; Thru-Zero; Trippy Flanger; Tubular; Vowel Flanger; Zero Flanger; 80’s Rack Flanger.

FM9 permits **two Flanger instances**, subject to DSP;31 types are alternatives, not simultaneous slots. Depth0 enables Manual sweep;maximum Depth disables Manual. Feedback−100…+100 reverses regeneration phase belowzero andcan produce ringing at extremes. LFO Quantize steps modulation;these effects do not establish tracking synthesis. Thru-Zero offers Off/Auto/Manual. Current installed library andfeature-introduction firmware remain unverified;older inventories retained.

### FM9 original — November Phaser, Filter and Enhancer inventories

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,44–45,73–75](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Reference choices:

- **Phaser (19):** Digital Mono; Digital Stereo; Script 45; Script 90; Block 90; Classic Vibe; Stereo 8-Stage; Barber Pole; Stripe 90; Naughty Rock; FAS Vibe; Treadle Phaser; Virtuoso Phaser; Borg Phaser; Ultra-Super-Mega Phaser; Mutated Twin-Phaser; Modern Vibe; Hoodoo Vibe; RT Vibe.
- **Filter (20):** All-Pass; Auto-Wah; Band-Pass; Envelope Filter; Feedback Comb; Feedforward Comb; High-Pass; High-Shelf; High-Shelf 2; Ladder Filter; Low-Pass; Low-Shelf; Low-Shelf 2; Notch; Null; Peaking; Peaking 2; Tilt EQ; Touch-Ladder; Touch-Wah.
- **Enhancer (3):** Modern Enhancer; Classic Enhancer; Stereoizer.

FM9 instance limits: **Phaser2,Filter4,Enhancer2**,DSP permitting;type choices are alternatives. Phaser uses2–12 stages ineven steps,not pitch transposition. Filter Null retains gain/phase/pan controls without frequency shaping. Classic Enhancer’s right-channel delay0–20ms can cancel frequencies when summed;Modern/Stereoizer use frequency separation. Filter/vibe processing doesnot establish synthesis. Installed equivalence andintroduction firmware remain unverified;older evidence retained.

### FM9 original — November Pitch types and note-handling scope

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,76–79](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). **16 reference types:** Dual Detune; Dual Detune Delay; Quad Detune; Dual Chromatic; Quad Chromatic; Quad Chromatic Delay; Dual Diatonic; Quad Diatonic; Quad Diatonic Delay; Custom Shifter; Arpeggiator; Classic Whammy; Advanced Whammy; Octave Divider; Crystal Echoes; Virtual Capo.

FM9 allows **one Pitch block**,DSP permitting. Chromatic types offerNotes/Chords tracking and±24semitones;Virtual Capo explicitly supports polyphonic±24semitone transposition. Thethree Diatonic types requiremonophonic input;their±25-degree range isscale steps,notsemitones. Whammy’s single generated voice doesnot establish input-note polyphony. Arpeggiator is16-step intelligent pitch sequencing,not a separate tracking synth. Detune andCrystal types do not use thepitch detector.

**2026-11-05 follow-up, same guide p83:** Octave Divider works as intended with single notes; Whammy offers NOTES/CHORDS tracking optimization. These are algorithm-specific qualifications, not synth polyphony.

Stereo input/voice routing isseparate fromnote handling. Installed equivalence,feature-introduction firmware andtracking performance remain unverified;the separately documented Synth remains monophonic. Original/Turbo2022 evidence stays dated,not overwritten.

### FM9 original — November Delay types and capture boundaries

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,31–36](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). **29 reference types:** Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Mono Tape; Stereo Tape; Ping-Pong; Dual Delay; Reverse Delay; Sweep Delay; Ducking Delay; Vintage Digital; 2290 w/ Modulation; Ambient Stereo; Deluxe Mind Guy; Mono BBD; Stereo BBD; Lo-Fi Tape; Stereo Mind Guy; Diffused Delay; Graphite Copy Delay; Worn Tape; Zephyr; DM-Two Delay; Stereo Trem Delay; Wandering Delays; Pan Delay; Dual Head Tape; Surround Delay.

FM9 permits **two Delay instances**,DSP limited;Multitap,Plex,Megatap andTen-Tap are separate block families. Common Delay time maximum is16s. **Hold** closes the input;**Stack** continues accepting new audio. Their feedback100% retains repeats indefinitely;lower values decay. This isdelay-memory capture,not a tracking synth orproof ofpersistent loop storage. Reverse handles successive recorded snippets;Run Off mutes playback while recording continues,andTrigger Restart synchronizes a new capture withRun activation. Stereo Trem modulates wet repeats;Sweep adds LFO-controlled filtering. Installed equivalence,introduction firmware andglobal pedal attenuation remain unverified;older evidence retained.

### FM9 original — November Gate, Tremolo and Wah inventories

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide,pp3,52,106–107,110](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). Named reference choices:

- **Gate/Expander (4):** Classic Expander; Classic Gate; Modern Expander; Modern Gate.
- **Tremolo/Panner (7):** Tremolo; Bias Trem; Harmonic Trem; Optical Trem 1; Optical Trem 2; Neon Trem; Panner.
- **Wah (9):** FAS Wah; Clyde; Cry Babe; VX846; Color-Tone; Funk Wah; Mortal; VX845; Paragon.

FM9 instance limits are **Gate4,Tremolo2,Wah2**,subject toDSP. The separate Input-block gate isnot counted asanother Gate/Expander type. Modern Gate’s slower attack supports swells;sidechain filters affect detection,not output EQ. Tremolo Trigger Threshold restarts modulation with playing;Off allows free-running LFO. Bias/Harmonic types can distort;PannerWidth above100% uses psychoacoustic widening. These are articulation/spatial effects,not pitch tracking.

Wah Control can use a pedal,LFO orfixed position. Min/Max Frequency set its sweep;they are not volume endpoints. Wah includes switchable8-band EQ. None establishes global analog-volume assignment. Current installed equivalence,introduction firmware andmeasured behavior remain unverified;older evidence preserved.

### FM9 original — November Plex choices and voice-count boundaries

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide, pp3,87–90](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf).

**Five core algorithms:** Plex Delay; Plex Detune; Plex Shift; Plex Verb; Shimmer Verb.

**Forty variants:** Ambient Depths; Bronze Harps; Cacophonizer; Celestial Shimmer; Critters; Dancing Detune; Delay Swell; Demi-Semi Delay; Detuned Space; Detuned Space 2; Discrete Echoes; Dissolving 16ths; Echo Hall; Econo Shimmer; Econo Shimmer 2; Ganymede; Gnome Shifter; Gold Harps; Golden Delay; Golden Detune; Golden Shimmer; Granular Echoes; Gritty Shimmer; Helium Shimmer; Intrigue; Lunar Detuner; Melting Delays; Mod Wash; Occult Verb 1; Occult Verb 2; Ping-Pong Reverse; Plex Tape Echoes; Reverse Oct 4; Reverse Oct 8; Reverse Plex; Sample/Hold Delay; Scintillation; Sirocco; Subtone Shimmer; The Cytherians.

FM9 permits **one Plex block**, DSP limited. Up to eight internal delay lines increase CPU demand; they are not eight blocks or input-note polyphony. Plex Delay has no pitch processing; Detune offers ±50 cents per voice, Shift ±24 semitones. **Hold** retains the tail while closing input; **Stack** retains it while accepting more audio. Reversed pitch granules differ from reversing an entire phrase. These are delay/pitch/reverb processes, not proof of tracking synthesis or persistent loop storage. Installed equivalence and introduction firmware remain unverified; older evidence retained.

### FM9 original — firmware CPU limits and spillover source conflict

Checked **2026-11-04** in the [manufacturer-authored cumulative FM9 release-history PDF on a mirror](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf), headed **12.00,July7,2026**, matching the [manufacturer listing explicitly supporting Original/Turbo](https://www.fractalaudio.com/fm9-downloads/). Original PDF text, not the host’s shortened HTML summary. No package downloaded or device updated.

| Revision | Exact original-model-relevant boundary |
|---|---|
| **9.0 —2025-04-23,PDFp9** | Some older factory presets can exceed **80% CPU**, especially on standard/non-Turbo FM9. Replacement factory presets are separate from firmware and are not automatically installed. This is a dated compatibility warning, not a benchmark for every preset or current unit. |
| **9.01 —2025-05-08,PDFp8** | A scene change can clear CPU LIMIT **if the selected scene fits below the limit**. Scene switching is not unconditional overload recovery; bypassed blocks may still consume CPU as separately documented. |
| **2.01 —2022-04-15,PDFp39,incorporating2.0beta notes** | Spillover **ALL** additionally includes Plex,Multitap,Megatap andTen-Tap delays. The source separately states Output1/2 Mode MUTE leaves USB playback audible; this is not all-source volume coverage. |

**Preserved source conflict:** the [August2022 Original/Turbo3.x manual,printedpp91,121](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) lists **OFF/DELAY/REVERB/BOTH**, without ALL. Its same-numbered-block/settings/placement and bypass qualifications remain dated evidence. The earlier release history explicitly adds ALL; whether this reflects stale manual text or another revision difference is unresolved. Do not turn the shorter manual list into proof that original FM9 lacks extended-delay spillover, or infer guaranteed continuity from the release note. Current installed menu,firmware andbehavior remain untested;global pedal range andall-output coverage remain separate questions.

### FM9 original — November Multi-Delay choices and internal processing

Checked **2026-11-04**, [manufacturer November2026 Blocks Guide, pp3,62–68](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf).

**Six core types:** Quad-Tap Delay; Quad Parallel Delay; Quad Series Delay; Quad Diffusor; Quad Tape Delay; Quad Tap Band Delay.

**Thirty-three variants:** 1210; A.H. Clean Long; A.H. Clean Short; A.H. Lead Long; A.H. Lead Short; A.H. Swell Long; A.H. Swell Short; Aerosol; Ambient Quad Tape; Ambient Tape Delay; Aurora Delay; Camera Obscura; Centaurus X-3; Circular Delays; Comb Filter Delay; Dub Echo; Filtered Mod Band Delay; Kilimanjaro; L-C-R-C; Matterhorn; MD Chorus; Mono Diffuser; PCM Circular; PCM Pan; Pealing Bells; Quad Chorus; Rhythmic Bands; Shadows Taps; Space Tape; Stereo Shadows; Strange Things; Swing Ping; Ya-Ya Delay.

FM9 permits **two Multi-Delay instances**, DSP limited. Four internal taps are not four blocks or input-note polyphony. Quad Parallel/Series include comb filters and ring modulators; their master depth/mix defaults0% must be raised to hear them. Quad Tape omits individual chorus. Quad Tap Band Delay places bandpass filters outside feedback. Diffusor uses four serial two-second diffusors for echo/reverb textures. VP4-specific additions/renamings are not transferred. Installed equivalence, introduction versions and measured performance remain unverified; older evidence retained.

### FM9 original — November Reverb and Ring Mod scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide, printed pp3,93–97](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). **79 Reverb types** is its summary total, not a complete named census; **two Reverb instances** are available to FM9, DSP permitting. Hold closes input while sustaining the tail; Stack permits layering. Integrated two-voice pitch processing can reverse individual segments; Spring types omit pitch shifting and modulation. High pitch mix/feedback can destabilize the matrix/feedback configurations.

**Ring Mod: Classic, SSB Upper, SSB Lower; one FM9 instance.** The latter modes isolate opposite sidebands. Its oscillator spans2–2000Hz with0.25–4× multiplication; optional pitch tracking has Guitar/Bass modes. This is modulation, not proof of polyphonic synth tracking.

These are preset-block capabilities. Current installed equivalence, introduction firmware, global pedal attenuation and complete reverb-name inventory remain unresolved. Older evidence is retained; no device operation or local download.


### FM9 original — November Megatap limits and texture controls

Checked **2026-11-05**, [manufacturer Blocks Guide, November 2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed pp3,57–58. FM9 permits **two Megatap blocks**, subject to CPU; each uses **1–64 taps** over a **four-second** delay line, with up to **one-second predelay**. The 128-tap specification belongs to Axe-Fx III. The table advertises **22 types** but these pages do not enumerate their names; no complete named census is claimed.

Time, amplitude and pan patterns shape the repeats; random timing/level variation, input diffusion and an envelope follower create dense textures or swells. Feedback can restart before the preceding pattern finishes. Near-zero Stereo Spread settings can cancel some taps. These are delay processes, not tracked synthesis. Spillover depends on the owner-manual configuration; installed-firmware equivalence and introduction version remain unverified.

### FM9 original — November Graphic EQ count conflict

Checked **2026-11-05**, [manufacturer November 2026 Blocks Guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf), printed pp3,53. The comparison advertises **18 Graphic EQ types** and permits **four FM9 instances**, subject to CPU. The detailed prose accounts for **16 variants**: eight combinations of 10/8/7/5 bands with Constant/Variable Q; five passive choices (5-band Mark,5-band,4-band,3-band,3-band Console); 4-Band JMPre-1; 7 Band Pedal; and 7 Band Bass Pedal. The two additional advertised types are not identified here; this is not a complete 18-name census or proof they are absent.

Bands permit ±12dB adjustment. Master Q changes bandwidth across bands; this is a block parameter, not global volume assignment. These EQ choices do not establish synthesis. Current installed-version equivalence and introduction firmware remain unverified. Older category evidence is preserved.

### FM9 original — November Ten-Tap pattern and timing boundaries

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed pp3,103–104](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The complete type list is **Ten-Tap Delay;Rhythm Tap Delay**. FM9 permits **two instances**,subject to CPU;this is separate from Delay,Multi-Delay,Megatap andPlex.

Ten-Tap sets **one toten echoes**,using Decay andindividual tap levels (**−80…+20dB**) rather than ordinary feedback toshape their level progression. Rhythm Tap uses the same algorithm with custom timing: milliseconds,rhythmic divisions,or**Learn** via ENTER. Its feedback repeats the whole pattern. It omits Ten-Tap’s Delay Time/Tempo,Number ofTaps,Shuffle andRatio controls. Tap times refer to the preceding tap,not ten absolute positions measured fromthe dry attack;the first Learn press represents the dry event. Mono mode permits twice the per-tap delay ofstereo,withoutan absolute maximum specified here.

These are rhythmic delay capabilities,not tracking synthesis. Spillover remains configuration-qualified;introduction firmware,installed-version equivalence andglobal expression/tail coverage remain unverified. Older evidence preserved;no downloads ordevice test.

### FM9 original — Formant vowels and Rotary control scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,51,98](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicit FM9 column. Installed equivalence andintroduction firmware unverified;older evidence retained.

| Field | Reference evidence / qualification |
|---|---|
| Categories / Formant | **One type,two FM9 instances**,DSP permitting. Ten vowels:AAA,EEE,III,OHH,OOO,EHH,AHH,AWW,UHH,ERR. Select Start/Middle/End;Control morphs between them manually orvia modifier. Stereo channels process independently. Vowel filtering isnot tracked synthesis ormicrophone-driven vocoding;FM9 haszero Vocoder instances inthecomparison table. |
| Processing / Rotary | **Two FM9 instances**,DSP permitting;no named type census given here. Rate0 parks rotation;separate drum/rotor acceleration andrelative drum speed shape transitions. Mic spacing0 simulates mono;stereo spread changes width. These speaker-motion controls do not generate organ notes or establish instrument synthesis. |


### FM9 original — utility display and volume-save boundaries

Checked **2026-11-05**, [manufacturer August2022 Original/Turbo3.x manual,printed100–101](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Revision-qualified,not current installed-behavior testing.

**Output1/2 Volume Increment/Decrement** changes thecurrent preset’s MAIN level in1dB steps andsaves it,including other unsaved parameters/bypass states. The maker specifies momentary127/0 switching andwarns against expression-pedal use. This isdifferent fromthe separately documented continuous global Input/Output Volume assignment.

Utilities’Display slider adjusts mainLCD contrast/viewing angle,not established miniLCD specifications. ADC Levels shows level-knob/expression readings andpermits exact-percentage output setting;it doesnot establish global pedal endpoints. Systemreset preservespresets butclears footswitch layouts;ClearPresets andClearUserCabs areseparate commands. Firmware andUSBfirmware versions areseparately displayed. No reset,save,MIDI,download ordevice operation performed.


### FM9 original — Drive lo-fi controls and EQ scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide, printed pp3,39,41–42](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). **Bit Crusher** is a named Drive choice. **Bit Reduce** subtracts the displayed number from24-bit resolution:20 therefore produces4-bit processing. **Sample Rate** reduction creates intentional aliasing. These controls describe an effect,not hardware converter resolution,USB format ortracking synthesis.

Drive has its own **10-band,2/3-octave EQ**,switchable PRE/POST/OFF. That embedded EQ doesnot identify the two missing variants in the separate Graphic EQ block’s18-versus16 count conflict. The FM9 column allows **three Drive instances**,subject to CPU;87 advertised types are choices,not simultaneous effects or a newly completed named census. Installed-version equivalence andintroduction firmware remain unverified;older evidence retained.


### FM9 original — Resonator chord modes and channel routing

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printedpp3,92](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 permits **two Resonator instances**,CPU permitting. Each uses **four parallel feedback delays/comb filters**,with corresponding bandpass filters positioned before orafter the resonators.

**MANUAL** sets individual frequencies **100–10,000Hz**. **CHORDAL** derives frequencies from **MAJOR,MAJOR6,DOMINANT7,MAJOR7,MINOR,MINOR6,MINOR7,DIMINISHED,AUGMENTED**,with root **50–5,000Hz**. These nine settings are chord choices inside a mode,not nine new blocks. Mono input sums L/R into allfour resonators;Stereo feeds left to1/2 andright to3/4. Channel routing andresonant chords do not establish input-note polyphony ortracking synthesis. Installed-version equivalence,introduction firmware andmeasured behavior remain unverified;older evidence preserved.


### FM9 original — November driver listing and USB firmware separation

Checked **2026-11-05**, exact [manufacturer FM9 downloads page](https://www.fractalaudio.com/fm9-downloads/), explicitly naming **FM9 Original and FM9 Turbo**. The Windows USB driver is now **6.20, November 4, 2026**, for **Windows 10+ x86/x64/ARM**, covering USB audio and MIDI-over-USB used by Fractal-Bot/FM9-Edit. Windows 7/8 instead points to legacy5.12. This supersedes the6.16 listing observed above on November4; it does not establish a particular bug fix, changed channel count or native ARM editor. No driver change log was inspected.

The page separately retains **USB firmware1.04, June2,2023**, described as a hardware-revision update not required when1.03 is installed. It is distinct from processing firmware12.0 and the Windows driver. [FM9-Edit](https://www.fractalaudio.com/fm9-edit/) remains **1.03.22, August25,2026**, with the separately qualified desktop OS/32-bit-build requirements above. No software or firmware downloaded or run; hardware, global-volume and market gaps remain open.

### FM9 original — Mixer row routing and phase alignment

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printedpp3,59](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf),explicit FM9 column. **Four Mixer instances** are available subject to CPU; each combines **six stereo grid-row inputs**,not six physical connectors or six additional algorithms.

Inputs correspond to the six rows immediately left of the block; empty rows still retain their numbers. Each row has **0–100% gain**,left/right balance and up to **64 samples (approximately1.3ms)** of alignment delay. These short delays align parallel paths,not musical echo buffers. Output can remain stereo orsum to mono,with independent master level/balance. **Mixer cannot be bypassed.**

This closes a routing-category detail,not a guarantee ofphase coherence for every parallel effect or an all-preset expression-volume assignment. Current installed equivalence andintroduction firmware remain unverified. Original/Turbo2022 evidence,physical-display qualifications andrevision-unresolved IDR offers remain intact. No download ordevice operation.

### FM9 original — Crossover, Multiband and Multiplexer boundaries

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide, pp3,30,60–61](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 permits **two instances each** of Crossover, Multiband Compressor and Multiplexer, CPU permitting. These are separate categories, not extra ordinary Compressor types.

- **Crossover:** two-way stereo, fourth-order Linkwitz-Riley filters;40–800Hz, or400Hz–8kHz with×10. Independent high/low level and pan per channel permit frequency-split processing. Two blocks can form a three-way split.
- **Multiband Compressor:** independent low/mid/high dynamics, then recombination; crossovers50–5000Hz and100–10,000Hz,12/24dB-per-octave slopes, RMS/Peak detection and band mutes. Three bands are internal, not three blocks.
- **Multiplexer:** selects one grid-row, physical-input or USB source at a time, unlike Mixer blending. Stereo/Left/Right/Sum modes; no Bypass or Bypass Mode. The shared chapter’s complete connector menu must not be transferred indiscriminately between products.

This is reference behavior, not installed testing, introduction-firmware identification or proof of global pedal coverage. Qualified exact-revision IDR offers remain unresolved; a targeted Shopee search produced none. Existing sources and conflicts remain intact.

### FM9 original — Parametric EQ band types and ranges

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed pp3,71](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). FM9 permits **four PEQ instances**, CPU permitting; each has five bands. Introduction firmware and installed equivalence remain unverified.

Outer bands1/5 offer Shelving, Shelving2, Peaking, Peaking2 and Blocking. Bands2/4 exclude Blocking; band3 offers only the two Peaking variants. Frequency ranges: band1 **20–2000Hz**, bands2–4 **100–10,000Hz**, band5 **200–20,000Hz**. Q spans **0.1–10**, gain **−20…+20dB**. Outer-band Blocking instead exposes **6–36dB/octave** slope; low Blocking passes frequencies above cutoff, high Blocking passes below. Solo isolates a band for adjustment.

These are controls within PEQ, not extra category choices, physical knobs or tracking synthesis. The separate18-versus16 Graphic EQ count discrepancy remains unresolved; Drive’s embedded EQ is another processor. Existing global-volume and revision qualifications remain. No device operation or download.

### FM9 original — global output EQ and custom-scale storage

Checked **2026-11-05**, [manufacturer FM9 Original/Turbo owner manual,August2022,firmware3.x,printed p93](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Current12.x equivalence remains untested.

Out1,Out2 andOut3 have independent global EQs, selectable Graphic/Parametric/disabled, each with master Level. They alter all presets and cover analog signals at balanced/unbalanced jacks and headphones, **not USB or digital outputs**. The manual cautions that Level can cause clipping or reduce signal-to-noise performance. This EQ scope doesnot establish analog-pedal assignment, volume endpoints or tail/looper behavior.

Custom Shifter has **32 global custom scales**, each mapping the12 chromatic notes to offsets of **−24…+24semitones**. Edits take effect immediately without STORE; soft controls reset one orall values tozero. FM9-Edit supports scale editing/import/export. These are global pitch maps,not preset slots,simultaneous generated voices orproof of chord tracking. Historical scope and existing tracking/firmware uncertainties remain. No settings changed ordevice operated.

### FM9 original — Reverb families and pre-delay routing

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,93–95](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). **Chamber,Cloud,Echo,Hall,Huge,Plate,Room,SFX,Spring** are nine naming families, not nine algorithms or the complete79-name inventory.

Pre-Delay Tempo/Feedback/Mix permit echo processing inside Reverb. At **Pre-Delay Mix100%**, discrete echoes can be heard without reverb. **Pre-Delay Tap OUTPUT** feeds reverb after pre-delay; **INPUT** starts reverb directly while pre-delay echoes run separately. This is internal routing, not another freely placeable Delay block.

**ECONOMY,NORMAL,HIGH,ULTRA-HIGH** trade reverb complexity against CPU. Plate types omit early-reflection controls and Pitch Position; Spring omits pitch/modulation. These distinctions qualify the general parameter list rather than adding simultaneous instances. FM9’s two Reverb instances remain DSP-limited. Installed equivalence, introduction versions and full named census remain unresolved; no device operation or local download.


### FM9 original — mini-display contrast, brightness and inversion

Checked **2026-11-05**, [manufacturer Original/Turbo owner manual,August2022,firmware3.x,printedp90](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). **Mini-Display Contrast** adjusts onboard mini screens;**Mini-Display + Ring Brightness** jointly sets their master brightness andLED rings. **Invert Mini Displays On** gives light text on a dark background. No numeric range is supplied for those three settings.

The adjacent Ring Intensity Bright/Dim entry gives **25–100% /1–50%**,but describes **FC** switches;do not silently assign those ranges to onboard mini screens. Message Hold concerns main-display/connected-FC messages,not a mini-screen refresh specification. Physical size,resolution,color/touch andcurrent12.x equivalence remain unresolved. No settings changed ordevice tested.


### FM9 original — November Drive name census and counting basis

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,39–41](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The exact FM9 column allows **three Drive instances**,CPU permitting. The85 printed type rows account for **87 variants** when the combined Timothy Up/Down/Mid row is expanded tothree. This reconciles the reference-table arithmetic;it is not a device-library census orproof of current installed availability. Introduction firmware remains unverified.

| Printed page | Named reference choices |
|---|---|
| 39 | 77 Custom OD; Angry Chuck; BB Pre; BB Pre AT; Bender Fuzz; Bit Crusher; Blackglass 7K; Blues OD; Bosom Boost; Box o’ Crunch; Colortone Booster; Colortone OD; Compulsion Dist HP; Compulsion Dist LP; DS1 Distortion; DS1 Distortion Mod; Esoteric ACB; Esoteric Bass RCB; Esoteric RCB; Eternal Love; Face Fuzz |
| 40 | FAS Boost; FAS LED-Drive; Fat Rat; FET Boost; FET Preamp; Full OD; Gauss Drive; Griddle Cake; Guardian Photon Speed; Hard Fuzz; Heartpedal 11; Hoodoo Drive; Horizon Precision Drive; Integral Pre; Jam Ray; Klone Chiron; M-Zone Distortion; Master Fuzz; Maxoff 808; MCMLXXXI Drive; Micro Boost; Mid Boost; MOSFET Distortion; NoAmp Bass DI; NoAmp Bass Pre; Nobelium OVD-1; Octave Distortion; OD 250; OD 250 Gray; OD-One Overdrive; Paradigm Shifter; PI Fuzz; PI Fuzz - Bass; PI Fuzz - Ram’s Head; PI Fuzz - Russian; PI Fuzz - Triangle; Plus Distortion; Rat Distortion; Royal Bass DI; SDD Preamp; Shimmer Drive; Shred Distortion |
| 41 | Sonic Drive; Suhr Riot Ge; Suhr Riot LED; Suhr Riot LED/Si; Sunrise Splendor; Sunrise Splendor Hi-Cut; Super Fuzz; Super OD; Swedish Metal; T808 Mod; T808 OD; Tape Distortion; Timothy Up; Timothy Down; Timothy Mid; Tone of Kings; Treble Boost; TS9DX +; TS9DX Hot; Tube Drive 3-Knob; Tube Drive 4-Knob; Tube Drive 5-Knob; Valve Screamer VS9; Zen Master |

**Shimmer Drive is a boost**,not pitch-shifted reverb. Octave Distortion is a drive type,not proof of clean polyphonic transposition. Bit Crusher andthe separately documented Bit Reduce/Sample Rate controls retain their lo-fi role. These names do not establish tracking synthesis oradditional independently placeable blocks. Older sources,global-expression questions andShopee condition/revision qualifications remain intact. No software downloaded ordevice tested.


## FM9 Turbo

<!-- firmware-pitch:Fractal Audio::FM9 Turbo begins -->
### Firmware and pitch audit — Fractal Audio FM9 Turbo

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2022-08 (manufacturer announcement month proxy). Manufacturer timeline dates FM9 Turbo announcement to August2022. Announcement month used as release proxy; exact first shipment day unverified. This is the earlier Turbo, not February2024 MKII. [launch 1](https://www.fractalaudio.com/about/) |
| Firmware / latest verification | 12.0 — Latest verified. Current manufacturer downloads explicitly names FM9 Turbo compatibility for main firmware12.0, July7,2026. Separate USB firmware1.04 and November2026 driver are not main DSP firmware; installed version untested. [firmware 1](https://www.fractalaudio.com/fm9-downloads/) |
| Firmware / release date | 2026-07-07 (day precision) |
| Firmware / release-to-update duration | 3.85–3.93 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo is documented polyphonic, ±24 semitones. Dedicated Pitch includes detune, chromatic/intelligent/custom harmony, whammy and octave modes with mode-specific tracking. Current family guide permits one Pitch block on FM9; polyphony is not claimed for every subtype. [pitch 1](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) [pitch 2](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 512 writable presets, eight scenes per preset and up to four block channels; settings/subtypes recalled through channels/scenes. Own firmware3.x manual explicitly covers Original and Turbo. Hardware recall untested. |
| Pitch / DSP resources | One Pitch instance shares finite resources; no verified Virtual Capo CPU percentage located. Own firmware3.x manual recommends about80% on its meter and describes excess-load muting/block-insertion safeguards. Amp, Delay and Reverb run on dedicated cores and barely affect that meter, so it is not total device utilization. Turbo over10% DSP increase over original is hardware capacity, not pitch cost. |
| Pitch / qualifications | No tracking, latency, CPU or installation measurements. Family-manual resource policy is revision-qualified, not certified behavior on firmware12.0. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fractal Audio product timeline](https://www.fractalaudio.com/about/) — August2022 FM9 Turbo announcement and over10% DSP increase versus original; announcement month used as release proxy. (Manufacturer timeline read).
- [FM9 downloads](https://www.fractalaudio.com/fm9-downloads/) — Firmware12.0 July7,2026 explicitly names FM9 Turbo compatibility; separate USB firmware and driver. (Manufacturer current page read).
- [FM9 Owner’s Manual, firmware3.x, August2022](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) — Own Original/Turbo manual: 512 presets, scenes/channels and CPU policy; some effects use dedicated cores. (Manufacturer original PDF text read, pp2,39,48).
- [Fractal Audio Blocks Guide, November2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — FM9 one Pitch block; Virtual Capo explicitly polyphonic ±24 semitones. (Manufacturer original PDF text read previously in this research session, pp3,76–86).

<!-- firmware-pitch:Fractal Audio::FM9 Turbo ends -->

<!-- model-images:Fractal Audio::FM9 Turbo begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**FM9 Turbo — powered-on angled top view**

[![FM9 Turbo — powered-on angled top view](images/fractal-audio-fm9-turbo-top-41d3e4430d09.jpg)](images/fractal-audio-fm9-turbo-top-41d3e4430d09.jpg)

[Image source](https://stillkickinmusic.com/products/fractal-audio-fm9-turbo-amp-modeler-fx-processor-new-in-box-54077). Seller identifies this exact unit as the earlier Turbo shipped October2022. Illuminated main/mini displays and footswitch rings are visible, with the smaller pre-MKII displays. Angled view; hang tag and protective film obscure part of the panel. A clear straight top-down replacement remains pending. Turbo identity relies on seller provenance rather than a visible Turbo panel marking.

**FM9 Turbo — rear connections**

[![FM9 Turbo — rear connections](images/fractal-audio-fm9-turbo-rear-2c0be9de11ee.jpg)](images/fractal-audio-fm9-turbo-rear-2c0be9de11ee.jpg)

[Image source](https://stillkickinmusic.com/products/fractal-audio-fm9-turbo-amp-modeler-fx-processor-new-in-box-54077). Rear photograph of the same seller-identified October2022 Turbo unit. Angled view shows IN1–3, OUT1–3, phones, three pedal jacks, FASLINK II, S/PDIF, USB-B, MIDI and AC inlet/switch. Left-side labels are foreshortened; no fine electrical ratings inferred. Rear panel says FM9, so Turbo identity depends on the listing provenance; not evidence for MKII.

</details>
<!-- model-images:Fractal Audio::FM9 Turbo ends -->


Admitted **2026-11-01** as an **active partial guitar/bass model**, not fully verified. This is the August2022 Turbo, distinct from original FM9 and February2024 MKII Turbo. [Manufacturer timeline](https://www.fractalaudio.com/about/) and [family comparison](https://www.fractalaudio.com/family/) specify **10+% more DSP than original**, not a measured latency or guaranteed effect-count increase. The [3.x August2022 manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) explicitly covers **Original and TURBO**; its shared facts below are not inferred from a sibling or current MKII advertising. No ownership assertion.

<!-- comparison evidence begins -->

| Field | Evidence / qualification |
|---|---|
| Controls / visual corroboration | **2026-11-06:** Original/Turbo August2022 manual drawings, printed19/21/24, visually checked: **9 rotaries /9 footswitches /12 separate buttons; nine footswitch LCDs plus separate main display**. Rear drawing depicts USB Type-B; connector shape does not establish USB power. [Panel and USB diagram audit](#fm9-turbo--visual-panel-census-and-usb-channel-diagram). |
| Instrument scope | Shared Original/Turbo manual p21 explicitly supports normal guitar/bass at Input1 and instruments at Inputs2/3. Vocal classification unknown. [Manufacturer manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Built-in / external / toe expression | No built-in treadle in complete panel inventory. Three shared TRS pedal/switch jacks; linear10–100kΩ. Tip supply, ring return, sleeve ground. External toe setup and actual M-VAVE wiring unverified. [Shared manual pp10,21–22,128](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Expression / global volume | PEDAL1/2/3 globally assignable to Input1/2/3 or Output1/2/3 Volume without preset blocks. Input changes drive; output scales tails. Endpoints, recall and bypass/phones/USB/recorded-loop coverage unknown. Calibration is separate. [Own-applicable p11 procedure](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Knobs / footswitches / buttons | **9 rotary /9 footswitches /12 buttons**. Six knob-push functions included, not extra buttons. Power/ground-lift switches separate. Text inventory; no visual census. [Manual pp19–22,128](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Display | **Nine individual mini LCDs**, one per footswitch; separate **800×480 color main LCD**. Mini size/resolution/color/touch and main diagonal/touch unknown. MKII enlarged strips and regional50×17.5mm figures not transferred. [Turbo-covered manual pp1–2,128](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Display / exact Turbo regional dimensions | [Okada’s MKII comparison](https://www.okada-web.com/fractal-audio-systems/fm9-mark-ii-turbo),checked2026-11-03,explicitly names the predecessor **FM9 Turbo**: miniLCDs **36.0×12.5mm (1.4×0.5in)**,displayable letter height **4.6mm**. MKII changes to50×17.5mm and9.2mm letters. These are two-axis/letter dimensions,not diagonals orpixel counts. This narrows the earlier size unknown regionally,not direct manufacturer measurement;no transfer tooriginal non-Turbo FM9. Color,touch,resolution andmain-screen diagonal remain unknown. |
| Dimensions / weight | **513W×237D×89H mm;5.44kg**, from51.3W×23.7D×8.9Hcm. Printed20.2W×9.3D×3.5Hinches independently rounded. Exceeds preferred200W×140D. [Manual p128](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf);[Turbo-named manufacturer family table](https://www.fractalaudio.com/family/). |
| Processing / concurrency | **14×6 grid**,DSP-limited; Turbo10+% DSP advantage, not additional guaranteed block instances. Historical meter recommendation about80%; dedicated Amp/Delay/Reverb cores barely reflected. [Manual pp39,48](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Categories / choices | June2023 exactFM9 column has37 available classes,84 summed allowances including routing/control; not84 simultaneous effects. Shared TYPES column and290+/309+ amp conflict preserved; current exact Turbo choice census unknown. [Retained dated table](#fm9--historical-block-inventory);[manufacturer guide](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). |
| Categories / Pitch reference | [November16-type census and note restrictions](#fm9-turbo--november-pitch-census-and-note-handling). One FM9 Pitch block,CPU permitting;not an installed-library certification. |
| Categories / Chorus and Flanger reference | [27 Chorus/31 Flanger named choices](#fm9-turbo--named-chorus-and-flanger-reference),two FM9 instances each,CPU permitting. Cross-category repeats and internal voices do not add independent algorithms orblocks. |
| Categories / Filter,Phaser andWah reference | [20/19/9 named choices](#fm9-turbo--named-filter-phaser-and-wah-reference),respectively;FM9 instance limits4/2/2,CPU permitting. Filtering is distinct from Synth tracking. |
| Categories / Delay andCompressor reference | [29 Delay/19 Compressor choices](#fm9-turbo--named-delay-and-compressor-reference),two FM9 instances each,CPU permitting. Hold/Stack capture repeats;they do not add persistent looper storage. |
| Categories / Tremolo,Enhancer andGate reference | [7/3/4 named choices](#fm9-turbo--named-tremolo-enhancer-and-gate-reference),respectively;FM9 block limits2/2/4,CPU permitting. Gate Hold is not audio freeze. |
| Categories / Ten-Tap andVolume-Pan reference | [Two Ten-Tap types;two described Volume/Pan modes](#fm9-turbo--ten-tap-patterns-and-volume-block-scope). FM9 permits2/4 blocks respectively,CPU permitting. Auto-Swell does not establish global pedal assignment. |
| Categories / Multi-Delay reference | [39 named choices](#fm9-turbo--named-multi-delay-types-and-internal-processing):six core algorithms plus33 variants;two FM9 blocks,CPU permitting. Internal processing is not extra block capacity. |
| Categories / Plex reference | [45 named choices](#fm9-turbo--named-plex-types-and-held-tail-boundaries):five core algorithms plus40 variants;one FM9 block,CPU permitting. Held tails do not establish persistent loop storage. |
| Categories / Megatap andMixer reference | [Tap-texture andgrid-row boundaries](#fm9-turbo--megatap-texture-and-mixer-row-boundaries);two Megatap/four Mixer blocks,CPU permitting. Advertised22 Megatap types remain unnamed here. |
| Categories / Formant,Ring Mod andRotary reference | [Vowel,modulation andspeaker distinctions](#fm9-turbo--formant-ring-mod-and-rotary-distinctions);FM9 block limits2/1/2,CPU permitting. Ring Mod note polyphony remains unverified. |
| Categories / Reverb andGraphic EQ reference | [Nine Reverb families;GEQ count discrepancy](#fm9-turbo--reverb-families-and-graphic-eq-count-conflict). Advertised79/18 types are not completed named censuses;FM9 block limits2/4,CPU permitting. |
| Categories / Resonator andParametric EQ reference | [Comb-filter modes andband-specific EQ](#fm9-turbo--resonator-modes-and-parametric-eq-bands);FM9 block limits2/4,CPU permitting. Resonator chords do not establish chord tracking. |
| Categories / Drive reference | [87-choice reconciliation andshared names](#fm9-turbo--drive-census-and-lo-fi-processing);three FM9 blocks,CPU permitting. Lo-fi controls are distinct from synthesis;Shimmer Drive is a boost. |
| Categories / Crossover,Multiband andMultiplexer reference | [Frequency splitting,dynamics andsource selection](#fm9-turbo--crossover-multiband-and-multiplexer-scope);two FM9 instances each,CPU permitting. Generic source menus do not add physical inputs. |
| Categories / November Synth reference | [Four Track modes including QUANTIZE](#fm9-turbo--november-synth-quantize-and-monophonic-scope);one FM9 Synth block,CPU permitting. Three oscillators remain monophonic;introduction firmware unverified. |
| Categories / internal Send-Return andScene MIDI | [Two internal pairs;one Scene MIDI block](#fm9-turbo--internal-send-return-and-scene-midi-boundaries). Utilities do not add physical loops orindependent audio effects. |
| Categories / November full block table | [37 available classes,84 summed allowances](#fm9-turbo--november-block-class-and-instance-reconciliation),including I/O/utilities;not simultaneous effect capacity orcompleted named-type coverage. |
| Preset memory | **512 editable locations**,including overwritable factory entries; **eight scenes each**. [Manufacturer FM9-family default:384](#fm9-turbo--family-factory-default-and-backup-scope);exact pre-MKII Turbo shipping allocation andcurrent unit contents remain unverified. Not extra protected locations. [Shared manual p39](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Synth / acoustic | **Three-voice monophonic tracking synth**; [manual/envelope/pitch tracking modes](#fm9-turbo--synth-tracking-versus-manual-generation) are distinct. Voice count is not note polyphony. Acoustic input documented separately; electric-to-acoustic simulation remains unknown. [Own-applicable manual p44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Audio I/O | Mono unbalanced¼-inch Input1; stereo balanced¼-inch Input2/3 pairs. Out1:balanced stereo XLR and same-signal¼-inch Humbuster pair;Out2:balanced stereo XLR;Out3:stereo¼-inch Humbuster. Dedicated¼-inch stereo phones monitorOut1. [Manual p21](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Control / digital I/O | Three pedal/switch inputs; FASLINKII forFC controllers,notMFC-101; RCA S/PDIF in/out,fixed48kHz withinternal/external clock; MIDI In/Out-Thru; USB; grounded AC inlet/switch. USB subtype andphantom tolerance unknown. [Manual pp21–22](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Routing / copy and USB boundaries | [Own Turbo-covered3.x manual pp95–96](#fm9-turbo--output-copy-and-usb-playback-boundaries): Out2 copies Out1 onlywithout Out2block,excluding USB;Out3 copies Input1 onlywithout Out3block. USB playback levels are separate. EXP attenuation ofthese routes unverified. |
| I/O / Output3 converter optimization and polarity | [Own August2022,3.x Original/Turbo manual,printedp95](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf),checked **2026-11-04**: **Output3 Boost/Pad=0,6,12 or18dB** pairs a pre-converter boost with a corresponding output cut,optimizing noise performance **without changing net level**. Boosting reduces converter headroom;this is not an18dB master-volume boost,EXP range orall-preset pedal assignment. Output1/2/3 Phase separately selects **NORMAL/INVERT**,a polarity reversal rather than a timed alignment delay. Exact pre-MKII Turbo applicability is explicit on the cover;current firmware12 behavior andactual noise/headroom untested. |
| Expression / discrete volume commands | **Output1/2 Volume Increment/Decrement are not continuous pedal volume**: each trigger changes the loaded preset’s MAIN by1dB and saves it, including other unsaved parameter/bypass edits. The manual specifies momentary MIDI CC127/0 and warns against expression pedals because one sweep can change level by±20dB. [Turbo-covered3.x manual p100](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf),checked2026-11-04. |
| USB / explicit source selectors | Same manual pp94,116 explicitly defines host recording channels7/8 as selectable **Input2 orInput3**, while the grid **IN USB block always receives USB7/8** from the host. Analog Input1/2/3 blocks can instead use the shared digital source USB5/6 orS/PDIF. These directions are distinct; the remaining diagram associations and global EXP coverage are not inferred. |
| USB audio / MIDI | **8×8 audio plus DAW-visible MIDI-over-USB**. Text confirms processedrecord1/2,DIrecord5 andUSB5/6 reamping; remaining channel map notinferred fromflattened diagram. Windows driver required;Mac none perhistorical manual. Global-volume coverage unknown. [Manual pp23–26](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Power | **90–264VAC,47–63Hz,<40W**. CR2032 is backup,not operating-battery proof. Battery/USB operation unknown;DC polarity/adapter-current fields notapplicable toAC specification. [Manual p128](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| IR / NAM / capture | **1,024 userIR slots**; FM9-Edit explicitly imports.wav/.ir alongside.syx transfers. NativeNAM,convertedNAM andproprietary capture-import workflows unverified. [Turbo-covered p108](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Editor / platforms | FM9-Edit **1.03.22,August25,2026**:macOS10.13+,Intel/M1;Windows10+64-bit. Windows7 unsupported; separate32-bit link not a support guarantee. Later architectures/mobile editing unknown. Presets/scenes/blocks/library/footswitch editing separate fromdrivers/updater. [Current manufacturer listing](https://www.fractalaudio.com/fm9-edit/). |
| Firmware / drivers | **12.0,July7,2026**,explicit Original/Turbo compatibility. [November4,2026 Windows driver6.20](#fm9-turbo--november-driver-and-software-version-scope),forWindows10+x86/x64/ARM;legacy7/8 uses5.12. Earlier June driver6.16 listing is retained below as history. Driver support noteditor support. Installed versions untested. [Manufacturer listing](https://www.fractalaudio.com/fm9-downloads/). |
| Looper / drums / live | Dated stereo looper,max120s;Undo while stopped erases all;Playback Undo removes/restores last layer. Record2ndPress Overdub/Play/Stop,tempo quantization. Retention/current revision/global-volume coverage unknown. Drums unknown. **Configurable onboard preset−1/+1 supported**;factory pair andcurrentfirmware untested. [Turbo-applicable navigation](#fm9-turbo--configurable-onboard-preset-navigation);default banks step five presets. [June2023 guide pp50–51](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);[manual p9](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). |
| Used IDR | No exact pre-MKII Turbo condition-confirmed Shopee offer established by2026-11-01 search. |
| New IDR | No exact pre-MKII Turbo condition-confirmed Shopee offer established. Search returned MKII Turbo hardware;its ask is not transferred. Original/MKI title withconflictingFM3slug remains revision-unresolved,not a Turbo quote. [Existing full offer qualification](#fm9-original--partial-lcd-discovery). Unknown is not unavailable. |

### FM9 Turbo — onboard mini-LCD adjustments and FC boundary

Checked **2026-11-05**, [manufacturer Original/TURBO manual,August2022,firmware3.x,printed90,101](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Explicit Turbo cover applicability; current firmware12 equivalence and device behavior untested.

| Required field | Evidence and limits |
|---|---|
| Display / onboard mini-LCD adjustments | Mini-Display Contrast adjusts onboard strips; Mini-Display + Ring Brightness jointly sets their master brightness and LED rings. Invert Mini Displays ON gives light text on dark background. Numeric mini-LCD ranges,colors,touch andresolution remain unverified. |
| Display / connected-FC boundary | Show Preset Numbers,Show Scene Numbers andMain LCD Display Mode concern a connected FC; they do not establish onboard-strip formats. Ring Intensity Bright25–100%/Dim1–50% is described for FC rings,not an onboard LCD brightness range. |
| Display / main-screen adjustment | Utilities Display separately adjusts built-in LCD contrast/viewing angle. It does not establish strip dimensions orcolor depth. |

### FM9 Turbo — preset-dependent mini-display definitions

Checked **2026-11-05**, [manufacturer August2022 Original/TURBO manual,firmware3.x,printed80,90](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Explicit cover applicability;current firmware12 equivalence untested.

| Required field | Evidence and limits |
|---|---|
| Display / per-preset definitions | Each preset has24 numbered definitions with Tap/Hold functions,LED color,mini-display settings andlayout links. They are virtual definitions,not24 physical screens;pre-MKII Turbo retains nine LCDs. Save the preset to retain edits. |
| Display / placeholders versus overrides | Placeholders request a numbered definition anddo nothing if it is empty. Overrides replace a designated switch’s global-layout function with a preset definition. Either can make the loaded preset’s switch behavior/label differ. |
| Display / override disable scope | Global Per-Preset Overrides can be disabled to prevent presets taking over essential switches. The documented option addresses overrides;it doesnot establish removal ofplaceholders,restoration ofevery custom label orglobal analog-volume coverage. |

### FM9 Turbo — USB playback mapping and digital-output boundaries

Checked **2026-11-05**, [manufacturer August2022 Original/TURBO manual,firmware3.x,printed22–26,94,117,119](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Current firmware12 equivalence untested. Screenshot retrieval returned no inspectable image;the remaining diagram is not visually certified.

| Required field | Evidence and limits |
|---|---|
| USB / playback-pair mapping | USB Output Mapping sends computer playback1/2→Out1 and3/4→Out2,or swaps those output pairs. This is playback routing,not recording-source selection. Existing recording7/8 source andUSB5/6 digital-input qualifications remain separate. |
| I/O / S-PDIF source | Select Output1 grid block,Output2 grid block,unprocessed Input1 instrument jack,or incoming computerUSB7/8 directly. Raw/direct selections do not establish passage through preset effects oranalog EXP attenuation. S/PDIF still requires synchronized48kHz clocking. |
| USB / DI automation boundary | Reamp tutorial records raw DI onhost Input5 andprocessed audio on1/2;it says expression/footswitch actions are not recorded. Do not assume a DI recording preserves performance automation orrecreates it during reamping. |
| USB / MIDI wording conflict | pp22–23 describe DAW-visible MIDI-over-USB remote control; p119 FAQ instead says a third-party MIDI interface is required for DAW control. Preserve this internal contradiction;editor communication alone doesnot resolve supported MIDI directions orcurrent firmware behavior. |

### FM9 Turbo — versioned USB MIDI clock and device visibility

Checked **2026-11-05**. [Manufacturer-authored release-notes PDF on mirror](https://manuals.plus/m/fc4c88f09cdfe1684d4526d72c54e4e86b0de29352a33b47c153a1dc5715d9b1.pdf),41pages,through12.00/July7,2026;title/version/date match the [official Original/Turbo support listing](https://www.fractalaudio.com/fm9-downloads/). Use original PDF pp9,13,15,not the host’s simplified summary. Main firmware,USB firmware anddrivers are separate;installed versions untested.

| Required field | Evidence and limits |
|---|---|
| USB / versioned MIDI clock | **8.01,October11,2024:** Send MIDI Clock selects MIDI,USB,both orOff;default MIDI. Receive selects MIDI,USB orOff;default MIDI. USB clock transmission requires **USB firmware1.03+**. Clock transport doesnot certify arbitrary outgoing PC/CC orDIN-to-USB forwarding. |
| USB / clock-transfer fix | **9.0,April23,2025:** notes fix USB MIDI clock interrupting Fractal-Bot file transfer. This historical fix is not a device test orpermission to install/update anything. |
| USB / manufacturer MIDI-device visibility | [Current manufacturer support](https://support.fractalaudio.com/en-US/mac-os-audio-midi-setup-utility-286553),relative update label9months,explicitly expects FM9 in macOS Audio Devices **and MIDI Studio**. This corroborates MIDI-device enumeration,not every message direction. The older3.x FAQ contradiction remains qualified rather than silently deleted. |

<!-- comparison evidence ends -->

No files,software,firmware,IRs ordependencies downloaded; no device operation. Partial admission does not certify current installed behavior, stock, ownership or complete market coverage. Older source tables, prices and revision qualifications remain unchanged.

### FM9 Turbo — configurable onboard preset navigation

Checked **2026-11-01**. The [3.x August2022 manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) explicitly covers Original andTurbo anddirects readers on printedp18 to the shared Footswitch Functions Guide. That [manufacturer guide,v1.3,April2022,pp2,5–6](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Footswitch-Functions-Guide.pdf) covers FM9 onboard assignments:Preset Inc/Dec provides−1/+1,wrap andlower/upper limits. This applicability chain establishes configurable sequential navigation forpre-MKII Turbo without borrowing MKII hardware specifications.

Assign through EZ orEdit Layout/Switch. Mini labels offer current/destination names,numbers,custom text orstep action. Neither guide proves a dedicated untouched factory down/up pair orcurrentfirmware12 behavior. Physical LCD count remains nine;global expression coverage andpreset mapping behavior remain separately qualified. No download ordevice operation.

### FM9 Turbo — output-copy and USB-playback boundaries

Checked **2026-11-03**, [manufacturer August2022,firmware3.x manual,printedpp95–96](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf). Its cover explicitly includes **Original and TURBO**;this entry concerns pre-MKII Turbo,not inferred current MKII behavior.

**Output2 Copy Output1** retains separate front-panel level control,works only without anOutput2 block in the preset,and **excludes USB audio**. **Output3 Copy Input1** similarly requires noOutput3 block andcan provide ananalog DI feed. Neither copy setting proves that a global Output-block volume controller attenuates the copied signal.

USB playback bypasses **Output Mode** stereo/mono processing,while **Output1/2 Level −10dBV/+4dBu** affects USB level. Separate USB1/2,3/4,5/6,7/8 playback trims span **−40 to+20dB**;these are USB-mixer trims,not pedal endpoints. Global analog expression coverage ofcopied outputs,direct USB,phones,tails andrecordedloops remains unverified. No software downloaded,setting changed orhardware tested.

### FM9 Turbo — family factory default and backup scope

Checked **2026-11-04** against the [manufacturer factory-preset support article](https://support.fractalaudio.com/en-US/installing-factory-presets-1410465). Its **FM9-family default is384 editable presets,000–383**,with optional display offset; it does not distinguish pre-MKII Turbo shipping contents. This qualifies the earlier wholly unknown fill count without certifying a particular unit or adding protected memory to512 locations.

Full factory-set installation overwrites **A,B,C**;the user’s complete four-bank preset backup andseparate system/cab backups are different operations. Newer preset sets need corresponding ornewer firmware;forward compatibility can still need adjustment. No package inspection,download ordevice operation;the [earlier MKII family finding](#fm9-mkii-turbo--manufacturer-family-factory-filling) retains the same source limitation.

### FM9 Turbo — synth tracking versus manual generation

Checked **2026-11-04** against the [manufacturer Blocks Guide’s indexed Synth section,printedp91](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The full endpoint timed out;the returned section exposes no revision date,so it is not labeled November2026 orcurrent firmware. The [August2022 Original/Turbo owner manual,pp17,44](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) explicitly directs FM9 owners to this companion guide andidentifies its monophonic Synth block.

- **Track OFF:** oscillator frequency andlevel are set manually. **ENV ONLY:** input envelope controls level whilefrequency remains manual. **PITCH+ENV:** input pitch andenvelope control frequency andlevel. These are three tracking modes,not three input-note polyphony settings.
- Each ofthe three voices has its own oscillator/filter. Named waveforms are **Sine,Triangle,Square,Sawtooth,Random,White Noise,Pink Noise**,plusOff;these are choices,not seven simultaneous engines. Tune offers±50cents.
- Existing own-manual pitch-family evidence includes detune,harmony,whammy andvirtual capo;that list doesnot establish all current algorithm names,note handling ormeasured tracking quality. Acoustic input is not verified electric-to-acoustic simulation.

No newer QUANTIZE mode is transferred fromthe separately documented MKII record. Current firmware12 equivalence,algorithm census,exact Shopee hardware andglobal-volume route coverage remain unresolved. No local download ordevice operation.

### FM9 Turbo — November driver and software version scope

Checked **2026-11-05**, [manufacturer FM9 downloads](https://www.fractalaudio.com/fm9-downloads/), explicitly naming **FM9 Turbo**, separately from Original. The **November 4, 2026 Windows USB driver6.20** supports **Windows10+ x86/x64/ARM** for USB audio and MIDI-over-USB. Earlier **June10,2026 driver6.16** is retained as historical evidence; legacy Windows7/8 points to5.12. The version change alone establishes no specific fix, lower latency or changed audio-channel routing. No driver release notes or installer inspected.

The separate **USB firmware1.04,June2,2023** addresses an internal hardware revision and is not required over1.03 according to the listing. It is distinct from main firmware12.0 and from the Windows driver. [FM9-Edit](https://www.fractalaudio.com/fm9-edit/) remains **1.03.22,August25,2026**: macOS10.13+Intel/M1; main Windows10+64-bit build plus separately linked32-bit build with unresolved runtime scope. ARM driver support does not certify a native ARM editor. No downloads, installation or device operation.

### FM9 Turbo — November Pitch census and note handling

Checked **2026-11-05** in [November2026 Blocks Guide,printed3,76–77,83](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The [August2022 owner manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf) explicitly covers Original/Turbo and directs users to this companion reference. This is FM9-scoped evidence,not a MKII hardware transfer or proof of firmware12 equivalence.

**16 reference types:** Dual Detune;Dual Detune Delay;Quad Detune;Dual Chromatic;Quad Chromatic;Quad Chromatic Delay;Dual Diatonic;Quad Diatonic;Quad Diatonic Delay;Custom Shifter;Arpeggiator;Classic Whammy;Advanced Whammy;Octave Divider;Crystal Echoes;Virtual Capo.

Chromatic modes optimize for NOTES/CHORDS;Diatonic is monophonic. **Octave Divider requires single notes** for intended behavior. Virtual Capo is polyphonic. Stereo channels/generated voices do not establish input-note polyphony. FM9 allows one Pitch block,CPU permitting. Introduction versions,installed content andtracking performance remain unverified;VP4-specific additions are excluded. No local download ordevice operation.


### FM9 Turbo — named Chorus and Flanger reference

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,25,48](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf). The Original/Turbo manual’s companion-guide applicability remains as qualified above.

| Reference category | Named choices |
|---|---|
| Chorus —27 | Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Japan CE-2; Warm Stereo; 80’S Style; Triangle Chorus; 8-Voice Stereo; Tape Chorus; Dimension 1; Dimension 2; Dimension 3; 4-Voice Analog; 8-Voice Analog; Stereo Tri-Chorus; Dual Chorus; Tape Flanger; Japan CE-1 Chorus; Japan CE-1 Vibrato; Japan CH-1; MX234; Small Copy; Japan CE-2 Bass; Vibrato; Rockguy; MX134 Stereo |
| Flanger —31 | Analog Mono; Analog Stereo; BBF-2; Binary Flange; Cancel Flange; Count of Flanging; Cuda Flange; D/AD 185; Deluxe Mystery; Digital Mono; Digital Stereo; Electric Mystery; FAS Flanger; Harmonoflange; Hemisflange; Lofty Flange; Manual Thru-Zero Flanger; Melodic Flange; MXF-117; Pop Flanger; Scion Stereo Flange; Spirit Flange; Starship Flanger; Step Flanger; Stereo Jet; Thru-Zero; Trippy Flanger; Tubular; Vowel Flanger; Zero Flanger; 80’s Rack Flanger |

Dimension1/2/3 count separately. Each category permits **two FM9 blocks**,CPU permitting;these58 menu choices are not58 simultaneous effects orunique DSP algorithms. Names,voices andstereo formats do not establish synth tracking. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — named Filter, Phaser and Wah reference

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,45–46,73,110](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo companion-reference applicability as qualified above.

| Category | Named reference choices |
|---|---|
| Filter —20 | All-Pass; Auto-Wah; Band-Pass; Envelope Filter; Feedback Comb; Feedforward Comb; High-Pass; High-Shelf; High-Shelf 2; Ladder Filter; Low-Pass; Low-Shelf; Low-Shelf 2; Notch; Null; Peaking; Peaking 2; Tilt EQ; Touch-Ladder; Touch-Wah |
| Phaser —19 | Digital Mono; Digital Stereo; Script 45; Script 90; Block 90; Classic Vibe; Stereo 8-Stage; Barber Pole; Stripe 90; Naughty Rock; FAS Vibe; Treadle Phaser; Virtuoso Phaser; Borg Phaser; Ultra-Super-Mega Phaser; Mutated Twin-Phaser; Modern Vibe; Hoodoo Vibe; RT Vibe |
| Wah —9 | FAS Wah; Clyde; Cry Babe; VX846; Color-Tone; Funk Wah; Mortal; VX845; Paragon |

FM9 permits **four Filter,two Phaser,two Wah blocks**,CPU permitting. Envelope/Touch types follow playing;Auto-Wah uses an LFO. Ladder resonance can self-oscillate;this doesnot establish tracked synthesis. Null retains gain/pan functions without frequency-response shaping. Counts describe reference choices,not concurrent algorithms orinstalled firmware. Introduction versions andmeasured behavior remain unverified. No local download ordevice operation.


### FM9 Turbo — named Delay and Compressor reference

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,27–29,31–32](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

| Reference category | Named choices |
|---|---|
| Delay —29 | Digital Mono; Digital Stereo; Analog Mono; Analog Stereo; Mono Tape; Stereo Tape; Ping-Pong; Dual Delay; Reverse Delay; Sweep Delay; Ducking Delay; Vintage Digital; 2290 w/ Modulation; Ambient Stereo; Deluxe Mind Guy; Mono BBD; Stereo BBD; Lo-Fi Tape; Stereo Mind Guy; Diffused Delay; Graphite Copy Delay; Worn Tape; Zephyr; DM-Two Delay; Stereo Trem Delay; Wandering Delays; Pan Delay; Dual Head Tape; Surround Delay |
| Compressor —19 | Modern VCA Compressor; Classic VCA Compressor; VCA FF Sustainer; VCA Bus Compressor; VCA FB Sustainer; Analog Compressor; Analog Sustainer; Compander; Dynami-Comp Classic; Dynami-Comp Modern; Dynami-Comp Soft; Dynamics Processor; JFET Studio Compressor; JFET Pedal Compressor; Optical Compressor; Econo-Dyno-Comp; Vari-Mu Tube Compressor; Rockguy Compressor; Citrus Juicer |

FM9 permits **two ofeach block**,CPU permitting. Delay maximum16s;Hold closes input,Stack accepts more audio. Their100% feedback retains repeats,not persistent looper memory. Compressor look-ahead0–2ms adds wet/dry latency;parameters vary bytype. The prose’s abbreviated Econo- reference isnot counted again beyond Econo-Dyno-Comp. Reference inventories do not certify installed firmware,introduction versions ormeasured performance. No local download ordevice operation.


### FM9 Turbo — named Tremolo, Enhancer and Gate reference

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,44,52,106–107](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo companion-reference applicability as qualified above.

| Category | Named reference choices |
|---|---|
| Tremolo/Panner —7 | Tremolo; Bias Trem; Harmonic Trem; Optical Trem 1; Optical Trem 2; Neon Trem; Panner |
| Enhancer —3 | Modern Enhancer; Classic Enhancer; Stereoizer |
| Gate/Expander —4 | Classic Expander; Classic Gate; Modern Expander; Modern Gate |

FM9 block limits are **2/2/4**,CPU permitting. Tremolo Trigger Threshold restarts modulation;it does not track pitch. Classic Enhancer can cancel frequencies when summed to mono. Modern Gate permits swells;Gate Hold sustains the open gate,not captured audio. Detector filters do not EQ the output. Reference choices do not certify installed firmware,introduction versions ormeasured performance. No local download ordevice operation.


### FM9 Turbo — Ten-Tap patterns and Volume block scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,103–104,109](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo companion-reference applicability as qualified above.

**Ten-Tap Delay / Rhythm Tap Delay:** two types;two FM9 blocks,CPU permitting. Ten-Tap sets1–10 echoes with Decay andindividual levels. Rhythm Tap accepts millisecond,quantized orlearned timing;its Feedback repeats the pattern. Internal taps are not extra blocks orphrase-loop storage.

**Volume/Pan:** four FM9 blocks,CPU permitting;simple volume control versus **Auto-Swell**,with the exact simple-mode menu label unverified. Pedal operation requires a Volume modifier. Auto-Swell shapes note attack,not synth tracking. Bypass can pass ormute input;Output Level is independent ofVolume. These block-local controls do not establish global pedal endpoints,recall orroute coverage. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — named Multi-Delay types and internal processing

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,62–68](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Six core algorithms:** Quad-Tap Delay; Quad Parallel Delay; Quad Series Delay; Quad Diffusor; Quad Tape Delay; Quad Tap Band Delay.

**33 variants:** 1210; A.H. Clean Long; A.H. Clean Short; A.H. Lead Long; A.H. Lead Short; A.H. Swell Long; A.H. Swell Short; Aerosol; Ambient Quad Tape; Ambient Tape Delay; Aurora Delay; Camera Obscura; Centaurus X-3; Circular Delays; Comb Filter Delay; Dub Echo; Filtered Mod Band Delay; Kilimanjaro; L-C-R-C; Matterhorn; MD Chorus; Mono Diffuser; PCM Circular; PCM Pan; Pealing Bells; Quad Chorus; Rhythmic Bands; Shadows Taps; Space Tape; Stereo Shadows; Strange Things; Swing Ping; Ya-Ya Delay.

**39 reference choices;two FM9 blocks**,CPU permitting. Quad Parallel/Series include comb filtering andring modulation;Quad Tape lacks the separate chorus subsection. Internal taps are not extra blocks orinput-note polyphony. VP4-only additions are excluded. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — named Plex types and held-tail boundaries

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,87–90](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Five core algorithms:** Plex Delay; Plex Detune; Plex Shift; Plex Verb; Shimmer Verb.

**40 variants:** Ambient Depths; Bronze Harps; Cacophonizer; Celestial Shimmer; Critters; Dancing Detune; Delay Swell; Demi-Semi Delay; Detuned Space; Detuned Space 2; Discrete Echoes; Dissolving 16ths; Echo Hall; Econo Shimmer; Econo Shimmer 2; Ganymede; Gnome Shifter; Gold Harps; Golden Delay; Golden Detune; Golden Shimmer; Granular Echoes; Gritty Shimmer; Helium Shimmer; Intrigue; Lunar Detuner; Melting Delays; Mod Wash; Occult Verb 1; Occult Verb 2; Ping-Pong Reverse; Plex Tape Echoes; Reverse Oct 4; Reverse Oct 8; Reverse Plex; Sample/Hold Delay; Scintillation; Sirocco; Subtone Shimmer; The Cytherians.

**45 reference choices;one FM9 block**,CPU permitting. More delay lines increase CPU. HOLD closes input;STACK accepts further audio while sustaining the tail. Detune±50cents;Shift±24semitones. Internal voices andheld tails do not establish synth-input polyphony orpersistent loop storage. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — Megatap texture and Mixer row boundaries

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,57–59](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Megatap:** two FM9 blocks,CPU permitting;4s line,up to64 taps. Time Shape choices: **EXP/LOG,SIGMOID,COSINE,SINE**. Feedback Tap controls where a pattern feeds back;near-zero Stereo Spread can cancel taps. The input envelope shapes effect feed,not global pedal volume. The advertised22 types are not a completed named census. Taps do not establish synth polyphony orpersistent loop storage.

**Mixer:** four FM9 blocks,CPU permitting;six stereo inputs tied to preceding grid rows,including empty rows. Each row has gain,balance andup to64samples alignment delay;output may sum to mono. Mixer cannot be bypassed. These are routing controls,not extra physical inputs. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — Formant, Ring Mod and Rotary distinctions

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,51,97–98](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Formant:** one reference type,two FM9 blocks. Ten vowel choices: **AAA,EEE,III,OHH,OOO,EHH,AHH,AWW,UHH,ERR**. Start/Middle/End morphing is filtering,not synthesized vocal performance;stereo channels do not establish note polyphony.

**Ring Mod:** one FM9 block;**CLASSIC,SSB UPPER,SSB LOWER**. Optional pitch tracking has GUITAR/BASS ranges;input-note polyphony remains unverified. Carrier2–2,000Hz with0.25–4× multiplier is modulation,not proof ofa polyphonic synth engine.

**Rotary:** two FM9 blocks;drum/rotor speed andacceleration controls. Rate0 parks rotation;zero Mic Spacing models one mono microphone. Speaker simulation is distinct fromgenerated organ tones. All instance limits are CPU-dependent. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — Reverb families and Graphic EQ count conflict

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,53,93–96](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Reverb:** two FM9 blocks,CPU permitting. Nine naming families: **Chamber,Cloud,Echo,Hall,Huge,Plate,Room,SFX,Spring**;not a79-name census. Pre-Delay Mix100% permits echoes without reverb. HOLD closes input;STACK accepts more audio while sustaining tails. Plate lacks early-reflection controls andPitch Position;Spring lacks modulation/pitch controls. These controls do not establish persistent loop storage ortracking-synth polyphony.

**Graphic EQ:** four FM9 blocks,CPU permitting. Detailed prose describes **16 variants versus18 advertised**:10/8/7/5-band×Constant/VariableQ=8;passive5-band Mark/5/4/3-band=4;3-band Console,4-Band JMPre-1,7 Band Pedal,7 Band Bass Pedal=4. Two types remain unidentified. Bands permit±12dB;outer bands shelf. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — Resonator modes and Parametric EQ bands

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,71,92](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Resonator:** two FM9 blocks,CPU permitting;four parallel resonant comb filters each. MANUAL sets100–10,000Hz;CHORDAL uses nine chord qualities with50–5,000Hz root. MONO sums input toall four;STEREO sends left to1/2,right to3/4. Generated chords do not establish input-note tracking polyphony.

**Parametric EQ:** four FM9 blocks,CPU permitting;five bands. Outer bands allow Shelving,Shelving2,Peaking,Peaking2,Blocking;bands2/4 omit Blocking;band3 permits only Peaking/Peaking2. Frequency ranges:band1=20–2,000Hz,bands2–4=100–10,000Hz,band5=200–20,000Hz. Q0.1–10,gain±20dB;outer Blocking replaces gain with6–36dB/octave slope. These are band controls,not separate effect algorithms. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — Drive census and lo-fi processing

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,39–42](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

The shared reference reconciles **87 choices:21+42+24**,expanding Timothy Up/Down/Mid into three selections. The [existing full named transcription](#fm9-mkii-turbo--named-drive-inventory-source-details) matches these pages;only shared effect names are reused,not MKII hardware specifications. **FM9 permits three Drive blocks**,CPU permitting. This is not installed-menu verification.

Bit Crusher,Bit Reduce andSample Rate provide lo-fi processing. Bit Reduce subtracts from24-bit resolution;20 yields4-bit effect processing. Sample Rate introduces aliasing;neither control describes hardware converters ortracking synthesis. **Shimmer Drive is a boost**,not shimmer reverb. NoAmp Bass Pre removes NoAmp Bass DI’s modeled speaker emulation;neither name adds a physical DI connector. Introduction firmware andinstalled equivalence remain unverified. No local download ordevice operation.


### FM9 Turbo — Crossover, Multiband and Multiplexer scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,30,60–61](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

FM9 permits **two instances each**,CPU permitting. **Crossover** uses fourth-order Linkwitz-Riley filters for stereo low/high splitting;40–800Hz or400–8,000Hz with×10. Cascading two enables three-way splitting. Band level/pan controls are internal routing,not new ports.

**Multiband Compressor** splits low/mid/high with independent compression;crossovers50–5,000Hz and100–10,000Hz,12/24dB-octave slopes. Bands recombine;they are not three independent effect slots.

**Multiplexer** selects one source at a time rather than mixing sources. Input modes:STEREO,LEFT,RIGHT,SUM L+R. It has Level/Balance but no bypass. The generic Inputs1–4 listing does not prove anFM9 Input4 connector;exact model menu availability remains unverified. Installed equivalence andintroduction firmware remain unverified. No local download ordevice operation.


### FM9 Turbo — November Synth QUANTIZE and monophonic scope

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,102](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo companion-reference applicability as qualified above. This dated primary section supplements the older undatedp91 evidence;no feature is borrowed from MKII hardware.

Four **Track** modes: **OFF,ENV ONLY,PITCH+ENV,QUANTIZE**. QUANTIZE follows pitch/envelope while snapping pitch to the nearest note. **Tracking Mode GUITAR/BASS** changes tracking range,not note polyphony;BASS reaches approximatelyF#0. The three-oscillator engine remains explicitly **monophonic**,with one FM9 Synth block,CPU permitting. Turning a voice OFF conserves CPU.

The older decision not totransfer QUANTIZE remains historical;this check establishes its presence in the November reference,not its introduction version orinstalled firmware12 behavior. Tracking quality,latency andfull current-library equivalence remain unverified. No local download ordevice operation.


### FM9 Turbo — internal Send-Return and Scene MIDI boundaries

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3,99–101](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo applicability as qualified above.

**Send/Return:** two numbered pairs;Return1 receives Send1,Return2 receives Send2. Both blocks are required. Send behaves as a shunt,with no parameters orbypass. Return has separate Return Level,Output Level,Balance andbypass controls. These internal routes can extend chains orcreate feedback;they add no physical effects-loop jacks orCPU capacity. Feedback can become unstable;the guide directs starting Return Level at0%.

**Scene MIDI:** one FM9 block,manually placed onthe grid;up toeight PC/CC messages per scene via MIDI OUT. It processes no audio,has no channels andcannot be bypassed;individual scenes may transmit nothing. Message slots are not extra scenes oraudio algorithms. Installed equivalence andintroduction firmware remain unverified. No MIDI transmitted,local download ordevice operation.


### FM9 Turbo — November block-class and instance reconciliation

Checked **2026-11-05**, [manufacturer November2026 Blocks Guide,printed3](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf);Original/Turbo companion applicability as qualified above.

The exact **FM9 column has37 available classes and84 summed instance allowances**,including I/O andutilities;not84 simultaneous effects. CPU andgrid limits still apply. Source abbreviations retained for an auditable column transcription:

| Block | FM9 instances |
|---|---|
| AMP | 2 |
| CAB | 2 |
| CHO | 2 |
| CMP | 2 |
| XVR | 2 |
| DLY | 2 |
| DRV | 3 |
| ENH | 2 |
| FIL | 4 |
| FLG | 2 |
| FRM | 2 |
| GTE | 4 |
| GEQ | 4 |
| IN | 4 |
| LPR | 1 |
| MGT | 2 |
| MIX | 4 |
| MTD | 2 |
| MBC | 2 |
| MUX | 2 |
| OUT | 3 |
| PEQ | 4 |
| PHA | 2 |
| PIT | 1 |
| PLX | 1 |
| RES | 2 |
| RTN | 2 |
| REV | 2 |
| RNG | 1 |
| ROT | 2 |
| MIDI | 1 |
| SND | 2 |
| SYN | 1 |
| TTD | 2 |
| TRM | 2 |
| VOL | 4 |
| WAH | 2 |

Dynamic Distortion,IR Player,RTA,Tone Match andVocoder show0 forFM9;NAM Player is identified forAxe-Fx III only. This describes this reference,not a universal claim about allfuture firmware orimport workflows. Reverb79/Megatap22 named censuses andGEQ18-versus16 discrepancy remain unresolved. OlderJune2023 inventory remains historical. Installed equivalence andintroduction versions unverified. No local download ordevice operation.


### FM9 Turbo — visual panel census and USB channel diagram

Checked **2026-11-06** in the [manufacturer Original/TURBO manual](https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf), cover **August2022, firmware3.x**. Static PDF: **138 pages, 7,325,089 bytes**, SHA256 `f8645ba39ba1f60e9d6e250496742241274284247fe0311a8b45f35b8a1a0238`. Read cover and printed19–26; rendered and visually inspected printed19,21,24. This closes selected visual gaps; it is not a complete current-firmware audit or a specification transfer from MKII.

The top drawing corroborates **9 rotaries** (A–E, Value, three output knobs), **9 footswitches** and **12 separate buttons** (Home/Edit/Store/Tempo, four NAV, Enter/Exit, Page−/+). Encoder pushes are counted once. Nine individual footswitch readouts accompany the separate main display. Power and ground-lift switches are separate. The rear drawing depicts **USB Type-B**; it does not certify bus power. Strip dimensions, pixels and touch/color properties retain their existing qualifications.

The complete printed24 diagram was previously only text-checked. Directions below are relative to the computer; these are diagram mappings, not measured driver enumeration:

| USB channels | Recording: processor → computer | Playback: computer → processor |
|---|---|---|
| 1/2 | Processed Output1 | Output1 L/R |
| 3/4 | Processed Output2 | Output2 L/R; mapping can swap with1/2 |
| 5/6 | Input1 dry DI; tutorial explicitly records mono channel5 | Input1 and/or Input2/3 grid input using Digital Input Source and per-input source settings |
| 7/8 | Selected Input2 or Input3, unprocessed stereo source | IN USB block; optional S/PDIF output source |

The diagram does not establish that the two dry-DI channels contain different signals, nor that input-source selections are independent digital buses. Dry recording and direct playback are distinct from grid processing. Global input/output volume remains separately documented; analog attenuation of every USB/raw/phones/recorded-loop/tail route is still unverified. The earlier remaining-diagram caveat is superseded by this visual check, without changing the preserved historical observations. Current firmware12 behavior, hardware tests and exact pre-MKII Shopee condition/stock remain unresolved. Searches again surfaced MKII or revision-conflicted listings; none was adopted as a pre-MKII Turbo quote. No software/firmware installed or device operated.

## VP4

<!-- firmware-pitch:Fractal Audio::VP4 begins -->
### Firmware and pitch audit — Fractal Audio VP4

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-10-15 (manufacturer availability). Manufacturer announcement explicitly lists availability October 15, 2024. Indexed original text checked; full PDF fetch exceeded the browser size limit. [launch 1](https://www.fractalaudio.com/downloads/manuals/VP4/241015-Fractal-Audio-Announces-the-VP4-Virtual-Pedalboard.pdf) |
| Firmware / latest verification | 4.04 — Latest verified. Current exact-model downloads page lists firmware 4.04, September 2, 2026, recommended for all VP4 owners. Editor, driver and factory-preset dates are not firmware dates; no installation performed. [firmware 1](https://www.fractalaudio.com/vp4-downloads/) |
| Firmware / release date | 2026-09-02 (day precision) |
| Firmware / release-to-update duration | 1.88 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo explicitly supports polyphonic whole-guitar transposition, ±24 semitones. Pitch also includes detune, chromatic/diatonic/custom harmony, whammy, octave and crystal modes; not every mode is thereby certified polyphonic. November 2026 comparison permits two Pitch blocks, subject to total slots/CPU. [pitch 1](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf) [pitch 2](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) |
| Pitch / preset recall | 104 presets; four scenes and four channels per block. Channels can recall different effect subtypes/settings within the same block category; hardware recall untested. |
| Pitch / DSP resources | Four total effect slots; Pitch maximum two instances, not two extra slots. Own manual specifies about 80% total CPU ceiling with forced bypass above it; bypassed blocks still use CPU. Plex Golden Shimmer approximately 18% versus Econo Shimmer approximately 11% are manufacturer examples, not Virtual Capo costs or measurements on firmware 4.04. Dedicated Pitch/Virtual Capo CPU percentage not located. |
| Pitch / qualifications | No latency, tracking or CPU benchmark performed. Voice count does not establish input-note polyphony. Reverb/Plex pitch processing is separate from the dedicated Pitch block. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fractal Audio VP4 release announcement](https://www.fractalaudio.com/downloads/manuals/VP4/241015-Fractal-Audio-Announces-the-VP4-Virtual-Pedalboard.pdf) — Availability October 15, 2024. (Manufacturer original PDF indexed text checked; full browser fetch rejected for size).
- [VP4 downloads](https://www.fractalaudio.com/vp4-downloads/) — Firmware 4.04, September 2, 2026. (Manufacturer current page read).
- [VP4 Owner’s Manual](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf) — Four-slot architecture; two Pitch instances; 104 presets, scenes/channels. Approximately 80% CPU ceiling and Plex example costs, not Virtual Capo measurements. (Manufacturer original PDF text read, pp25–27 and34).
- [Fractal Audio Blocks Guide, November 2026](https://www.fractalaudio.com/downloads/manuals/fas-guides/Fractal-Audio-Blocks-Guide.pdf) — VP4 permits two Pitch blocks. Virtual Capo explicitly polyphonic ±24 semitones; other pitch modes have distinct voice/tracking behavior. (Manufacturer original PDF text read, pp3,76–77,86).

<!-- firmware-pitch:Fractal Audio::VP4 ends -->

<!-- model-images:Fractal Audio::VP4 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**VP4 — powered-on top view**

[![VP4 — powered-on top view](images/fractal-audio-vp4-top-9fc7b3ade05e.png)](images/fractal-audio-vp4-top-9fc7b3ade05e.png)

[Image source](https://shop.fractalaudio.com/products/vp4-virtual-pedalboard-effects-modeler). Official manufacturer photograph. Straight top view shows the illuminated preset display and four blue footswitch indicators, A–D and SELECT knobs, and six navigation buttons. The pictured CPU reading describes the illustrated preset, not a measured Virtual Capo cost.

**VP4 — rear connections**

[![VP4 — rear connections](images/fractal-audio-vp4-rear-044545e3f41e.png)](images/fractal-audio-vp4-rear-044545e3f41e.png)

[Image source](https://shop.fractalaudio.com/products/vp4-virtual-pedalboard-effects-modeler). Official manufacturer rear photograph. Labels show L/Mono and R inputs, L/Mono and R outputs, two pedal inputs, S/PDIF in/out, USB-C, MIDI in/out, and 9V DC 1.3A power. No separate headphone socket is visible in this complete rear view; USB channel counts, connector electrical wiring and power polarity are not inferred from this photograph.

</details>
<!-- model-images:Fractal Audio::VP4 ends -->


Admitted 2026-10-28 as a **partial model**, not fully verified. Own manufacturer product/manual establish effects-only guitar/bass multi-effects. All earlier lead-stage bodies and anchors remain below; their outside-inventory status is historical and superseded only by this admission. No ownership or live-market availability inferred.

<!-- comparison evidence begins -->
| Field | Evidence / qualification |
|---|---|
| Built-in / external expression | No treadle in complete panel inventory; two shared pedal/switch jacks. Linear10–100kΩ TRS-to-TRS; global Input or Output Volume can use PEDAL1/2 without per-preset Volume blocks. External toe capability and actual M-VAVE wiring unverified. |
| Expression range / recall / coverage | Calibration0–100 is not independent endpoint assignment. Analog startup recall unknown; MIDI Initial Value explicitly excludes local pedals. Global role does not certify bypass, headphone, tail orrecorded-loop attenuation. |
| Controls | **5 rotary /4 footswitches /6 buttons**, manufacturer specification. |
| Dimensions / mass | **254 W×160.3 D×66 H mm; 1.56kg**; exceeds preference. Drawing text also contains63.6/69.9mm height references, not visually resolved; specification retained. |
| Display | **480×272 shared color LCD**; manual v1.06 pp7–8 describes one Home/display area and four mode-dependent footswitches, with switch LEDs separately specified p51. No individual switch LCDs documented in that panel inventory. Diagonal and touch status unknown. Layout rechecked2026-10-31. |
| Simultaneous processing | **Four effect slots**, plus preset gate/EQ/levels. About 80% CPU triggers bypass; bypassed blocks still consume CPU. Historical Pitch/Reverb/RingMod/Synth maximum two instances each; most other categories four, within total-slot/CPU limits. |
| Categories / choices | Historical v1.06 **24 categories**, complete count table below; later IR Player separate. Current website advertises 400+ effects, 69 drive / 78 reverb / 16 compressor / 128+ delay-family choices. Different publication revisions; not full 4.04 census. |
| Preset / user memory | **104 writable slots**, 26 banks×4; factory tones share these locations, not extra protected storage. V–Z blank in old overview; U and complete initial-fill count unresolved. |
| Synth / acoustic | Historical three-voice monophonic synth. Bank S bass presets/acoustic template; IR Player supports acoustic body resonance, not proof of native NAM or amp capture. Exact acoustic-simulator algorithms/current tracking limits remain qualified. |
| Audio I/O / headphones | Two unbalanced quarter-inch inputs, 1MΩ before impedance settings, +20dBu maximum; two unbalanced outputs, 600Ω, +16dBu maximum. RCA coax S/PDIF in/out 48 kHz PCM. No dedicated phones in complete inventory; shared headphone mode unverified. |
| Control / USB ports | Two quarter-inch TRS pedal sockets; 3.5 mm TRS Type A MIDI in/out, configurable merge, no dedicated Thru; USB 2.0 Type C audio/MIDI. |
| USB audio conflict | Manual says 2×2 and specifies 2-in/2-out but diagram labels1–4 each direction. Firmware 4.01 explicitly adds USB 3/4 dry-record suppression. Recording 3/4 documented; actual stream enumeration/playback count untested. Fixed 48 kHz; no silent conflict resolution. |
| Power | **9 V DC 1.3 A, 2.1 mm center-negative**; internal battery None. USB-powered operation unknown. |
| IR / NAM / capture | Firmware 3: **256 stored IRs, one IR Player/preset, mix up to two**; parallel stereo or serial mono. Manage Cabs/Fractal-Bot. Exact formats/length limits unknown; native NAM, converted NAM and proprietary amp capture unverified. |
| Editor / platforms | VP4-Edit Mac/Windows 1.01.12, 2026-08-20; Windows main package 10+ 64-bit, separate 32-bit option mentioned. Required current USB driver 11+x86/x64/ARM; editor minimum alone not supported connection proof. Current Mac editor minimum/Linux/mobile unknown; old Mac 10.13 audio requirement separate. |
| Firmware / practical features | Downloads list 4.04, 2026-09-02; manual v1.06 predates it. **4 scenes/preset, 4 channels/block**, subtype/settings variants not additional slots. Metronome 4.0; drums/dedicated looper unverified. |
| Routing / switching | Mono 4CM requires matching global/preset settings; mismatch forces bypass. Four slots can split 0–4 pre / remainder post. Buffered analog bypass; conditional spillover requires matching block type/number/compatible parameters. Gapless and tails are separate concepts. |
| Onboard preset navigation | Scene Mode hold 1 −1 / hold 4 +1; Preset Mode taps choose bank slots and holds 1/4 change banks. Global custom holds separate. |
| Used IDR | No qualified exact Shopee offer. [Carousell 1451552917](https://id.carousell.com/p/efek-gitar-fractal-vp4-1451552917/), cached Rp12m negotiable, Seperti baru, Depok; unit/adapter/converter/box claimed, MIDI/USB cables missing. Seller zaidanalla64732 versus containerx identity conflict; three-month cache, direct miss; not current stock orcondition-tested value. |
| New / retail IDR | Verified new unknown; no exact Shopee hardware. [Melodia](https://www.melodiamusik.com/product/fractal-vp4-virtual-pedalboard/), Rp14m, crossed Rp20.7m, last-week cache, direct miss; condition/stock/bundle/adapter/warranty/region/voucher/shipping/tax unknown. Seller’s 15m new claim is not independent price evidence. |
| Expression / modifier capacity and switch priority | v1.06 p38: **16 modifiers/preset**, shared across channels; Auto-Engage overrides normal effect on/off switching. Preset ranges are separate from global volume. [Scope](#vp4--modifier-capacity-channel-sharing-and-switch-priority). |
| Routing / mono and digital source conflict | SUM L+R can cancel phase-inverted wet effects; COPY L→R differs. USB/S/PDIF Output Mode scope conflicts internally. [Source details and factory-address census](#vp4--summed-mono-cancellation-and-documented-preset-occupancy). |
<!-- comparison evidence ends -->

### VP4 — partial discovery lead, outside active inventory


Checked2026-10-28. [Current manufacturer page](https://www.fractalaudio.com/vp4/) establishes effects-only multi-effects: **four simultaneous effect slots,400+effect choices,104presets**,plus preset gate/EQ/levels. Firmware3 adds **IR Player**,including speaker/body-resonance uses;do not infer nativeNAM oramp captures. This differs from the older manual. ExactShopee Indonesia hardware remains unestablished;lead stays outside activecounts.

[Own manual v1.06,2024-10-23](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf),61PDFpages,printedpp9,13,46–49,53:

| Field | Revision-qualified finding |
|---|---|
| Guitar / analog expression | Ordinary guitar/bass input documented;two shared pedal/switch jacks. Global Input Volume orOutput Volume can usePEDAL1/2 without preset Volume blocks. No treadle inpanelinventory. |
| Pedal requirements / ranges | Linear10–100kΩ maximum,TRS-to-TRS;calibration0–100 isnot independentlyadjustable volume endpoints. Position recall andactual M-VAVE wiring unverified. |
| Onboard navigation | Custom global hold assignments offer Preset+1/−1 across modes. Default Gig/Scene/Preset behavior must remain separate. |
| Bypass / audio coverage | Buffered analog bypass explicitly avoids digital conversion/processing. EXP attenuation duringbypass,tail andrecorded-loop coverage remain unverified. No dedicated headphone socket in the complete manual inventory;see qualification below. |
| Chassis / power | **254W×160.3D×66Hmm,1.56kg;fails preference**.9V1.3A,2.1mmcentre-negative;internal batteryNone. No AM4power transfer. |

### VP4 — separate local-retailer discovery ask

[Melodia exact product](https://www.melodiamusik.com/product/fractal-vp4-virtual-pedalboard/):**Rp14,000,000**,crossedRp20,700,000,last-week searchcache;directreopen cache miss. Condition,new/used,stock,variant,bundle,adapter,warranty,firmware,shipping/tax,voucher anddeliveredtotal unverified. Not Shopee,completed sale orverified used/new range. Thai/Singapore Shopee results are not Indonesian availability orIDR prices;noFX conversion. Complete required-field profile,current firmware/library andoutput coverage remain pending. No localdownloads orhardware test.

### VP4 — headphone inventory and tuner-mute placement

Checked 2026-10-28 against [own v1.06 manual](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed pp9,11–12,53. Complete connection inventory gives stereo analog inputs/outputs, S/PDIF in/out, USB, MIDI in/out, two pedal sockets and power; **no dedicated headphone socket**. Analog outputs are specified as two unbalanced quarter-inch jacks,600Ω,maximum+16dBu,not a headphone-power rating. No shared headphone mode established.

**Automatic VP4 Bypass** can engage buffered analog bypass when all four effects are bypassed. This is separate from an individual block’s bypass mode and does not establish expression-volume attenuation through the analog path.

Tuner **Auto In/Manual In** mute at input andallow tails; **Auto Out/Manual Out** mute at output andsilence tails. Auto engages mute onopening the tuner;Manual requires switch3. These documented tuner controls are not proof ofglobal EXP placement,range orloop coverage. Older headphone uncertainty is narrowed to the published inventory;no AM4 headphone capability transferred. Partial lead remains outside active counts. No download orhardware test.

### VP4 — current firmware listing and used-offer lead

Checked2026-10-28. [Manufacturer downloads page](https://www.fractalaudio.com/vp4-downloads/) currently lists **firmware4.04,2026-09-02**,separate from the2024v1.06 manual andfirmware3 IR introduction. The sharedAM4/VP4 Windows USB driver specifies **Windows11 ornewer,x86/x64/ARM**;older systems may work butare explicitly unsupported. This is driver support,not a full editor OS matrix. The separately dated2025-04-10 factory-presets archive targets firmware2.00+ andoverwrites existing presets;its listing doesnot prove current factory-fill count. No archive orinstaller opened/downloaded.

[Carousell exact item1451552917](https://id.carousell.com/p/efek-gitar-fractal-vp4-1451552917/),three-month searchcache,asks **Rp12,000,000 negotiable**,labelled Seperti baru,Depok. Seller description claims normal condition andunit,adapter,adapterconverter,box;MIDI/USB cables missing. These are seller claims,not inspected condition orverified accessory ratings. The itemcache names **zaidanalla64732**,while[profile/searchcache](https://id.carousell.com/u/containerx/) associates the sameitem with **containerx**;seller identity unresolved. Directitem reopening missedcache;relative5hours posting text isstale,not a currentpostingdate. Seller’s claimed15million newprice isnot independentnew-price evidence. NotShopee,liveavailability,completed sale orcondition-tested marketrange. ExactShopee hardware andcompleteprofile stillpending;outsideactivecounts.

### VP4 — local-pedal startup boundary and exact interfaces

Checked 2026-10-28 in [manufacturer v1.06 manual,2024-10-23](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed pp48–49,53–54. Historical revision, not certification of firmware4.04 behavior.

| Field | Evidence / qualification |
|---|---|
| Expression / startup | External Controllers1–4 Initial Value applies only to MIDI CC assignments, explicitly excluding local pedals/switches. It cannot establish analog-pedal startup recall. Global Input/Output Volume assignment remains separately documented; bypass, tails and recorded-loop attenuation remain unknown. |
| Controls / display | **5 knobs /4 footswitches /6 buttons**; **480×272 color LCD**. Published diagonal and touch status remain unverified. |
| USB / digital audio | USB2.0 class-compliant Type-C, **2 input +2 output channels**, fixed48kHz. This is four total channels, not4×4. S/PDIF uses RCA coaxial input/output, PCM48kHz. USB power remains unverified. |
| MIDI | Separate3.5mm TRS Type-A input/output. No dedicated THRU socket; configurable merge to OUT. |
| Dimensions / discrepancy | Specification gives66.0mm height; dimension drawing text also contains63.6/69.9mm. Their physical reference points need visual verification; no silent replacement of the published specification. Width254mm/depth160.3mm still exceed preference. |

No local download or device test. Exact Shopee hardware, full library/profile and output coverage remain unresolved; this lead stays outside active counts.

### VP4 — writable memory, scenes and 4CM bypass boundary

Checked 2026-10-28 against [own v1.06 manual](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed pp19,23–24,34–36; revision remains2024-10-23, not firmware4.04 certification.

| Field | Evidence / qualification |
|---|---|
| Memory | **26 banks A–Z ×4 =104 locations; every preset editable/erasable**. Factory tones occupy this same writable storage, not an additional protected bank. Manual lists V–Z blank, but does not classify U in its overview; complete initial-filled/blank count remains unverified. Bank S includes bass presets/acoustic template. |
| Scenes / channels | **4 scenes per preset;4 channels A–D per block**. Channels may change effect subtype/settings, not block category. Shared-channel edits affect every scene using it; these variants do not multiply the four simultaneous slots. |
| Onboard selection | Scene mode: hold1 preset−1, hold4 preset+1. Preset mode: taps select four bank slots; holds1/4 select previous/next bank. |
| Routing / bypass | **4CM is mono** and requires matching global and preset configuration. Either mismatch forces bypass; enabling global4CM ignores ordinary input/output modes except MUTE. Preset split supports0–4 pre effects with the remainder post. This restriction does not prove EXP attenuation through bypass. |

Full current library, factory-fill census, exact Shopee hardware and analog volume coverage remain open. Partial lead remains outside active inventory. No local download or device operation.

### VP4 — USB channel conflict and current editor requirements

Checked 2026-10-28. [Original v1.06 manual](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed p15 versus p53: p15 calls USB2×2 but labels recording1/2 processed and3/4 dry; playback1/2 goes to output and3/4 to processing. P53 explicitly specifies two inputs/two outputs. **Internal channel-count conflict unresolved**; the earlier “not4×4” conclusion is superseded, with its source observation retained. No driver enumeration or device test establishes the actual exposed streams.

[Current VP4-Edit page](https://www.fractalaudio.com/vp4-edit) lists **1.01.12,2026-08-20**,Mac andWindows. Main Windows package requires10+64-bit, mentions a separate32-bit option and requires the USB driver. [Current driver page](https://www.fractalaudio.com/vp4-downloads/) instead requiresWindows11+; these are separate requirements, so editor compatibility alone does not establish a supported Windows10 connection. Current Mac editor minimum is not stated there. Manual p15's macOS10.13+Intel/AppleSilicon applies to historical USB audio, not automatically the current editor. Linux/mobile editor support remains unverified.

No installers, archives or documents downloaded locally. IR Player format/slot limits and full current library remain open. Partial lead remains outside active inventory.

### VP4 — IR Player limits and later USB recording control

Checked 2026-10-28. [Manufacturer release-note reproduction](https://www.scribd.com/document/1006543596/VP4-Release-Notes), nine-page original body headed **4.01,2026-01-15**, with3.0 history dated2025-09-09 andFractal trademark footer. Exact VP4/product/version content matches the [official product’s firmware3 IR announcement](https://www.fractalaudio.com/vp4/). Original note text used, not the host’s AI description; current4.04 equivalence remains unchecked.

| Field | Revision-qualified finding |
|---|---|
| IR / storage and processing | Firmware3.0: **256 stored IRs;one IR Player block per preset;up to two IRs mixed**. Manage Cabs orFractal-Bot inVP4-Edit manages them. Parallel/Stereo processes left/right;Series processes sequentially inmono. Level/pan/length adjustable;muting an unused IR saves CPU. Exact file/length limits remain unverified. IR playback does not establish nativeNAM,convertedNAM oramp-capture support. |
| USB / later recording evidence | Firmware4.01 adds USB3/4 Record Source=None to suppress dry-input recording for applications that mix all inputs. This supports recording-channel3/4 existence beyond the older specification’s2-in wording;actual exposed streams andplayback enumeration remain untested. Preserve the original manual conflict. |
| Practical / metronome | Firmware4.0 adds metronome On/Off with MIDI/Remote control;not a drum-pattern count. |

[Current official product page](https://www.fractalaudio.com/vp4/) separately advertises **69 drive emulations,78 reverbs,16 compressors and128+delay effects** across Delay/Multitap/Plex/Megatap. Publication counts, not a complete firmware4.04 census orsimultaneous-slot count;four simultaneous effect slots remain distinct.

Partial lead remains outside active inventory. ExactShopee hardware,full library,import formats andvolume coverage remain open. No local download ordevice test.

### VP4 — historical category census, CPU and spillover limits

Checked 2026-10-28 in [manufacturer v1.06 manual](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed pp26–27,32. These **24 historical categories** predate IR Player; not the current4.04 census. Types and maximum category instances are separate from the four total slots.

| Category | Historical types | Maximum instances |
|---|---:|---:|
| Chorus | 20 | 4 |
| Compressor | 16 | 4 |
| Delay | 28 | 4 |
| Drive | 63 | 4 |
| Enhancer | 3 | 4 |
| Filter | 18 | 4 |
| Flanger | 32 | 4 |
| Formant | 1 | 4 |
| Gate/Expander | 4 | 4 |
| Graphic EQ | 16 | 4 |
| Megatap | 20 | 4 |
| Multitap Delay | 34+ | 4 |
| Parametric EQ | 1 | 4 |
| Phaser | 16 | 4 |
| Pitch Shift | 16 | 2 |
| Plex Delay | 44 | 4 |
| Resonator | 1 | 4 |
| Reverb | 66+ | 2 |
| Ring Mod | 1 | 2 |
| Rotary | 1 | 4 |
| Synth | 1 | 2 |
| Tremolo | 5 | 4 |
| Volume/Pan | 1 | 4 |
| Wah | 8 | 4 |

About80% CPU triggers bypass; bypassed blocks still consume CPU. Thus four slots do not guarantee every combination. Synth is described as three-voice monophonic, not unrestricted polyphony.

Preset spillover requires matching block type/number and compatible settings/placement; global ALL covers five delay/reverb families. Channel changes share memory and can sweep tails. Block bypass needs MUTE FX IN, or MUTE IN for parallel routing. These continuity rules do not establish expression attenuation of tails.

Exact Shopee search again found no qualified hardware item; not proof of market absence. IR file limits, current census and volume coverage remain unresolved. Partial lead stays outside active counts; no download ordevice test.

### VP4 — modifier capacity, channel sharing and switch priority

Checked **2026-11-03** against the [manufacturer Owner’s Manual v1.06, 2024-10-23, printed p38](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf).

A preset supports **16 modifiers total**, not 16 per effect/channel. One source can control multiple target parameters, each with its own range; modifiers are shared across block channels, and a controlled parameter cannot also be manually adjusted. **Auto-Engage disables normal ON/OFF footswitch control** of that effect. Fast update rate can sound smoother but uses additional CPU.

These are preset modifier limits, separate from global Input/Output Volume. They do not resolve analog held-position recall, global endpoints or bypass/headphone/tail/loop coverage. Historical revision only; current4.04 equivalence and real response remain untested.


### VP4 — summed-mono cancellation and documented preset occupancy

Checked **2026-11-05**, [manufacturer Owner’s Manual v1.06, 2024-10-23](https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf), printed pp10–11,24,45,59–61. Historical evidence, not a firmware4.04 or installed-unit certification.

| Field | Finding / qualification |
|---|---|
| Routing / summed mono | **SUM L+R** combines channels into both analog outputs. Phase-inverted wet signals can cancel: the manual identifies **2290 w/Modulation, Warm Stereo Delay, 80s Style Chorus, Triangle Chorus and Warm Stereo Chorus**. **COPY L→R** instead duplicates left; it does not retain both channels. These are channel-routing distinctions, not input-note polyphony. |
| I/O / output-mode scope | **Internal source conflict:** p10 says USB/S/PDIF are tapped after Output Mode and may carry mono content; p45 says USB/S/PDIF are stereo and unaffected by it. Digital behavior stays unresolved. **4CM overrides** normal modes: PRE→Output L, POST→Output R, both mono. No expression-coverage inference. |
| Memory / documented factory names | The complete appendix names **80 addresses, A1–T4**. The overview marks **V–Z blank:20 slots**. **U1–U4 remain unspecified**, so neither80 nor84 is certified as the exact initial-filled total. All104 locations remain writable; the later downloadable preset package is a separate revision. |

Shopee searches produced no qualified VP4 hardware item; not proof of unavailability. Other historical asks remain unchanged. No download, installation or device operation.
