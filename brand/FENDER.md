# Fender multi-effects

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [Mustang Micro](#mustang-micro)
- [Mustang Micro Plus](#mustang-micro-plus)
- [Tone Master Pro](#tone-master-pro)
<!-- brand-index ends -->

## Mustang Micro

<!-- firmware-pitch:Fender::Mustang Micro begins -->
### Firmware and pitch audit — Fender Mustang Micro

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2021-04-06 (manufacturer launch/availability proxy). Maker dated launch says now available; January2021 preview only promised April. Exact first shipment not established. [launch 1](https://www.fender.com/newsroom/272115-fender-expands-acclaimed-mustang-series-with-pocket-sized-mustang-micro-personal-amp/) |
| Firmware / latest verification | 1.0.64 — Latest verified. Newest entry in current original-Micro maker release notes; Bluetooth reliability improvements. Prior1.0.54 May27,2021 changes USB recording/master-volume behavior and Bluetooth EQ. Not Micro Plus firmware or updater version. [firmware 1](https://support.fender.com/hc/en-us/articles/46634356505755-How-do-I-update-the-Firmware-on-the-Mustang-Micro) |
| Firmware / release date | 2022-03-10 (day precision) |
| Firmware / release-to-update duration | 0.93 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | No pitch algorithm documented in checked sources. No dedicated pitch shifter, harmonizer, octave transposer or polyphonic retuning in complete12-effect-combination inventory. Chorus/flanger and tape wow/flutter are modulation, not evidence of selectable pitch transposition. [pitch 1](https://www.fmicassets.com/Damroot/Original/10001/OM_2311300000_Mustang_Micro_US.pdf) |
| Pitch / preset recall | AMP/EQ/EFFECTS/MODIFY selections with fixed effect combinations; no quantified user-preset bank established. Resettable operating settings are not evidence of 12 user presets. |
| Pitch / DSP resources | One amp choice plus one fixed effect combination; individual effects within a combination are not independently insertable blocks. No numerical CPU/DSP cost or pitch slot allocation documented. |
| Pitch / qualifications | No documented transposition is not a claim that modulation never varies instantaneous pitch. No Micro Plus Octobot or Tone Master Pro pitch capability transferred. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fender original Mustang Micro launch](https://www.fender.com/newsroom/272115-fender-expands-acclaimed-mustang-series-with-pocket-sized-mustang-micro-personal-amp/) — April6,2021 launch/now-available statement;12amps and12effect combinations. (Direct manufacturer newsroom announcement).
- [Fender original Mustang Micro firmware update notes](https://support.fender.com/hc/en-us/articles/46634356505755-How-do-I-update-the-Firmware-on-the-Mustang-Micro) — Newest listed device1.0.64 March10,2022; prior1.0.54 May27,2021. (Direct current manufacturer support page).
- [Original Mustang Micro PR5833 owner manual](https://www.fmicassets.com/Damroot/Original/10001/OM_2311300000_Mustang_Micro_US.pdf) — Fixed reverb/modulation/delay combinations; no selectable pitch shift; amp/effect hand controls, reset operating settings. (Direct manufacturer11-page PDF; complete effect and Modify tables pp5–6).

<!-- firmware-pitch:Fender::Mustang Micro ends -->

<!-- model-images:Fender::Mustang Micro begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Original Mustang Micro — physical powered-on control-side photograph**

[![Original Mustang Micro — physical powered-on control-side photograph](images/fender-mustang-micro-top-b71374edf830.jpg)](images/fender-mustang-micro-top-b71374edf830.jpg)

[Image source](https://kakakumag.com/hobby/?id=16797). Actual hands-on review photograph shows the original Mustang Micro held beside a guitar. The green AMP LED and white EQ, EFFECTS and MODIFY LEDs are visibly illuminated; all four paired adjustment controls and the volume wheel are visible. This is an oblique control-side/top view, not a perpendicular overhead photograph. The [straight front/top catalogue image](https://media.guitarcenter.com/is/image/MMGS7/L81703000001000-00-600x600.jpg) remains available for layout; a single actual powered-on perpendicular overhead photo remains pending. Mustang Micro Plus is a separate model.

**Original Mustang Micro headphone and USB-C end ports**

[![Original Mustang Micro headphone and USB-C end ports](images/fender-mustang-micro-rear-2932ab52562a.jpg)](images/fender-mustang-micro-rear-2932ab52562a.jpg)

[Image source](https://www.guitarcenter.com/Fender/Mustang-Micro-Guitar-Headphone-Amp-Black-1500000341245.gc). Angled photograph clearly shows the 3.5mm headphone socket and USB-C on the end face. This compact plug-in unit has end-mounted ports rather than a pedal-style rear panel; rotating input plug and control side are also visible.

</details>
<!-- model-images:Fender::Mustang Micro ends -->


Original PR5833;checked2026-10-17;partial,ownership unverified. Separate from Micro Plus.

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Expression | No onboard pedal or EXP socket in complete manual inventory;external MIDI/toe support unverified. [Manual][MM-M] |
| K/F/B | 1 volume wheel/0 footswitches/8 buttons(AMP,EQ,EFFECTS,MODIFY±);separate power/Bluetooth slider. [Manual][MM-M] |
| Display | Colored indicator LEDs;no screen in manual inventory. Diagonal/touch not applicable. [Manual][MM-M] |
| Processing / choices | 12 amps;12 effect/combinations per manual and product features,versus **11 effect models** in product specifications. Conflict unresolved. Selected amp plus selected combination;full block ceiling unverified. [Manual][MM-M] [Product][MM-P] |
| Processing / exact amp selections | Manual p4: **12**—65 Twin+Compressor,65 Deluxe,57 Twin,60s British,65 Deluxe+Greenbox OD,70s British,90s American,BB15 HighGain,FBE-100,Metal2000,Uber,Studio Preamp. Included compressor/overdrive are tied to those selections,not independently documented extra slots. [Manual][MM-M] |
| Processing / exact effect combinations | Manual p5: **12**—Large Hall;65 Spring;Modulated Large Hall;Sine Chorus/Large Room;Triangle Flanger/Large Room;Vintage Tremolo/Spring;Vibratone/Large Room;Harmonic Tremolo/Large Room;Slapback Delay/Large Room;Tape Delay/Small Room;Sine Chorus/Mono Delay/Large Hall;2290 Delay/Large Room. Room/Hall/Spring denote reverb. Each entry is one selectable combination,not independent freely reorderable effects. Existing11/12count and HarmonicRoom/Hall conflicts remain. [Manual][MM-M] |
| Live / Modify parameters | Manual p6: first3reverbs adjust reverb level;chorus depth;flanger depth;Vintage/Harmonic tremolo rate;Vibratone speed;Slapback/Tape/triple-combination delay level;2290 delay time. Each has5levels plus bypass;numeric parameter ranges unpublished in this table. [Manual][MM-M] |
| Preset memory | User/factory/total memory count unverified;12 selectable amps are not12 user presets. |
| Synth / acoustic / bass | Studio Preamp explicitly suited to bass/acoustic instruments. Acoustic simulator and synth unverified. [Manual][MM-M] |
| I/O | Rotating¼inch input;⅛inch stereo phones;USB-C charging/recording/update;Bluetooth5.0 A2DP1.3.1. [Manual][MM-M] |
| I/O / USB restrictions | USB source-only;no computer return monitoring. Apple computer needs no external driver. Product documents simultaneous instrument/Bluetooth recording. [Manual][MM-M] [Product][MM-P] |
| Power / battery / USB | Li-ion;USB current600mAmax;4h high/6h low volume. Charge with power on/off. Voltage/capacity/charge time unverified;600mA is not capacity. [Manual][MM-M] |
| Dimensions / mass | 38.1W×80H×28.7Dmm,plug stored;51g. [Manual][MM-M] |
| IR / NAM / capture | Import/capture support unverified. |
| Editor / platforms | Mac/PC updater documented;not desktop/mobile tone-editor proof. Driver requirements separately qualified above. [Manual][MM-M] |
| Editor / updater minimum OS | Original Micro Updater requires **Windows10+ or macOS10.14+**. These are updater requirements,not Tone-editor compatibility or USB audio minimums. [Official firmware support][MM-F] |
| I/O / firmware-dependent behavior | **1.0.54 May27,2021** disconnects USB recording level from master volume and prevents tone control affecting Bluetooth audio. Also adjusts Spring/Hall/2290 effects,BB-15/FBE-100 and65Deluxe+Greenbox level. **1.0.64 March10,2022** improves Bluetooth reliability. Installed version unverified;no update performed. [Official firmware support][MM-F] |
| Live / controls | 5EQ settings;Modify5levels+bypass;15min inactivity sleep,anybutton wakes. Looper/drums/scenes unverified. [Manual][MM-M] |
| Processing / manual conflict | Harmonic Tremolo paired with Large Room in effect table,Large Hall in Modify table;preserve both. [Manual][MM-M] |

### Separate IDR hardware offers

| Condition | Evidence | Source |
|---|---|---|
| Unverified | **Rp2.474.000**;Salomo Musik,shop1776275/item24838368984,Kota Jakarta Utara;three months indexed crawl. | [Item][MM-O1] |
| Unverified | **Rp1.374.975**;indie_musicstore,shop191485301/item26444289932,Kota Depok;three months indexed crawl. | [Item][MM-O2] |

### Mustang Micro — headphone ratings and reset scope, 2026-10-18

[Original PR5833 manual, printed pp2,8–9][MM-M]; not Micro Plus specifications. No device operation.

| Field | Verified specification / qualification |
|---|---|
| I/O / input and headphone load | **Input1MΩ; headphones30mW/channel**, with published headphone working range **greater than16Ω**. Output power is not a maximum voltage/input-headroom specification; no test load is attached to the30mW line in this table. The input plug rotates up to270degrees. |
| Memory / factory reset | Reset restores **AMP,EQ,EFFECTS,MODIFY** selections and clears the Bluetooth paired-device list. These are resettable operating settings, not proof of a user-preset bank, per-combination memory count or power-cycle persistence. The retained preset-memory count remains unresolved. |


### Mustang Micro — original direct expression screening 2026-10-28

| Field | Finding / qualification |
|---|---|
| Expression / direct path | [Original PR5833 manual p2](https://www.fmicassets.com/Damroot/Original/10001/OM_2311300000_Mustang_Micro_US.pdf): complete controls/connections have **no analog EXP** andno onboard footswitches. AMP/EFFECTS± are hand selectors,not separate foot preset down/up. Micro Plus controls are not transferred. |
| Controls / volume and playback | Samep6: Master Volume changes instrument/overall headphone level;Bluetooth-source volume sets the instrument/playback balance. This hand control does not establish external expression coverage. Existing1.0.54 USB-recording/master decoupling remains firmware-qualified. |
| Dimensions / fit | [Exact original manufacturer specifications](https://uk.fender.com/products/mustang-micro):38.1W×28.7D×80Hmm,51g;stored-plug body fits preferred rectangle. Instrument-mounted orientation/rotating plug is separate from chassis footprint. Dedicated3.5mm stereo phones. |

No hardware ornew visual test. No qualified new offer this pass:indie_musicstore191485301/26444289932 direct reopen cache miss;previous dated ask andall condition/stock/bundle qualifications retained.
<!-- comparison evidence ends -->

Historical indexed asks checked2026-10-17,not checkout or current stock. Condition,variant,bundle,warranty,authenticity,shipping,tax,vouchers unresolved;no qualified used/new allocation. No files downloaded or images visually inspected. Exact algorithm lists are preserved above;memory/software/import gaps remain.

[MM-M]: https://www.fmicassets.com/Damroot/Original/10001/OM_2311300000_Mustang_Micro_US.pdf
[MM-P]: https://intl.fender.com/products/mustang-micro
[MM-O1]: https://shopee.co.id/Fender-Mustang-Micro-Guitar-Headphone-Amplifier-Black-Original-i.1776275.24838368984
[MM-O2]: https://shopee.co.id/Fender-Mustang-Micro-Guitar-Headphone-Amplifier-Amplug-i.191485301.26444289932

[MM-F]: https://support.fender.com/hc/en-us/articles/46634356505755-How-do-I-update-the-Firmware-on-the-Mustang-Micro

## Mustang Micro Plus

<!-- firmware-pitch:Fender::Mustang Micro Plus begins -->
### Firmware and pitch audit — Fender Mustang Micro Plus

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2024-09-05 (manufacturer initial-product-release date). Maker release notes date initial1.0.29 to September5,2024, agreeing with indexed maker launch announcement. Legacy newsroom now redirects to root; no individual first-shipment proof. [launch 1](https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions) [launch 2](https://spotlight.fender.com/newsroom/news/955) |
| Firmware / latest verification | 1.1.11 — Latest verified. Newest device entry in current maker support notes: ten bass amps,9dB input pad and input-mute disable. Cloud bass-preset visibility issue listed. Device Manager/Tone app versions are separate. Updating factory presets resets stored presets; no hardware update performed. [firmware 1](https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions) |
| Firmware / release date | 2026-01-14 (day precision) |
| Firmware / release-to-update duration | 1.36 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2026-11-21; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Octobot is the pitch/octave-family candidate explicitly listed in the Stompbox category. Exact Micro Plus interval controls, mono/polyphonic tracking and chord-retuning behavior are not specified in its owner manual. No general-purpose chromatic transposer/harmonizer documented; do not import LT25/GTX Octobot details. [pitch 1](https://www.fmicassets.com/Damroot/Original/10062/OM_2311600000_Mustang-Micro-Plus_EN.pdf) |
| Pitch / preset recall | 100 onboard locations. Current bass-era manual introduction says80factory+20empty, while its Preset section still says70+30; conflict retained. Tone app edits effect/amp parameters; onboard Save handles Modify/tap BPM. Last saved/used preset and EQ recalled after power-down. |
| Pitch / DSP resources | Five movable blocks: one amp plus four effect categories (stompbox/modulation/delay/reverb). Octobot is a Stompbox selection, not a free extra sixth block. No numerical CPU/DSP cost, pitch reserve or selectable-polyphony resource tradeoff published. |
| Pitch / qualifications | Current manual has35amps/25effects including ten bass amps; launch25amps/25effects remains historical. Octobot name does not establish polyphonic tracking, clean drop tuning, output voice count or shifted interval range. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [Fender Micro Plus firmware release notes](https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions) — 1.1.11 January14,2026; initial1.0.29 September5,2024; bass additions/input changes/cloud limitation. (Direct current maker support page).
- [Fender Micro Plus launch newsroom entry](https://spotlight.fender.com/newsroom/news/955) — September5,2024 launch; agrees with initial firmware release date. (Indexed manufacturer datelined text; direct legacy URL now redirects to newsroom home).
- [Current Micro Plus English owner manual PR6171](https://www.fmicassets.com/Damroot/Original/10062/OM_2311600000_Mustang-Micro-Plus_EN.pdf) — Printed1/4/5/6:35amps,25effects,Octobot in Stompbox,five-block chain;80+20 versus70+30 memory conflict; Tone edits and power-down recall. (Direct maker11-page PDF via repository source helper;2819330bytes;SHA256322cda7ee5e443454001154b922ef45aeee75a7d61f7af47496cfb69de70a7c4;PDF modified January2026).

<!-- firmware-pitch:Fender::Mustang Micro Plus ends -->

<!-- model-images:Fender::Mustang Micro Plus begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Mustang Micro Plus powered-display top-down photograph**

[![Mustang Micro Plus powered-display top-down photograph](images/fender-mustang-micro-plus-top-cb122ddc537a.jpg)](images/fender-mustang-micro-plus-top-cb122ddc537a.jpg)

[Image source](https://www.thomann.de/de/fender_mustang_micro_plus.htm). Straight face view with OLED visibly displaying preset1 Driven Deluxe; rotating input extended. Retail product photograph, not a hardware operation test; original non-Plus Micro is a different unit.

**Mustang Micro Plus headphone and USB-C end ports**

[![Mustang Micro Plus headphone and USB-C end ports](images/fender-mustang-micro-plus-rear-a6dfc05948c9.jpg)](images/fender-mustang-micro-plus-rear-a6dfc05948c9.jpg)

[Image source](https://www.thomann.de/de/fender_mustang_micro_plus.htm). End-on product photograph shows the 3.5mm headphone socket and USB-C. Ports are on the body end rather than a pedal-style rear panel; extended input plug visible behind.

</details>
<!-- model-images:Fender::Mustang Micro Plus ends -->


Checked2026-10-17;partial. Guitar multifx;firmware-qualified bass support below. Ownership unverified.

<!-- comparison evidence begins -->

| Field | Finding / qualification |
|---|---|
| Expression | Built-in/external/toe support unverified. [Product][MMP-P] |
| K/F/B | 1master rotary;8buttons:Preset±,EQ±,Modify±,Tap/Tuner,Save;three-position power/Bluetooth slider separate;physical footswitch inventory remains uncorroborated. [Product][MMP-P] |
| Display | OLED;manual describes white text on black,10s display timeout. Diagonal/touch unresolved. [Manual][MMP-M] [Product][MMP-P] |
| Processing / categories | Launch25amps/25effects;firmware1.1.11adds10bassamps. Launch manual: **one amp +four movable effects blocks**;25effect choices across stompbox11,modulation6,delay4,reverb4. [Manual][MMP-M] [Product][MMP-P] |
| Processing / launch effect choices | STOMP11:Overdrive,Greenbox,Mythic Drive,Blackbox,Fuzz,Big Fuzz,Octobot,Compressor,Sustain,5-Band EQ,Envelope Filter. MOD6:Sine Chorus,Triangle Flanger,Phaser,Vibratone,Sine Tremolo,Harmonic Tremolo. DELAY4:Mono,Tape,2290,Reverse. REVERB4:Large Hall,Small Room,Spring,Mod.Large Hall. These are choices across four effect slots. [Original manual p4][MMP-L] |
| Live / tuner and tap | Hold TAP2s to tune;instrument and Bluetooth audio mute. Any button exits. Delay tempo needs≥2taps;first tap displays current BPM and counts. [Original manual pp6–7][MMP-L7] |
| Editor / recording limits | Manual confirms bidirectional Mac/PC USB recording;Apple requires no external driver. USB channel count and dry/reamp/loopback routing remain unverified. Bluetooth backing/instrument mix uses external playback volume;MASTER adjusts overall level. [Original manual p7][MMP-L8] |
| Preset memory | 100editable slots;launch70factory presets. Updated bass-factory allocation unresolved. [Product][MMP-P] |
| Synth / acoustic | Launch amp list includes **ACOUSTIC SIM**;dedicated synth unverified. [Manual][MMP-M] [Product][MMP-P] |
| I/O | Built-in¼inch input plug;⅛inch stereoheadphone;USB-Cbidirectional recording/update/charging;Bluetooth5.1. [Product][MMP-P] |
| Power / battery / USB | Rechargeable Li-ion,claimed>4h;600mAmax consumption. Manual specifies4h highvolume/up to6h lowvolume and600mAmax **USB current**;charging works with power on/off. Chargingvoltage/capacity unresolved. [Manual][MMP-M] [Product][MMP-P] |
| Dimensions / mass | 80H×38.1W×30.7Dmm;54g,product labels retained. [Product][MMP-P] |
| IR / NAM / capture | UserIR/nativeNAM/convertedNAM/proprietarycapture imports unverified. [Product][MMP-P] |
| Editor / platforms | Fender Tone iOS/Android Bluetooth editor. Windows/macOS Device Manager updater and ASIO audio driver are separate. MinimumOS unresolved. [Product][MMP-P] |
| Bass capability / firmware | **1.1.11(2026-01-14)** adds Super Bassman,Rumblev3 2x10,Rumblev2 1x15,BassmanTV,Showman2x15,Rockin’Peg,'66FlipTop,Redhead,KGB-800,Monster. Installed firmware must be checked;initial1.0.29 dated2024-09-05. [Release notes][MMP-F] |
| Live / reset revision conflict | Launch manual:Tap+Save reset restores1–70,preserves71–100. Current bass-update instructions warn all presets reset. Preserve revision-specific difference;no reset performed. [Manual][MMP-M];[Current instructions][MMP-F] |
| Controls / manual behavior | On-device saving stores MODIFY/tapBPM edits;other parameters/name/location use Tone app. MODIFY assigns one MOD/delay/reverb parameter per preset;EQ selects9global profiles. Three-position power/Bluetooth slider is separate from8buttons. [Manual][MMP-M] |
| Live / firmware limitations | 1.1.11 adds9dBinputpad and input-mute-disable for some highimpedance/piezo pickups. Known issue:bassamp cloud presets not visible. Adding bass factory presets resets all presets;backup required. No update/reset performed. Looper/drums/scenes unverified. [Release notes][MMP-F] |

### Separate IDR hardware offers

| Condition | Evidence | Source |
|---|---|---|
| Unverified | **Rp2.635.000**,Seven Stereo Music & Audio Store,shop16879370/item26916147755,Kota Bandung;three-month indexed crawl. Checked2026-10-17;historical ask,not live stock/checkout. | [Item][MMP-O] |


### Mustang Micro Plus — bass update date and reset distinction

Checked 2026-10-18 against [Fender’s 2026 announcement](https://www.fender.com/newsroom/270267-eight-decades-in-fender-unveils-2026-product-line-as-landmark-anniversary-year-begins/) and [model-specific update instructions](https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions).

| Field | Manufacturer qualification |
|---|---|
| Processing / bass release-date conflict | The announcement says **available March2026**, while support lists **1.1.11 dated January14,2026**. Both describe ten bass models. Retain the discrepancy; neither proves the firmware installed on a seller’s unit. |
| Memory / bass factory-preset procedure | Support lists **adding bass factory presets separately from the firmware update** and warns that the preset procedure resets **all presets**. Do not claim that installing firmware alone necessarily performs that reset. The existing launch-manual1–70 versus current all-presets conflict remains revision-qualified. |


### Mustang Micro Plus — mobile editor requirements and bass-cloud fix

Checked 2026-10-18 against Fender Digital’s [Apple App Store listing](https://apps.apple.com/us/app/fender-tone/id1174113426) and Fender’s [Google Play listing](https://play.google.com/store/apps/details?hl=en&id=com.fender.tone). No app installed.

| Field | Current developer-published scope |
|---|---|
| Editor / iOS minimum | Fender Tone **5.1.3** lists **iOS15+ / iPadOS15+**, explicitly supporting Micro Plus editing and cloud presets. These mobile requirements do not apply to Device Manager or the ASIO driver. |
| Editor / bass versions | Apple history lists **5.1.0** adding Micro Plus bass models, preset-list reordering and global input-pad control. **5.1.1, shown January26**, fixes missing bass-amp presets in the cloud browser. Retain the firmware-note known issue as dated history; the app developer records a later fix, not an independently tested universal resolution. |
| Editor / Android boundary | Google Play names Micro Plus, full wireless editing and cloud functions; its **5.1.3** listing is updated **June12,2026**. Minimum Android OS was not exposed in the inspected page. Do not transfer Apple’s minimum or specific historical fix timing to Android. |


### Mustang Micro Plus — model-specific wireless foot control

Checked 2026-10-18 against the [controller manufacturer’s AIRSTEP MP page](https://xsonicaudio.com/pages/airstepmp). XSONIC explicitly states that this accessory is not manufactured, distributed or endorsed by Fender. No pairing or hardware test performed.

| Field | Controller-maker evidence / limit |
|---|---|
| Physical controls / external wireless footswitch | **AIRSTEP MP Edition** is documented specifically for Micro Plus: preset switching, effect on/off, tap tempo and tuner. It can connect to **Micro Plus and Fender Tone simultaneously**, according to XSONIC. This establishes a model-specific third-party control option, not generic compatibility with every Bluetooth/MIDI controller. |
| Expression / boundary | The inspected MP page does **not establish an expression-pedal connection or continuous pedal mapping**. Footswitch support must not be reported as expression support. Controller switches do not increase the Micro Plus’s onboard K/F/B count. |

XSONIC’s linked [manual page](https://help.xsonicaudio.com/user_manual/24) exposed only a JavaScript-required shell; firmware prerequisites and detailed assignments remain unverified. The accessory stays outside active multi-effects inventory.


### Mustang Micro Plus — original filing power evidence

Checked 2026-10-18 against the [original laboratory report](https://fccid.io/XQW-MUMPPR6171/RF-Exposure-Info/SAR-Test-Report-7054814.pdf), DDT-RE23090520-2E10 v1.1, issued January6,2024 for Fender MUSTANG MICRO PLUS, TYPE PR6171.

| Field | Filing qualification |
|---|---|
| Power / tested sample | Printed p7 identifies **5V DC external power or a3.85V built-in lithium battery**; p9 also records3.85V test voltage. These are distinct external and battery voltages, not interchangeable ratings. The p4 declaration limits this report to the tested sample. |
| Power / remaining limits | Battery capacity, replacement specifications, USB-PD negotiation and consumer audio operation with the battery removed remain unverified. The owner manual’s600mA maximum USB current remains separate. RF testing is not an audio bus-power test. |


### Mustang Micro Plus — filing manual revision limits

Checked2026-10-18: [Fender-authored filing manual](https://fccid.io/XQW-MUMPPR6171/User-Manual/User-manual-7049868.pdf), PR6171, PN7729311000 rev.1, copyright2024. This copy contains unfinished dimension, weight, reset-button and part-number placeholders; do not treat it as equivalent to the finished retail manual.

| Field | Revision-specific evidence |
|---|---|
| I/O / USB manual conflict | Filing printed p8 says USB is **source-only, without return monitoring**. The later [manual p7][MMP-L8] and [current product][MMP-P] instead say **bidirectional**. Preserve both versions; the filing restriction does not override later documentation. USB channels, sample rates and dry/reamp/loopback routing remain unresolved. |
| I/O / filing electrical specifications | Printed p9 lists **1MΩ instrument input**, **30mW per headphone channel** and headphones **16Ω or greater**. These are filing-manual specifications, not independent measurements or confirmation of every production revision. |


### Mustang Micro Plus — direct expression and headphone specification 2026-10-28

| Field | Finding / qualification |
|---|---|
| Expression / connector screening | Manufacturer-authored [PR6171 manual printedp2](https://www.manualslib.com/manual/3639033/Fender-Mustang-Micro-Plus.html?page=3), exact model/features: complete inventory has **no analog EXP or onboard footswitch**. Preset± are hand buttons. Bluetooth Tone editing is separate from direct analog expression. No visual/device test. |
| I/O / headphone electrical limits | Same [own manual printedp9](https://www.manualslib.com/manual/3639033/Fender-Mustang-Micro-Plus.html?page=10): input1MΩ;stereo3.5mm output **30mW/channel**,headphone working range **≥16Ω**. Test load/distortion for rated power unstated. These are not original Micro specifications. |
| Dimensions / volume scope | OwnPR6171 specification38.1W×30.7D×80Hmm,54g,plug stored:fits rectangle. PhysicalMaster controls instrument/Bluetooth overall level;does not prove external expression. DirectEXP position/range/bypass/tail/looper coverage inapplicable;digital control coverage unverified. |
| IDR / exact offer recheck |2026-10-28 [Seven Stereo16879370/26916147755](https://shopee.co.id/Fender-Mustang-Micro-Plus-Guitar-Combo-Amplifier-Headphone-Guitar-Amp-i.16879370.26916147755),week-old direct cache:Rp2.635.000. Condition,currentstock,variant,bundle,warranty,vouchers,shipping/tax andcheckout unverified. EarlierKotaBandung seller qualification retained;historical ask,not completed sale orverified new/used range. |

<!-- comparison evidence ends -->

No condition-confirmed used/new allocation. Variant,bundle,workingcondition,authenticity,warranty,shipping/tax/vouchers unresolved.

Official English candidate and indexed Spanish manual rejected as document/pdf;not read. Product and release notes used;no filesystemdownload or visualinspection. Do not borrow standard Mustang Micro specifications.

[MMP-P]: https://intl.fender.com/products/mustang-micro-plus
[MMP-F]: https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions
[MMP-O]: https://shopee.co.id/Fender-Mustang-Micro-Plus-Guitar-Combo-Amplifier-Headphone-Guitar-Amp-i.16879370.26916147755

[MMP-M]: https://www.manualslib.com/guide/3660615/fender-mustang-micro-plus-manual.html

Manufacturer manual transcription identifies PR6171/exact Micro Plus,matching launch25/25,70+30 memories,controls and54g specs. It predates1.1.11bass additions;current official PDF equivalence unverified. No generated FAQ or visual inference used;official PDF access limits above retained.

[MMP-L]: https://www.manualslib.com/manual/3639033/Fender-Mustang-Micro-Plus.html?page=5
[MMP-L7]: https://www.manualslib.com/manual/3639033/Fender-Mustang-Micro-Plus.html?page=7
[MMP-L8]: https://www.manualslib.com/manual/3639033/Fender-Mustang-Micro-Plus.html?page=8

Original11-page PR6171 owner-manual pages corroborate the mirrored guide's effect list and operating text;published page numbers are one below website page numbers. No panel image viewed. Updated bass additions remain separately sourced to2026release notes.

## Tone Master Pro

<!-- firmware-pitch:Fender::Tone Master Pro begins -->
### Firmware and pitch audit — Fender Tone Master Pro

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2023-10-03 (manufacturer launch announcement proxy). Dated Fender launch announcement; exact first shipment not established. [launch 1](https://www.fender.com/newsroom/270203-fender-continues-legacy-of-boundless-sonic-innovation-with-tone-master-pro-a-digital-workstation-offering-quality-and-versatility-in-e/) |
| Firmware / latest verification | 1.8.87 — Latest verified. Firmware 1.8.87 corrects a one-semitone error in the previous public beta at positive Virtual Capo settings from +1 to +12. Fender lists separate Pro Control builds for Mac (1.8.11.10267) and Windows (1.8.11.10280). The Windows ASIO driver is 5.72.0. The app is optional for firmware installation. [firmware 1](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) |
| Firmware / release date | 2026-11-23 (day precision) |
| Firmware / release-to-update duration | 3.14 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Documented polyphonic. Virtual Capo explicitly polyphonic, ±12semitones, with dry/shifted Mix. Firmware 1.8.85 removed the Resolution and Tracking controls. Firmware 1.8.87 corrects a one-semitone error in the previous public beta at positive Virtual Capo settings from +1 to +12. Other named pitch additions include Micro Shifter, Polygon Octave Shifter, PolyVoice Pitch Shifter, Granular Arpeggiator and Pitch Sequencer; their names alone do not establish identical input tracking or CPU cost. [pitch 1](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) [pitch 2](https://www.fender.com/articles/parts-and-accessories/unlock-new-effects-with-tone-master-pro-update) [pitch 3](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual) |
| Pitch / preset recall | Manufacturer firmware1.5 manual specifies504 user-created rig presets, with Factory/Cloud modes separate. Block Presets store reusable individual-block settings, not extra rig locations. Firmware 1.8.85 memory allocation and factory fill were not independently counted. |
| Pitch / DSP resources | Maker says rebuilt Virtual Capo consumes the same CPU as its predecessor; no percentage or absolute cost supplied. Manufacturer1.5 manual describes additive blocks until resource limits gray out unavailable choices; no fixed current block ceiling established. Eight-core hardware is not evidence of eight equally allocated pitch slots. |
| Pitch / qualifications | Legacy Virtual Capo Resolution/Tracking trade-offs retained below only as historical behavior. Newly rebuilt algorithm supersedes them for1.8.85. Manufacturer performance claims are not measured latency or a device test. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Firmware and the Virtual Capo correction checked 2027-01-01. Existing memory and DSP evidence retains its stated revision limits. No device retest.

Earlier firmware evidence as of 2026-11-21 · Current maker release header and device download agree. Rebuilds Virtual Capo and rebrands Lightyear as licensed Greer Lightspeed. App1.8.10 and ASIO5.72.0 are separate products; no update installed.

Sources checked:

- [Fender Tone Master Pro firmware history, November 23, 2026](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) — Both the heading and the device download specify 1.8.87. The Virtual Capo fix concerns the previous public beta. The November 18 entry documents the algorithm rebuild and removed controls. (checked 2027-01-01).
- [Fender Tone Master Pro launch](https://www.fender.com/newsroom/270203-fender-continues-legacy-of-boundless-sonic-innovation-with-tone-master-pro-a-digital-workstation-offering-quality-and-versatility-in-e/) — October3,2023 launch announcement;8-core hardware. (Direct/indexed manufacturer datelined newsroom release).
- [Fender current Tone Master Pro firmware history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) — Device1.8.85; new polyphonic Virtual Capo ±12st, unchanged CPU, old controls removed; prior pitch-family additions separately versioned. (Direct maker support page, November18,2026 header).
- [Fender rebuilt Virtual Capo announcement](https://www.fender.com/articles/parts-and-accessories/unlock-new-effects-with-tone-master-pro-update) — Polyphonic ±12st, Mix blends original and shifted signal; licensed Greer rename. (Direct maker article; matches current firmware notes).
- [Fender firmware1.5 owner manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual) — 504 user rigs; resource-dependent Add Block availability. Historical revision, not current numeric DSP benchmark. (Manufacturer-authored manual body, cover/version and printed pages2/15 identified; host-generated FAQs excluded).
- [Fender Pro Control on the US App Store](https://apps.apple.com/us/app/fender-pro-control/id1520261115) — Bluetooth preset editing for Tone Master Pro on iPhone and iPad. The version history dates app 1.8.11 to November 24, 2026. (checked 2027-01-01).
- [Fender Pro Control on Google Play](https://play.google.com/store/apps/details?hl=en_AU&id=com.fender.stompapp) — Fender documents Android preset creation and editing over Bluetooth. (checked 2027-01-01).

<!-- firmware-pitch:Fender::Tone Master Pro ends -->

<!-- model-images:Fender::Tone Master Pro begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**Tone Master Pro powered-on near-top-down photograph**

[![Tone Master Pro powered-on near-top-down photograph](images/fender-tone-master-pro-top-420ff6392968.jpg)](images/fender-tone-master-pro-top-420ff6392968.jpg)

[Image source](https://www.thomann.de/de/fender_tone_master_pro.htm?type=manufacturer). Main display, scribble strips and footswitch rings are visibly illuminated. Small front-edge perspective remains; not an exact orthographic top-down view. Historical pictured preset is not proof that1.8.85 is installed.

**Tone Master Pro full rear connector photograph**

[![Tone Master Pro full rear connector photograph](images/fender-tone-master-pro-rear-698444a65c85.jpg)](images/fender-tone-master-pro-rear-698444a65c85.jpg)

[Image source](https://www.thomann.de/de/fender_tone_master_pro.htm?type=manufacturer). Shows mic/line and instrument inputs, four FX loops, XLR/jack Output1, Output2, AUX/phones, EXP1/2, toe switch, amp control, microSD, USB-C, DIN MIDI, power switch and IEC inlet. Printed40W is a chassis rating, not measured consumption.

</details>
<!-- model-images:Fender::Tone Master Pro ends -->


**Checked 2026-10-15. Guitar/bass multi-effects with a separate mic/line processing path; large footprint; no built-in expression.** This record distinguishes the original manual and product-page figures from later firmware changes. Unknowns are explicit, not inferred from a competing processor.

### Hardware, memory and loading

| Required field | Evidence-backed value / limitation |
|---|---|
| Memory / legacy Song assignment correction | **1.8.58,July15,2026:** fixes editing presets in Songs created before1.8 sometimes removing the preset from its assigned Song footswitch. Distinct from a blank scribble-strip readout;not evidence the stored preset itself was deleted. [Revision scope](#tone-master-pro--legacy-song-assignment-correction). |
| Expression / current firmware1.8 scope | [Manufacturer owner manual,printed24,34–36](https://www.fmicassets.com/Damroot/Original/10032/OM_2274900000_Tone-Master-Pro_EN.pdf),checked2026-11-06: **EXP Live Mode explicitly needs a Volume Pedal block in each preset**. Position recall is not a global assignment bypassing preset preparation. Five parameters/controller,five toe-controlled blocks,heel/toe values,five tapers andendpoint switchless bypass after≥300ms remain documented. Global EXP/CTRL lists polarity/toe-switch/amp-control options,not an independent analog master-volume target. Master knob output/headphone assignments are separate. Numeric volume range,bypass/tail/recorded-loop/USB coverage andexistence ofanother undocumented global target remain unverified. |
| Expression | No built-in pedal; **two 6.35 mm TRS expression inputs plus a separate toe-switch input**. External amp-control TRS switches up to two amplifier functions. [M4] |
| Expression / supported pedal wiring | Fender explicitly names **Mission SP1-TMP** compatibility on its [product page][P]. [Mission’s exact SP1-TMP page](https://missionengineering.com/shop/sp1-tmp-fender/) specifies **10kΩ linear,TRS tip-to-wiper** for expression and **TS latching** for its separate switch,connecting to TMP EXP and Toe Switch inputs. Checked2026-10-31 from indexed manufacturer text; direct Mission open exposed only a minimal shell. This documents that pedal combination,not full TMP resistance tolerance,other pedals’ compatibility,global assignment or a hardware test. Do not substitute SP1-L6H/SP1-ND wiring. |
| Expression / Dunlop exact-model option | **XPTMP** is explicitly designed forTone Master Pro,withvolume/wah parameter control andtoe-switch block on/off. Dunlop requires **oneTRS cable plusone standard instrument cable**. Its page doesnot specify potentiometer resistance,taper,wiper pinout orswitch contact behavior;the Mission SP1-TMP’s10kΩ/latching specifications mustnot be copied toXPTMP. Accessory only,not aprocessor offer orglobal-volume guarantee. [Own manufacturer](https://www.jimdunlop.com/dunlop-xp-series-expression-pedal-for-tmp/),checked2026-11-01;no hardware test. |
| Expression / host wiring and range conflict | Manufacturer-authored **firmware1.5 manual**,printedpp34,38,45: EXP1/2 use **¼-inch TRS,tip signal/ring power,linear taper**,with NORMAL(default)/REVERSE polarity. Rear-panel prose specifies **10k–500kΩ**,but the specification table says **1k–500kΩ**;retain both lower limits. Toe input is separate **¼-inch TS,latching(default) or momentary**. This extends the supported SP1-TMP evidence without certifying every pedal,current firmware or global volume assignment. [Original manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-10-31;manufacturer text only,not mirror FAQ. |
| Expression / assignment limits | Original firmware1.1.100 manual printedp22 allows **five parameter assignments per expression controller** and **five block on/off assignments per toe switch**. EXP1/2 are physical; EXP3/4 are MIDI sources. Heel/toe values are set per assignment; five tapers are **slower,slow,normal,fast,faster**. These are preset block assignments,not five global volume destinations or four analog EXP sockets. Numeric universal volume endpoints remain unverified. [Own manual p22](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=24) |
| Controls | **2 ordinary rotary encoders plus 10 rotary footswitch encoders / 10 footswitches / 0 separate front buttons**. Encoder pushes are not counted again; rear ground-lift, update, reset and power controls are separate. [M3,M4] |
| Memory / historical editing corrections | **1.6.48,2025-08-27:** fixes PAGE-footswitch saving breaking PAGE behavior,Base Preset amp controls following Scene settings during preset changes,and some4×12 British Alnico100 IRs failing toload. These are revision-specific fixes,not independent Scene chains orcurrent hardware failures. [Details](#tone-master-pro--historical-page-save-scene-and-ir-corrections). |
| Controls / assignment pages | Firmware **1.8.45 (2026-06-03)** adds a second footswitch-assignment page: **16 assignments per preset**, maximum **8 scenes**. These are paged functions,not16 physical switches or LCDs. Blank assignment switches can be held for assignment selection. New looper assignments operate the existing global looper,not another effect block. [Release notes][R],rechecked2026-10-31. |
| Display / meter andEQ labels | [1.8.58 interface corrections](#tone-master-pro--firmware-qualified-meter-and-eq-label-corrections) cover Seventy Sixer startup metering andEQ-5 Band5 labeling;not added displays orverified audio-algorithm changes. |
| Live / tuner and mixer controls | [Firmware-qualified strobe/exit policy and strip-level mixer readouts](#tone-master-pro--tuner-mode-and-encoder-operated-mixer-readouts); encoder control is separate from global analog expression. |
| Main display | **7-inch color touchscreen**. Resolution not established in checked primary text. [P,M3] |
| Auxiliary displays | **Ten dedicated LCD scribble strips, one per footswitch/rotary encoder**, confirmed by exact manufacturer page2026-10-31. Navigation/master readouts remain separate; do not count them as additional footswitches. Strip diagonals and color/touch properties unverified; LED ring colors are not LCD color specifications. [M3];[Current manufacturer](https://www.fender.com/products/tone-master-pro) |
| Display / Song labels and Gig View | [Firmware1.5 stage-navigation rules](#tone-master-pro--song-strip-labels-and-gig-view-source-details): LABEL+PRESET NAME orLABEL ONLY;Setlist Gig View uses far-left switches forSong−/+,not established individual preset−/+. Main-view simplification doesnot establish editing lockout. |
| Display / editing and brightness | **Firmware1.5 manual pp13,33:** up to six visible block parameters map to the middle six rotary footswitches,with values on their scribble strips;PAGE exposes more parameters. Preferences offers automatic ambient-light brightness and a slider covering touchscreen,strips and footswitch LEDs. Numeric range and independent per-strip adjustment unverified. [Manufacturer manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-10-31. |
| Controls / bank-versus-effect layout | **Same manual pp5,9,34:** default left pair selects banks of six,not an established sequential preset−/+ pair. Six-effect layout retains bank switches;eight-effect layout repurposes them as effects. Far-right MODE/LOOPER and TAP/TUNER remain. Later16-assignment paging does not add physical switches. |
| Dimensions / weight | **371 W ×261.6 D ×96.4 H mm;4 kg** on product page. Original manual gives261.4 mm depth: preserve0.2 mm discrepancy rather than use these as a precision drilling template. Large; plugs add clearance. [P,MS] |
| Editor / separate Windows audio-driver requirements | [Manufacturer Universal ASIO instructions](https://www.fmicassets.com/Damroot/Original/10062/RM_Fender-Universal-ASIO-Driver-Pro-Control_EN.pdf) explicitly name Tone Master Pro andlist **Windows10(x64)22H2+ orWindows11**. Driver is Windows-only;other supported OS need noinstallation ofthis driver. Hardware firmware updates do **not** automatically require driver updates. The [older Pro Control ASIO instructions](https://www.fmicassets.com/Damroot/Original/10045/Pro-Control-ASIO-Audio-Driver-Knowledgebase-Article.pdf) agree. Documents do notpin a driver release orcertify WindowsARM;these are distinct from editor minima. Current manufacturer product links **Universal ASIO5.72.0** separately from hardware firmware andPro Control. Checked2026-11-03;no driver downloaded,installed orrun. |
| Editor / App Store verification | **US Pro Control1.8.4: iOS/iPadOS15+**; [publisher listing and locale-cache qualification](#tone-master-pro--app-store-version-and-platform-reconciliation). App-store macOS10.15 wording differs from Fender desktop12.7; build equivalence unresolved. |
| Editor / iOS locale discrepancy | Checked **2026-11-03**: [US July15 release](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) specifies **iOS15+**, while [Japanese July15 release](https://jp-support.fender.com/hc/ja/articles/53331084071451-TONE-MASTER-PRO-ファームウェア-プロトコルのアップデート) still specifies **iOS13.1+**. Both identify firmware1.8.58 and desktop buildsMac1.8.4.9728/PC1.8.4.9733,so the Japanese figure cannot be explained solely as a June-release requirement. This is a current documentation discrepancy,not proof of iOS13.1 compatibility. Retain US15+ as the qualified planning minimum; [App Store follow-up](#tone-master-pro--app-store-version-and-platform-reconciliation) now corroborates iOS15 for the current US listing; installed version and current Indonesian-store availability remain unverified. No app downloaded or run. |
| Editor / developer App Store requirements | **Fender Digital,Pro Control1.8.4,July15:** listing requires **iOS15.0+/iPadOS15.0+**,corroborating US support rather than the Japanese13.1 wording. It also lists **macOS10.15+**,different from Fender’s separate desktop12.7+ requirement;package/installability is not a tested hardware-compatibility guarantee. Retain12.7+ as the qualified desktop planning minimum. [Developer listing](https://apps.apple.com/us/app/fender-pro-control/id1520261115),checked2026-11-03;no installation. |
| Editor / mobile revision fixes | Same developer history: **1.8.1,June3** adds1.8.x hardware-feature support andiPad portrait;**1.8.2,June15** fixes sign-in affecting cloud backup/restore andpartly off-screen iPad IR controls;**1.8.4,July15** lists sign-in/general fixes. These are app releases,not firmware builds orverified fixes on every device;do not transfer dates toAndroid. [Developer history](https://apps.apple.com/us/app/fender-pro-control/id1520261115). |
| Memory / microSD backups | **1.3.74,June3,2024:** up to **25 backups** stored locally on microSD;Backup/Restore under Settings→User Preferences. Fender says all microSD cards are supported,without a format/capacity list in this release entry. **Firmware1.5 manual printedp4** explicitly identifies local backup of **all presets,settings andIRs**;this narrows the earlier contents gap. **Firmware1.5 manual printedp39 specifies microSD/SDHC/SDXC with FAT32 or exFAT**;numeric capacity limits remain unstated. [Card-format scope](#tone-master-pro--documented-backup-card-formats). Recorded-loop audio,other unlisted libraries andcross-version restoration remain unverified. [Manufacturer-authored firmware1.5 manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-11-03;current1.8 equivalence not tested. The current US update instructions say downgrades are not officially supported and may require a factory reset erasing presets/settings. This is a documented backup facility,not25 extra preset slots. [Manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates),checked2026-11-01;no backup,reset orupdate performed. |
| Memory / Scenes and shared Song edits | Manufacturer-authored **firmware1.5 manual pp20–21,25–29**: Scenes share block order/routing;adding a block enables it inall Scenes. Disabling **Scene Edit** resets that block’s parameters to the base preset;blocks with Scene Edit disabled share later parameter edits. Replacement then affects all Scenes butretains their bypass states. Save includes all Scenes andrecalls the selected Scene. **200 Songs;50 Setlists,up to99 Songs each** are separate from504 preset locations. Saving a reused preset affects every use;editing a shared Song affects every Setlist use. Unsaved-preset departure has noautomatic save prompt. Historical documentation,not current1.8 certification ordevice test. [Original manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-11-03;mirror-generated FAQ excluded. |
| Memory / separate factory and cloud collections | **Firmware1.5 manual, printedp6:** My Presets has **504 editable locations**, initially containing factory duplicates. The separate, unnumbered Factory Presets collection cannot be permanently changed or deleted; edits save to My Presets. **Up to100 cloud presets** can be downloaded through Pro Control with a Fender Connect account and edited into My Presets. This is not a verified604-location user pool or a factory-filled count. Current1.8 equivalence remains unverified. [Original manufacturer-manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual), checked2026-11-03; host FAQs excluded. |
| Presets | **504 user-created locations** in the original manual; factory collection is separate, current factory-filled count unverified. Do not interpret the marketing's over500 as500 factory+500 user. [M8] |
| Looper / routing and continuity | Original1.1.100 manual printedp28 confirms loop playback continues across presets; looper parameters save globally. Dedicated loop-volume switches adjust in **0.5dB steps**. **Firmware1.2.56,2024-02-15** adds **Pre/Post placement in the instrument path**,toggled by holding the top-right POSITION switch in Looper Mode. Consequently,do not assume one fixed position relative to a preset Volume block. Existing1.7.53 three-minute extension supersedes the original one-minute limit. [Own manual p28](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=30);[Release history][R] |
| Expression / digital master-control distinction | **1.2.56** adds MIDI CC support for Master Volume and looper commands, plus switchless bypass for EXP assignments. These are separate capabilities; they do not establish direct analog EXP→global Master Volume,its endpoints or headphone/loop attenuation. Current device behavior and exact CC mapping remain untested. [Release history][R] |
| Processing / versioned delay-time ranges | **Firmware 1.6.34, May 14, 2025:** Digital Delay, Echo Filter, Stereo Echo Filter and Ping Pong extend to **1–2000 ms**; Dynamic Delay and Studio Delay to **30–2000 ms**. These six named models retain different minimum times; the figures do not establish every delay’s range, tempo-division limits or pitch-tracking behavior. [Manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), checked **2026-11-05**. |
| Processing / simultaneous limit | Reorderable amp/cab/effect blocks, serial/parallel and instrument/mic routing templates; DSP-dependent. **Exact current numerical block ceiling remains unverified**. Original manual allows up to two IR blocks; current firmware-specific exceptions require confirmation. [M11,M12] |
| Categories and counts | Original six groups were Stompbox,Modulation,Delay,Reverb,Dynamics+EQ,Filter+Pitch. Firmware1.7 separates Dynamics/EQ/Filter/Pitch and adds Synth. Current complete per-category totals remain untranscribed; older product100+ is historical;current overview says **over200**,while its detailed Effects field still says over100. Neither is an audited category census. [Current product][P],checked2026-10-31. [M11,R] |
| Category choices /1.8.45 additions | Manufacturer release table: **Stompbox6**—Lightyear Overdrive,Pinions Overdrive,Runes Bass Overdrive,Integrator Boost,Grunt Boost,Rockbox100; **Modulation1**—Step Tremolo; **Delay2**—Step Filter Delay,Prismatic Delay; **Reverb3**—Cirrostratus Reverb,Cirrostratus Synthverb,Spectral Reverb; **Dynamics1**—Seventy Sixer Compressor; **Filter1**—Step Filter; **Pitch1**—Pitch Sequencer. **6+1+2+3+1+1+1=15 additions**,not total category counts or simultaneous blocks. No extra Synth-category addition is listed;Synthverb remains Reverb. [Official1.8.45 notes][R],checked2026-10-31. |
| Processing / envelope and reverb control revisions | **1.6.48 (August27,2025)** improves Slow Attack retrigger behavior andfixes Shimmer Reverb Damping control; **1.8.45 (June3,2026)** adjusts Filtron Gain-control sensitivity for guitar/bass response. These are algorithm/control changes,not new models,physical knobs ormeasured pitch tracking. [Exact release qualifications](#tone-master-pro--envelope-and-reverb-control-revisions). |
| Processing / creative1.8 roles | [Manufacturer descriptions](#tone-master-pro--18-pitched-delay-reverb-and-sequencing-roles) distinguish Prismatic pitched delay,Spectral pitch-shifted reverb,Cirrostratus Synthverb andPitch Sequencer. Sequencer freeze language doesnot establish buffer architecture orpolyphonic tracking. |
| Synth | **Yes: Aethon Polysynth,Cerberus Polysynth,Wavemorph Polysynth**, introduced in1.7.53. Later Cirrostratus Synthverb is separately a reverb algorithm, not an additional verified general synthesizer. [R] |
| Pitch / Virtual Capo | [Firmware 1.8.87](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) fixes the previous public beta’s one-semitone error at +1 through +12. The polyphonic ±12-semitone algorithm was rebuilt in 1.8.85. The earlier 1.4 controls are historical. [revision-qualified details](#tone-master-pro--virtual-capo-polyphony-and-tracking-trade-offs). Synth tracking remains separate. |
| Pitch / special additions1.6.34 | [22 named release additions](#tone-master-pro--missing-1634-effect-inventory-and-cab-boundary), including PolyVoice Pitch Shifter, Polygon Octave Shifter and Granular Arpeggiator. Names do not establish synth-input polyphony. |
| Electric-to-acoustic simulation | **Not established**. Acoustasonic preamp is documented for piezo-equipped electric/acoustic instruments; this alone does not prove an electric-to-acoustic simulator. [G] |
| IR / cabinet positioning | [Firmware1.5 matrix](#tone-master-pro--cabinet-microphone-position-selection):32 placements fromfour speaker positions×eight distances,plus on/off-axis selection. These are IR variations,not32 cabinets,extra processing blocks oruser slots;current1.8 equivalence unverified. |
| IR loading | Third-party speaker IR import through Pro Control; older manufacturer headline6000+ factory cabinet/microphone-position IRs;current feature list says **over20,000**,while its highlight still says6000. Keep the same-page conflict explicit. Exact user-file slot capacity and current accepted file/sample limits remain unverified. Factory IR combinations are not6000 different effect algorithms. [P,M12] |
| IR / firmware1.5 routing and parameters | Manufacturer manual printedp12 confirms **up to two IR blocks after analog Loop2**,with Speaker Impedance Curve,Level,Low-Cut,High-Cut and Bypass. Impedance-curve selection changes amp-model interaction;it is distinct from loading an amp capture. User-file slot capacity,formats,sample rates/lengths and current1.8 equivalence remain unverified. [Original firmware1.5 manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-10-31. |
| Audio / conversion and external tempo | [Firmware1.5 converter/USB-rate distinction and MIDI-clock precedence](#tone-master-pro--conversion-rate-and-external-clock-precedence); USB clock options do not establish IR import formats or additional processing blocks. |
| USB / dry-recording fader taps | [Firmware1.5 manual pp36–37](#tone-master-pro--dry-usb-prepost-fader-boundary): USB3/4 dry feeds offer PRE(default), unaffected by the corresponding mixer fader, or POST, affected by it. This doesnot establish EXP control of that fader; reamp mode disables outgoing dry3/4. |
| USB / analog-loop boundary | Same manual printedpp34,37: reamp playback enters digital processing and **bypasses analog Loops1/2**,while physical instrument/mic inputs are muted. Power cycling returns to standard recording mode. This does not establish global expression attenuation of USB returns or recorded loops. |
| I/O / loop connector distinction | [Exact-model loop specifications](#tone-master-pro--balanced-mono-loops-versus-stereo-pairing): Loops1/2 unbalanced;Loops3/4 balanced mono TRS,paired for stereo. TRS here is not one stereo loop connector. Analog1/2 versus movable3/4 routing remains separately qualified. |
| I/O / published input ratings | Current product:instrument maximum **5.6V,or2.8V with pad off**;line input **1MΩ,7.8V balanced/4.5V unbalanced**;mic preamp **1.8kΩ balanced,4.7V maximum**;AUX **10kΩ,2.4V maximum**. Effect-loop impedance10kΩ. Voltage labels do not specify peak/RMS here;do not convert them into assumed dBu ratings. [P],checked2026-10-31. |
| I/O / global EQ output scope | [Manufacturer firmware1.5 manual, printedp35](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual), checked2026-11-03: **ten-band graphic EQ** plus level adjustment; Output Select applies it to **Output1 and/or Output2**. The passage does not independently establish headphone or USB EQ coverage. These system EQ controls do not assign analog expression to global volume. Current1.8 equivalence untested. |
| Memory / global EQ profiles and retention | Same printedpp33,35: **Flat,High Cut,Low Cut** supplied EQ profiles and **four named user EQ-profile locations**. **Retain Global EQ defaults Off**, returning EQ to flat after power-off/on; On retains its settings. Saving a profile and retaining the active system EQ are distinct operations. Four EQ memories are not additional whole-rig presets or evidence of pedal-position recall. No save, reset or power-cycle test performed. |
| I/O / backing-source mixer routing | **Firmware1.5 manual,printedpp36,38:** AUX andBluetooth audio can each be sent to **headphones,Out1,Out2 andUSB1/2** through separate mixer buttons. AUX source volume is controlled bythe external device. These routing controls do not establish that preset Volume blocks attenuate these feeds. [Original manufacturer-manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),checked2026-11-01. |
| I/O / output isolation andphones | Same manual:each mixer fader has **Mute**;Solo mutes other outputs,andadditional Solo selections add outputs back. Headphones follow Master bydefault,withtheir own mixer fader available. Master-assign buttons link Out1/Out2/phones faders onlywhen enabled. This is mixer/hand-control scope,not direct analog EXP→global master orverified loop/tail attenuation. Current1.8 behavior untested;no device operation. |
| I/O / MIDI command sequencing | **Firmware 1.6.48, August 27, 2025:** Fender fixes preset/Scene MIDI not consistently sending **Program Change before Control Change**. This qualifies outbound command sequencing, not incoming MIDI priority, bidirectional state feedback, added message capacity or a measured current defect. [Manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), checked **2026-11-05**. Installed behavior remains untested. |
| I/O / line output ratings | Out1 maxima:**12V line/3.9V instrument balanced;6.1V line/2.8V instrument unbalanced**. Out2:**4.7V line/2.8V instrument**. Out1 impedance:**200Ω line;290Ω balanced/400Ω unbalanced instrument**;Out2 **170Ω**. Manufacturer notation retained;these are not expression-control endpoints or headphone power ratings. [P],checked2026-10-31. |
| Live /1.8.58 known issues | **July15,2026 release notes:** Rocket Man adds subtle signal-chain noise;Nashville Overdrive can produce low-level artifacts with guitar volume lowered;SWR Redhead can thump when using Turbo;Rock-Bottom400 can click while toggling Mid-Contour/Hi-boost during playing. These are manufacturer-listed issues for that release,not measured severity,all-unit failure claims orproof they persist in later firmware. [Own release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates),checked2026-10-31. |
| NAM / captures | Native NAM, NAM conversion and user amp-capture loading/creation **not established** by the checked manufacturer documentation. Factory cabinet IR capture is not onboard amp-capture functionality. [Recent NAM A2 report remains a pending lead](#tone-master-pro--nam-a2-report-awaiting-primary-verification);no shipped capability is added here. |

### I/O, power and software

One6.35 mm instrument input; one balanced XLR/6.35 mm combo mic/line input with **48 V phantom on XLR only**;3.5 mm aux; Output1 has two XLR and two balanced6.35 mm outs; independently assignable Output2 has two balanced6.35 mm outs; dedicated6.35 mm stereo headphones. Current product prints headphone working load **33Ω×2,minimum16Ω×2**,maximum output **110mW×2**;the load at that maximum is unstated. These are load/output ratings,not headphone source impedance or verified EXP attenuation. [P,M4],rechecked2026-10-31.

Four send/return pairs: **loops1/2 are fixed analog pre-conversion loops**, useful for input-sensitive fuzz pedals; loops3/4 can be positioned in the digital path and paired for stereo. Firmware1.7 permits loops3/4 in the mic/line path. Separate five-pin MIDI IN/OUT-THRU,USB-C,microSD,expression/toe/amp control and IEC mains inlet. MicroSD backup support and MIDI over USB were added after the old manual, so its future-expansion wording is not a current limitation. [M4,M12,R]

**Power: universal100–240 V AC,50/60 Hz,40 W**, supplied IEC cable; no DC pedal-adapter polarity applies. Regional store120V/230V labels are not a substitute for the manufacturer's universal input specification. Internal battery and USB-powered operation are not documented. [MS,M4]

**Pro Control full editor: Windows 10 x64 22H2 / Windows 11, macOS 12.7+, iOS 15+, Android 8 arm64-v8a+.** [Fender’s November 23 release](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) lists Mac 1.8.11.10267 and Windows 1.8.11.10280. The [App Store](https://apps.apple.com/us/app/fender-pro-control/id1520261115) and [Google Play](https://play.google.com/store/apps/details?hl=en_AU&id=com.fender.stompapp) confirm Bluetooth preset editing on iPhone, iPad and Android. The July 15, 2026 firmware 1.8.58 entry lists older builds of Mac 1.8.4.9728 and PC 1.8.4.9733. The June 3 entry listed iOS 13.1+; retain that as historical compatibility, not the current minimum. Mobile editing is documented, not merely Bluetooth audio. Linux editor remains unverified. Firmware and app release generation must match. [R,J]

**USB4-in/4-out**, standard dry/processed recording and reamping; internal44.1 kHz, project synchronization44.1/48/88.2/96 kHz. In standard mode computer-return3/4 are disabled; reamp mode enables them for instrument/mic reamping and mutes the physical inputs. Windows ASIO driver is separate from the editor. [P,M35,R]

### Firmware and stage/practice distinctions

An earlier English retrieval started with **1.8.45,2026-06-03**, while the Japanese page documented **1.8.58,2026-07-15**. Rechecked **2026-11-01**: the [US English page](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) heads with **1.8.58,July15,2026**, but the [UK English page](https://support.fender.com/hc/en-gb/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) still heads with **1.8.45,June3,2026**. Thus the current difference is locale-specific as well as retrieval-dependent. Keep exact locale and release date with each claim; the UK headline does not supersede the newer US/Japanese evidence. The newer release renames FBE/Freeman models to Forge; old guide names are not additional models. [R,J]

**Looper expanded from the product page's60 seconds to three minutes in1.7.53.** Three polysynths and MIDI-over-USB support were added in that same release. The June2026 update adds8 amps,8 cabinets and15 effects; these are update increments, not the complete library and not to be added again to an updated model list. Scene/snapshot functions, songs/setlists,tuner and delay/reverb spillover are documented; no measured global latency is asserted. [R,J,P]

### IDR price evidence

| Class | Amount | Source and qualification |
|---|---:|---|
| Retail indexed hardware ask | **Rp33.585.000** | [Seven Stereo,shop16879370/item21195037830](https://shopee.co.id/Fender-Tone-Master-Pro-Multi-effects-Guitar-Processor-Tonemaster-i.16879370.21195037830). Cached July delivery text; not checkout-confirmed stock or condition. Follow-up2026-11-04:direct page now readable,four-day cache,sameRp33.585.000;relative next-day delivery is not current-stock confirmation. |
| Separate indexed hardware ask | **Rp33.585.000** | [shop1408254222/item27020240400](https://shopee.co.id/Fender-Tone-Master-Pro-Multi-effects-Guitar-Processor-tonemaster-Multi-FX-Efek-Gitar-Elektrik-Electric-Listrik-i.1408254222.27020240400). Cached October8–9 text; direct reopening failed. Follow-up2026-11-04:four-week search snapshot identifies **SEVEN STEREO Malang,Kota Malang** atsameRp33.585.000;direct page still inaccessible. Distinct shop ID fromBandung;no shared stock/bundle inferred. |
| Additional condition-unverified hardware ask,checked2026-10-31 | **Rp41.360.000** | [GH MUSIC STORE,shop71552895/item40320736069](https://shopee.co.id/FENDER-Tone-Master-Pro-Multi-effects-Guitar-Processor-Efek-Gitar-i.71552895.40320736069),Kota Tangerang Selatan. Exact processor title; search and direct page agree on two-month-old cache. Current stock,condition,variant,bundle,accessories,warranty region and delivered total unknown. Relative four-hour delivery and late-delivery compensation do not authenticate availability or reduce the product price. |
| Indonesian retailer,UK-plug variant;conflicting cached observations,checked2026-11-01 | **Rp33.585.000 opened;Rp34.145.000 /Rp37.600.000 search-only** | [Swee Lee Indonesia](https://www.sweelee.co.id/products/fender-tone-master-pro-multi-effects-guitar-processor-uk-plug),product code **F03-227-4904-000**. Opened two-year-old snapshot quotesRp33.585.000,tax/shipping included,but mixes available wording with waitlist andexplicit no-stock text. Indonesian search result,four-month cache,quotesRp34.145.000;[English-path search](https://www.sweelee.co.id/en/products/fender-tone-master-pro-multi-effects-guitar-processor-uk-plug),two-day cache,quotesRp37.600.000 butdirect opening fails. Separate snapshots,not a verified price increase,live range orcurrent availability. Exact new/used condition,firmware,bundle beyond namedUKplug,warranty region,dispatch location andcheckout total remain unverified;no voucher deducted. Non-Shopee evidence;older exact Shopee offers remain independent. |
| Non-Shopee EU-plug retail offer; condition unverified | **Rp31.960.000 indexed** | [Swee Lee Indonesia exact EU-plug title](https://www.sweelee.co.id/en/products/fender-tone-master-pro-multi-effects-guitar-processor-eu-plug), checked **2026-11-03**. Month-old search snapshot says tax included, online/store availability at Pondok Indah and Surabaya; direct opening fails. Cached availability is not verified present stock. Crossed Rp37.600.000 and15% banner are not independently validated savings. Listed standard delivery is free/5–6 days, same-day Rp50.000, subject to checkout. Condition, selected hardware/bundle, warranty/import region and delivered total remain unverified. Do not transfer UK-plug offer details or infer input voltage from plug type. |
| Non-Shopee linked retail ask; condition unverified | **Rp29.000.000** | [Queen Music homepage](https://queen-music.com/) links [Guitar Multi Efek Fender Tone Master Pro](https://queen-music.com/guitar-multi-efek-fender-tone-master-pro). Checked **2026-11-04**: opened homepage reports today’s crawl and shows this ask with crossed Rp34.145.000; search cache is three weeks old. Product detail returned cache miss. Homepage shop address is Surakarta, not confirmed dispatch origin. “New”/“Sale” badges do not independently establish item condition or validated savings. Selected variant, plug/input-voltage region, bundle, accessories, stock, firmware, warranty, vouchers, tax, shipping and checkout total remain unknown. No Shopee offer, verified new/used range or live availability is inferred. |
| Condition-verified used offer | **?** | No verified used-price evidence obtained |

Neither a seller name nor cached delivery text authenticates a shop, confirms accessories/regional warranty, or supplies a current delivered-price range. No percentage-of-new used estimate or currency conversion is used.

### Sources and inspection limits

[P] [Fender product and specifications](https://www.fender.com/products/tone-master-pro).
[R] [Official English firmware/app release history](https://support.fender.com/hc/en-gb/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates).
[J] [Official Japanese firmware/app history](https://jp-support.fender.com/hc/ja/articles/53331084071451-TONE-MASTER-PRO-%E3%83%95%E3%82%A1%E3%83%BC%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2-%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB%E3%81%AE%E3%82%A2%E3%83%83%E3%83%97%E3%83%87%E3%83%BC%E3%83%88).

Supplementary original **Fender Owner's Manual firmware1.1.100**, not the host site's generated FAQ: [M3 controls,printedp.3](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=5); [M4 rear panel,printedp.4](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=6); [M8 memory,printedp.8](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=10); [M11 block types](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=13); [M12 loop/IR operation](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=14); [M35 USB](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=37); [MS original specifications](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=45).

[G] [Original Fender model guide1.2.55 text](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26), Acoustasonic description. Firmware updates above supersede old feature omissions. Official linked PDFs and mirror PDF downloads failed to open; original manufacturer text was read via HTML, **not a successful PDF visual inspection**. Remaining gaps include current category inventory/block ceiling,IR capacities/formats,auxiliary display specifications and condition-verified used pricing.

### Tone Master Pro — expression-volume scope (2026-10-28)

Official [release history](https://support.fender.com/hc/en-gb/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), v1.3.74 dated June 3, 2024, introduces EXP Live Mode: it reads physical pedal position on preset changes, **requiring a Volume Pedal block in each preset**. This documented method fails the no-individual-preset-editing requirement; an independent global analog-volume assignment remains unverified. The same release documents mono/stereo Volume Pedal operation and a fix for full muting at 0%; this does not prove every output or recorded loop is attenuated.

[Original firmware1.1.100 manual, printed p22](https://www.manualslib.com/manual/3210098/Fender-Tone-Master-Pro.html?page=24) assigns EXP to blocks/parameters in preset view, with heel/toe values and five tapers; numeric volume endpoints are not certified here. Position in the signal chain, block bypass and routing matter; headphone, delay/reverb-tail and recorded-loop coverage remain unverified. Existing dedicated headphones and two TRS EXP inputs remain distinct from MIDI control. Current controller resistance/pinout and onboard sequential preset down/up are not newly verified. Existing 371W×261.6Dmm footprint fails both preferred limits; preserve the older manual’s261.4D discrepancy. No hardware test or firmware installation performed.

### Tone Master Pro — current support and strip behavior, 2026-10-31

[Current official English release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) now heads with **1.8.58,July15,2026**. This supersedes the earlier retrieval’s English/ Japanese headline discrepancy without erasing that dated observation.

| Field | Manufacturer qualification |
|---|---|
| Display / historical strip fixes | **1.7.75,January28,2026** records fixes for blank strips when selecting Setlist Mode in Pro Control or Preset View within a Setlist, and incorrect strip view after exiting DAW Mode. These are release-note claims,not tested hardware behavior or extra physical displays. |
| Editor / July 2026 requirements | The July 15 entry lists Pro Control **Mac1.8.4.9728 / PC1.8.4.9733**,macOS12.7+,Windows10x64 22H2+/11,**iOS15+**,Android8+arm64-v8a. The June entry’s iOS13.1+ remains historical. Firmware/app release generations must match; no software installed. |

### Tone Master Pro — current product-page count conflicts

Checked **2026-10-31**. [Own product page][P] now features over200 amp/effect models,over20,000 factory IRs,and a three-minute stereo looper. Its detailed specifications/highlights still say over100 models,6000 factory IRs and60seconds stereo. Preserve both presentations:release1.7.53 independently documents the looper extension;none of these promotional totals resolves the current category census,user IR capacity or installed firmware. Exact Shopee used-hardware search produced no qualified new evidence;older asks retain their original condition/access limits.

### Tone Master Pro — named 1.7 additions and later live-behavior fixes

Checked2026-10-31 against [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). These are version-specific additions,not full-library totals or simultaneous slots.

| Field | Manufacturer evidence / qualification |
|---|---|
| Category choices /1.7.53 additions | **December3,2025:23 effects**. Stompbox4:SDD-Boost,XO Boost,Sapphire Drive,Namaste Drive. Delay7:Stereo Digital Delay,Digital Hold Delay,Stereo Digital Hold Delay,Echelon Delay,Stereo Echelon Delay,Prime Delay,Stereo Prime Delay. Reverb4:Vast Convolution Chamber,Ethereal Convolution Hall,Retrograde Convolution Hall,Alkaline Convolution Plate. EQ5:EQ-5 Parametric EQ,Low/High Cut Filter,High Cut Filter,Low Cut Filter,Notch Filter. Synth3:Aethon Polysynth,Cerberus Polysynth,Wavemorph Polysynth. **4+7+4+5+3=23**;do not add again to an updated guide inventory. [Release notes](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). |
| Live /1.8.58 qualifications | **July15,2026:** bass-model normalization makes Super Bassman Vintage,Rampage Blueline and ’66 Flip-Top louder;existing presets may need level adjustment. Notes also report fixes for Undo not always clearing overdubs and1-Shot omitting overdubs. These are manufacturer claims,not hardware tests. Pro Control gains the Seamless Tap Tempo Delay option underGlobal Settings→Preferences;this is not preset-change spillover. [Release notes](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). |

Current guide-H category census remains unresolved:manufacturer PDF reader reports unsupported content type;third-party168-effect claims are not adopted as verified counts. No downloads,updates ordevice operations.

### Tone Master Pro — LCD brightness, layouts and scene-count basis

Checked **2026-10-31** against the [manufacturer-authored firmware1.5 manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),printedpp3,20–21,33–36. Its exact-model cover,controls,504-preset architecture andrear connections match the earlier manual;firmware1.5 includes later scene/backup behavior. Only original document text is used,not generated FAQs. Current1.8 equivalence remains unverified.

| Field | Revision-qualified evidence |
|---|---|
| Display / brightness | Automatic brightness follows ambient light;the manual slider adjusts touchscreen,scribble strips andfootswitch LEDs. Independent per-strip adjustment andnumeric range are not specified here. P3 also names strips above Navigation andMaster controls;their technology/physical count is not inferred as additional footswitch LCDs. |
| Controls / effect layout | Six-effect layout retains left-side bank up/down;eight-effect layout reassigns those two switches to effects. FS MODE/LOOPER andTAP/TUNER remain available. These are bank controls,not a verified dedicated sequential preset−/+ pair. |
| Memory / scene counting | **Eight assigned scenes plus base preset = nine states**. Scenes share blocks,order androuting;storing with a scene active recalls that scene. This does not add preset locations orphysical displays. |
| Controls / master versus expression | Mixer independently assigns headphones,Output1 andOutput2 to the hand-operated Master knob. That feature does not establish global external-expression volume assignment. |

Current model-guide-H census remains unresolved;the reader again rejected its content type. No local download orhardware operation.

### Tone Master Pro — switchless bypass and USB level boundaries

Checked **2026-10-31** in [manufacturer firmware1.5 manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),printedpp24,36–37;original document text,not generated FAQ. Current1.8 equivalence remains unverified.

| Field | Revision-qualified distinction |
|---|---|
| Expression / switchless bypass | Options are Off,heel-down or toe-down. Leaving the selected position engages assigned blocks;remaining there for **300ms or longer** bypasses them. This is separate from continuous parameter values andEXP Live Mode,which still requires a Volume Pedal block per preset. Numeric attenuation endpoints remain unresolved. |
| USB / standard recording routes | To computer:**1/2 processed stereo**,instrument,mic/line or their sum according to routing;**3 dry instrument;4 dry mic/line**. From computer:**1/2 monitoring** can route to Out1,Out2 orheadphones;3/4disabled. Direction is explicit,not physical port numbering. |
| USB / dry-feed level | Mixer **PRE(default)** sends USB3/4 before faders;**POST** follows their faders. These are dry-feed mixer controls,not proof of EXP attenuation of recording,monitor playback,headphones,tails orloops. |

No download ordevice operation. IR import formats/slot capacity andcurrent full-category census remain unresolved.

### Tone Master Pro — looper assignments and DAW transport

Checked **2026-10-31** against [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). Revision-qualified instructions,not a hardware test.

| Field | Documented behavior / qualification |
|---|---|
| Looper /1.8.45 foot assignments | **June3,2026:** EZ Looper cycles Record/Play/Overdub;double-tap stops. Separate Play/Stop andRecord/Overdub assignments andindividual Reverse,Half-Speed,Undo are available. These operate the existing global looper,not additional blocks. Tuner exit on preset change is separately configurable underGlobal Settings→Footswitch. |
| USB /1.7.69 DAW control | **January13,2026:** hold FS MODE+TAP two seconds for DAW Mode with **Fender Studio Pro8.0**. Functions:Play,Stop,Record,Return-to-Zero,Loop,Click,Punch,Pre-Roll. This is documented DAW integration,not compatibility certification for every DAW ornew standalone looper capacity. |

Fender’s [Ireland product Downloads](https://ie.fender.com/products/tone-master-pro?variant=50608278241567) directly links [Model GuideH](https://www.fmicassets.com/Damroot/Original/10146/OM_2274900000_Tone-Master-Pro-Model-Guide-H_EN.pdf),corroborating manufacturer provenance beyond the earlier community lead. The reader still rejects its document/pdf content type;full current category census remains unfinished. No download,installation ordevice operation.

### Tone Master Pro — historical Dynamics/EQ and Filter/Pitch census

Checked **2026-10-31** in the [manufacturer Model Guide reproduction](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26),**firmware1.2.55,RevB,PN7729032000,©2024**. Cover,title,model descriptions andmanufacturer imprint establish original-document identity;site-generated material excluded.

| Historical category | Complete named choices in that section |
|---|---|
| Categories / Dynamics+EQ,pp58–64 | **13:** Dynamic Compressor;Pedal Comp;Simple Compressor;Studio Compressor;Sustain;EQ3 Parametric;EQ5 Graphic;EQ7 Graphic;Metal Gate;Noise Gate;Simple Gate;Volume Pedal;Auto Swell. |
| Categories / Filter+Pitch,pp65–68 | **8:** Custom Wah;Teardrop Wah;Vocal Wah;Chromatic Pitch Shifter;Diatonic Pitch Shifter;Feedback Generator;Pedal Detune;Pedal Shifter. |
| Processing / historical pitch limits | Chromatic spans **−2…+2octaves**,best with single notes. Diatonic offers **22 intervals,12 keys,nine scales**,also described as best with single notes. Pedal Shifter has10 interval choices;Pedal Detune hasShallow/Deep modes. Modes/intervals are not additional algorithms. |

These are complete **sections of the older guide**,not the current nine-category library or a full older-guide census. Later category separation/additions remain independently dated;do not add update increments to these lists to invent current totals. Volume Pedal is a block,not proof ofglobal all-preset assignment. Current IR formats/capacity remain unknown. No download orhardware test.

### Tone Master Pro — complete historical effect-section totals

Checked **2026-10-31**, [manufacturer Model Guide1.2.55,RevB](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26),printedpp22–68. Every named entry in all six effect sections was read;original-document identity is qualified above.

| Historical section | Named entries | Printed pages |
|---|---:|---|
| Stompbox |21|22–32|
| Modulation |21|33–43|
| Delay |14|44–50|
| Reverb |14|51–57|
| Dynamics+EQ |13|58–64|
| Filter+Pitch |8|65–68|

| Field | Census / qualification |
|---|---|
| Categories / historical effect total | **21+21+14+14+13+8=91 named effects** in this guide,excluding amp/cabinet/microphone sections. Separate mono/stereo andsilicon/germanium entries count as listed;internal mode choices do not. This is a document census,not current installed inventory or simultaneous capacity. |
| Categories / historical Delay names | Autoswell Delay;Digital Delay Mono;Dynamic Delay;Echo Filter Mono;Echo Filter Stereo;Memory Delay;Stereo Memory Delay;Ping Pong Delay;Reverse Delay;Space Delay;Stereo Space Delay;Tape Echo;Stereo Tape Echo;Studio Delay. |
| Processing / convolution limit | The guide allows **one convolution reverb at a time**,whether standalone or included in a combo-amp model. This is a specific historical DSP restriction,not a one-reverb orone-effect ceiling. Current equivalence remains unverified. |

Later renamed models,split categories andfirmware additions remain separately documented. Do not add later update increments mechanically to91. Current GuideH census,IR-file limits andglobal volume gaps remain open. No download ordevice test.

### Tone Master Pro — historical cabinet and microphone census

Checked **2026-10-31**, [manufacturer Model Guide1.2.55,RevB](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26),printedpp15–21,69;original-document identity established above.

| Cabinet layout | Count | Complete historical choices |
|---|---:|---|
| 1×10 |1|’65 Princeton C10R|
| 1×12 |6|’65 Deluxe C12K;’65 Deluxe Creamback;Bassbreaker;Blues Junior A-Type;Blues Junior LTD C12N;Mega EV|
| 2×12 |7|’65 Twin C12K;’65 Twin Creamback;Vibro-King V30;UK30 Greenback;UK30 Alnico Blue;JC;British Jubilee|
| 3×10 |1|Vibro-King|
| 4×10 |2|’59 Bassman;’65 Super Reverb|
| 4×12 |10|British Blackback;British Greenback;British T75;British Jubilee V30;EVH5150IIIS;Freeman V30;Mega Shadow;Mega V30;Uber T75;Uber V30|

| Field | Census / qualification |
|---|---|
| Categories / historical cabinet total | **1+6+7+1+2+10=27 cabinet collections**. These are named cabinet choices,not27 individual IR files oruser-import slots. |
| IR / historical microphones | **Seven:** Condenser C414,Condenser M23,Dynamic MD421,Ribbon R121,Dynamic RE20,Dynamic SM7B,Dynamic SM57. Microphone selection is not another effect block. |

“Freeman” is retained as this guide’s name;later Forge renaming does not create an extra model. Counts do not replace current6000/20,000capture claims or establish current cabinet totals,userIR limits orinstalled contents. No downloads orhardware test.

### Tone Master Pro — historical amplifier-description census

Checked **2026-10-31** in the [manufacturer Model Guide 1.2.55, Rev B](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26), printed pp2–14. Original-document identity is established above.

| Guide section | Named descriptions | Complete entries |
|---|---:|---|
| Combo amps, pp2–7 |12|Fender ’59 Bassman; ’65 Princeton Reverb; ’65 Deluxe Reverb; ’65 Twin Reverb; ’65 Super Reverb; Vibro-King; Blues Junior; Bassbreaker; UK30 Normal; UK30 Brilliant; JC Clean; Marksman CH1|
| Half stacks, pp8–13 |12|British Plexi; British800; British Jubilee Clean; British Jubilee Rhythm; British Jubilee Lead; FBE100; EVH5150IIIS6L6 Green; Blue; Red; Marksman CH2; Double Wreck; Uber|
| Head-only preamps, p14 |3|Studio Preamp; Tube Preamp; Fender Acoustasonic|

| Field | Counting boundary |
|---|---|
| Categories / historical amp descriptions | **12+12+3=27 named descriptions**, not an exact selectable-version count. Bassbreaker’s description specifies three versions: low, medium and high gain. Combo/half-stack models also have head-only versions. Paired cabinets and alternate presentations are not automatically additional independent amp algorithms. |

Retain historical FBE100 naming; later Forge renaming is separately documented. This does not establish current amp totals, concurrency or installed contents. No downloads or hardware test.

### Tone Master Pro — remaining historical named effect lists

Checked **2026-10-31**, [manufacturer Model Guide 1.2.55, Rev B](https://manuals.plus/m/d661a03ee5f2fdaec47d00be1862b903155245a8345018b802c063be4985be26). These complete the named lists behind the historical census, not current firmware coverage.

| Category / pages | Complete historical choices |
|---|---|
| Categories / Stompbox (21), pp22–32 | Boost; Ranger Boost; Blues Maker; Royal Tone; Enchanter; Greenbox; Mythic Drive; Nashville Overdrive; Tube OD; Orangebox; Hardclip Distortion; Maximus Drive; Pugilist Distortion; Rodent; Big Green Fuzz; Big Horn Fuzz; Round Fuzz (Germanium); Round Fuzz (Silicon); Vari Fuzz; Octave Fuzz; Octobot. |
| Categories / Modulation (21), pp33–43 | Tube Bias Tremolo; Harmonic Tremolo; Optical Tremolo; Tremolo; JC Chorus; JC Vibrato; Vibratone; Universe Vibe; Rotary Speaker 122; Rotary Speaker 147; Flanger Mono; Flanger Stereo; ’70s Flanger; Electric Flanger; Phaser 90; Phaser; Chorus Mono; Chorus Stereo; 3D Chorus; Tripledouble Chorus; Orbit Stereo Panner. |
| Categories / Reverb (14), pp51–57 | ’63 Spring Reverb; ’63 Spring Reverb Convolution; ’65 Spring Reverb; ’65 Spring Reverb Convolution; Large Hall Reverb; Small Hall Reverb; Large Plate Reverb; Large Room Reverb; Modulated Large Hall Reverb; Modulated Small Hall Reverb; Cloud Reverb; Celestial Reverb; Nebula Reverb; Shimmer Reverb. |

Together with the earlier Delay, Dynamics+EQ and Filter+Pitch lists, all **91 historical effect names** are recorded. Current names, additions and category splits remain separately qualified. No download or device test.

### Tone Master Pro — block-preset pool and MIDI expression scope

Checked2026-10-31 against [Fender’s original release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), **1.7.53,2025-12-03**.

| Field | Revision-qualified evidence / limits |
|---|---|
| Memory / reusable block presets | Removes the prior **five block presets per block type** limit, replacing it with **500 total across amps/cabs/effects**. Dual Cabs and dual-microphone combo/half-stack settings gain block-preset support. This pool stores reusable block configurations; it is **not500 additional whole-rig presets**,factory sounds or simultaneous blocks. Existing504 user-preset capacity remains separate. |
| I/O / Mic-Line loop routing | Loops3/4 can now be inserted in the Mic/Line signal path. This is a firmware-qualified routing addition, not extra physical loops. |
| Expression / outbound MIDI | EXP1/2 can send MIDI CC expression messages to external devices. A separate fix addresses MIDI EXP4 potentially affecting Master Volume. Neither establishes direct analog all-preset master-volume assignment or universal output coverage. |

Current Guide H category census remains unfinished; unsuccessful mirror searches do not validate third-party totals. No download,software installation,preset edit ordevice operation.

### Tone Master Pro — NAM A2 report awaiting primary verification

Checked **2026-10-31**. [GuitarBomb’s October24 report](https://guitarbomb.com/blog/nam-a2-officially-coming-fender-tone/) attributes planned NAM A2 support to a Fender product-team forum post. **Pending research lead only:**the original post/account context andscreenshot were not independently inspected. No implementation,architecture subtype,release date,firmware version,import path,DSP limit orcapture-creation capability is verified from that report.

The [retrieved official firmware history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates) still heads with **1.8.58,July15,2026**,andits retrieved text has no NAM entry. That does not prove no later announcement exists. Existing NAM status remains **not established**;next evidence needed is the original manufacturer announcement andeventual release/import documentation. No files downloaded,firmware modified ordevice operated.

### Tone Master Pro — eight amp and cabinet-set additions

Checked **2026-10-31** in [Fender’s original update article](https://www.fender.com/articles/instruments/the-latest-tone-master-pro-update-is-here),matching the preserved1.8.45 release additions. This supplements historical lists without extrapolating current totals.

| Field | Complete additions listed in the article |
|---|---|
| Categories / amps8 | ’57 Champ;’68 Custom Deluxe Reverb;’68 Custom Princeton Reverb;’65 Twin Custom15;Rumble800;EVH5150III50W6L6 Green,Blue,Red. The threeEVH channels count as three named models,not one orsix. |
| Categories / cabinet IR sets8 | **1×8** ’57 Champ;**1×10** ’65 Princeton GB;**1×10** ’68 Princeton;**1×12** ’65 Deluxe GB;**1×12** ’68 Deluxe;**1×15** Twin Custom;**1×12** EVH5150 G12H;**4×12** British G12H. These are eight collections,not eight individual impulse files oruser-import locations. |
| Processing / default cabinet scope | Rumble800 defaults to4×10 Bassman Pro Neo;allthree newEVH channels default to1×12 5150 G12H. A default pairing does not mean a newcabinet for each channel ormandatory fixed routing. |

Current complete GuideH census andinstalled content remain unverified. No download ordevice operation.

### Tone Master Pro — firmware-qualified LCD and live-edit fixes

Checked **2026-10-31** against [Fender’s original release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates).

| Field | Release-specific finding / qualification |
|---|---|
| Display / firmware1.7.75 fixes | **January28,2026:** notes address blank scribble strips after selecting Setlist mode in Pro Control or Preset View within a setlist;Gig View disappearance;incorrect strip view after leaving DAW Mode;andscene rearrangement confusing footswitch positions in Discard Mode. These are software-state fixes,not changes to ten physical LCDs. |
| Live / firmware1.8.58 fixes | **July15,2026:** notes fix editing pre-1.8 Songs sometimes removing an assigned preset from its song footswitch,uneven loudness at some cabinet/mic IR positions,andpotential crashes involving Step Filter,Step Filter Delay,Pitch Sequencer orStep Tremolo. They also fix **Undo sometimes failing to clear a loop overdub**, and **1-Shot playback omitting the overdub**. Rechecked **2026-11-01**: the same release makes **Super Bassman Vintage, Rampage Blueline and ’66 Flip-Top** louder through changed normalization; Fender notes affected presets may need adjustment. No numeric gain or global EXP coverage is established. These are manufacturer claims for that release,not installed-version orhardware validation. |

Guide-H category counts,user-IR limits andglobal analog expression-volume coverage remain unresolved. No download,update,preset edit ordevice operation.

### Tone Master Pro — preset pickup loading and switchless bypass

Checked **2026-10-31** against the [original Fender firmware1.5 manual reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual), printed pp17,24. Manufacturer text only; no download or device test.

| Field | Revision-qualified evidence / boundary |
|---|---|
| I/O / preset pickup loading (firmware1.5) | **1MΩ,330kΩ or22kΩ**, each available with or without **330pF capacitance**: six fixed combinations. Default **AUTO-IMPEDANCE** selects impedance/capacitance from the **first active amp/effect** in the path. Preset-level analog loading; not speaker/EXP impedance. [Manual p17](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). |
| Memory / preset level (firmware1.5) | PRESET VOLUME spans **0–100%** for level normalization; it is a preset setting, not the master knob or universal expression endpoints. [Manual p17](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). |
| Live / preset spillover setting (firmware1.5) | PRESET SPILLOVER is an **on/off setting per preset** for delay/reverb tails during preset changes. Not a guarantee for every route/effect or EXP attenuation. [Manual p17](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). |
| Expression / switchless dwell (firmware1.5) | Options **OFF,heel-down,toe-down**. Assigned blocks turn on when the pedal leaves the selected position and off after returning for **300ms or longer**. Assigned-block bypass; global volume/headphone/looper coverage unverified. [Manual p24](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). |

Current1.8 equivalence untested; GuideH census remains open.

### Tone Master Pro — tuner path scope and tap LCD readout

Checked **2026-11-01** in the [manufacturer firmware1.5 manual reproduction, printed pp31–32](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original document text only; exact-model/revision identity established above. Holding TAP/TUNER **two seconds** opens the tuner. Mute defaults on but applies only to the input being tuned; Instrument,Mic/Line orboth are selectable. This is not a documented universal mute of backing audio,USB returns,tails orrecorded loops.

Tap tempo uses at least two taps,shows BPM on its LCD strip,andopens a **three-second touchscreen adjustment view**. Tempo is preset-stored by default;global tempo is separately selectable. These are existing-display states,not extra LCDs. Current1.8 equivalence andglobal analog-volume coverage remain unverified. No download ordevice operation.

### Tone Master Pro — firmware1.5 routing-template census

Checked **2026-11-01**, [manufacturer firmware1.5 manual,printedpp12,18](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),original text with identity established above. **Twelve named templates** were read;not twelve simultaneous paths orcurrent-firmware certification.

| Group | Complete names |
|---|---|
| Instrument | Instrument Series;Instrument Parallel1;Instrument Parallel2;Instrument Split |
| Mic/Line | Mic/Line Series;Mic/Line Parallel1;Mic/Line Split |
| Combined | Instrument+Mic/Line Parallel;Instrument+Mic/Line Mix1;Instrument+Mic/Line Mix2;Instrument+Mic/Line Series;Instrument+Mic/Line Mix3 |

| Field | Routing boundary |
|---|---|
| Processing / template capacity | **4+3+5=12 templates**. Splitters are fixed template components,not freely added effects. Changing template repopulates the new layout with existing blocks. |
| I/O / output assignment | Upper Path,Lower Path andUSB1/2 can separately feed **Headphones,Output1 andOutput2**. This is audio routing,not global analog volume;an assigned Volume block does not thereby establish attenuation ofindependent USB playback. |

Current GuideH census,IR import limits andexpression output coverage remain open. No download,software launch orhardware test.


### Tone Master Pro — compound switch functions and historical response fixes

Checked **2026-11-01**;no download or device operation.

| Field | Source-qualified finding |
|---|---|
| Controls / compound assignments | [Manufacturer firmware1.5 manual,pp19–20](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual):**up to five control functions per footswitch**. An ON/OFF function can control multiple blocks with **no stated block-count limit**,while one Parameter Change assignment targets one block. This is bounded by existing preset/DSP capacity;it does not establish unlimited processing or80 independently visible functions under later assignment paging. |
| Display / historical response | [Official release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates):**1.5.21,2025-03-26**,improves preset/scene touchscreen and strip switching and fixes lag with multiple EXP assignments in large presets. **1.6.48,2025-08-27**,fixes saved preset names failing to update promptly on strips. No numerical latency orcurrent defect inferred. |
| Live / historical tuner exception | Same **1.6.48** fixes Instrument Split outputs not both muting with the tuner. Earlier1.6.38 lists the lower-path issue andworkaround of selecting both Instrument and Mic/Line inTuner. This is tuner-state coverage,not global EXP attenuation of USB,headphones,tails orloops. |

The current owner-manual and Guide H links still return unsupported document/pdf through the reader;their current full contents remain unverified. The NAM A2 original-account post was not recovered from the newer press links;the existing pending lead is not promoted to shipped functionality.

### Tone Master Pro — third-party IR replacement and Scene recall fixes

Checked 2026-11-03 in [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), specifically **1.7.53, December3,2025**.

- Selecting a replacement **third-party IR retains all parameters** in this release. This concerns replacing the IR within its processing context, not preservation of a different preset’s settings or automatic global IR assignment. File formats, bit depths, rates, length and slot limits remain unresolved.
- The same release fixes **IRs being swapped when a preset uses multiple IRs and Scenes**, and instances where a second cabinet did not remain in its assigned position. These are documented historical fixes, not new current-defect claims or hardware tests.
- The previously recorded MIDI EXP4/Master Volume fix belongs to this same release. It is distinct from normal direct analog EXP mapping and does not establish final-output attenuation.

Current1.8 equivalence has not been tested. These improvements do not establish universal tail/looper/headphone coverage, installed firmware or a current full model census. No download,update ordevice operation.

### Tone Master Pro — MIDI footswitch addressing and Song-direction conflict

Checked **2026-11-03** in [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). **1.7.53,December3,2025** documents alternate **CC30**:values **0–7 enable switches1–8;10–17 disable1–8**. This is MIDI switch-state control,not continuous expression. Later1.8.45 adds16paged assignments butdoesnot extend that mapping in these notes;page-two MIDI addressing remains unverified.

The1.7.53 heading associates **CC69/70 with Previous/Next Song**,butits explicit bullets assign **CC69=Next,CC70=Previous**,both values64–127. Preserve this internal direction conflict rather than recommend an unqualified mapping. Neither message is documented here as previous/next individual preset. No MIDI messages sent orhardware tested.

The1.7.69 Mac DAW setup separately identifies **Control** and **DAW Mode** USB MIDI ports;the published StudioPro8 transport integration doesnot certify arbitrary DAW protocols ornew physical DIN sockets. Current complete MIDI implementation andglobal analog-volume scope remain unresolved. No local download orsoftware operation.

### Tone Master Pro — linked-switch exclusivity and parameter-value defaults

Checked **2026-11-03** in [Fender’s original release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), **1.2.56, February15,2024**. **Switch Link** supports groups A–D with up to eight footswitches assigned to a group; activating one turns off other active switches in that group. Grouped actions are mutually exclusive, not eight simultaneous functions. The notes do not establish how later16-assignment paging extends this limit.

The same release adds a current-value readout to Parameter Change assignment editing and defaults active/inactive values to the current parameter value rather than minimum/maximum. This is an assignment-editing default, not live pedal-position recall, a global expression range or a guaranteed audible change before values are edited. It also permits up to **five custom MIDI PC/CC messages on preset selection**; these are outbound preset messages, not five analog expression assignments.

These historical capabilities do not change the ten physical LCDs, establish current installed firmware, or resolve global-volume output coverage. No download,software launch,editing or MIDI transmission performed.

### Tone Master Pro — Song tempo, notes and shared Setlist edits

Checked **2026-11-03** in the [manufacturer firmware1.5 manual reproduction, printed pp27–28](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original document text; generated host summaries excluded.

**Song BPM defaults off.** Enabling it applies one tempo to all presets in that Song, overriding their stored tempos. It responds to tap tempo and appears in the Preset View lower ribbon and TAP footswitch strip. This is Song-level tempo precedence, not a universal expression assignment or proof that unsynchronized effects follow tempo.

Song Notes provide performance reminders beneath the Song name in main-screen Gig View for Songs and Setlists; they are not documented as additional physical strip screens. Editing a Song from a Setlist affects **all uses of that Song**. A Setlist reference is therefore not a documented independent copy. Current1.8 behavior and device save/recall remain untested; existing preset/page capacity qualifications are unchanged. No download or device operation.

### Tone Master Pro — received MIDI volume and expression mappings

Checked **2026-11-03**,manufacturer-authored **firmware1.5 manual,printedpp42–43**,read as [original document text on Manualzz](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual);generated FAQs excluded. Historical mapping,not certification of installed firmware or all later additions.

| Required field | Evidence-backed value / limitation |
|---|---|
| Expression / received MIDI sources | **CC1=EXP1,CC2=EXP2,CC3=MIDI EXP3,CC4=MIDI EXP4**,each values0–127. Incoming MIDI source control doesnot establish analog EXP-to-master assignment or additional physical sockets. |
| Expression / MIDI master volume | **CC7,values0–127**,controls Master Volume. These are MIDI data values,not measured attenuation in dB or proof of minimum silence,output/headphone/USB/tail/looper coverage. |
| Live / separate looper volume messages | **CC109=looper volume up;CC110=down**,trigger values64–127. These are separate from CC7;step size,repeat behavior andabsolute looper-level mapping remain unverified. |
| MIDI / clock priority | Receive Clock disables the tap footswitch anddisregards saved preset tempo;delay/modulation with assigned Tap Division follows incoming clock. Send/receive clock is separately configurable. This is synchronization,not preset navigation or global analog volume. |

No MIDI sent,hardware operated orsoftware installed. Current complete MIDI mapping,including later page-two addressing,remains unresolved.

### Tone Master Pro — missing 1.6.34 effect inventory and cab boundary

Checked **2026-11-03**, [manufacturer US release history,1.6.34,May14,2025](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). **22 effect additions**, source order below; not current category totals or simultaneous blocks. Do not add them mechanically to the older91-effect census.

| Entries | Exact release names |
|---|---|
| 1–6 | Comic Sans Drive; Analog Chorus; Stereo Analog Chorus; Analog Bass Chorus; Analog Vibrato; Stereo Doubler |
| 7–17 | Aurora Delay; Stereo Aurora Delay; Polyhedron Pitch Delay; Arctic Sustainer; Antarctic Sustainer; Small Room Reverb; Small Plate Reverb; Ascension Convolution Hall Reverb; Imperium Convolution Hall Reverb; Kinetic Convolution Plate Reverb; Atmosphere Convolution Room Reverb |
| 18–22 | Slow Attack; Micro Shifter; Polygon Octave Shifter; PolyVoice Pitch Shifter; Granular Arpeggiator |

The release retains **one convolution-reverb model per preset**, including built-in amp reverb. It removes the **External Cab** count restriction; the earlier1.4 entry defines that option as using an external cabinet/DAW IR. This does **not** establish unlimited third-party IR blocks. PolyVoice’s name does not establish polyphonic Synth tracking; exact note handling and granular controls remain unverified.

GuideH still returns unsupported document/pdf through the reader. No download/device test. Existing sources, newer release deltas and independent queues retained.


### Tone Master Pro — documented backup-card formats

Checked **2026-11-03** in the manufacturer-authored [firmware1.5 owner manual,printedp39](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original rear-panel text,not host-generated FAQs: **microSD,SDHC andSDXC supporting FAT32 or exFAT** are explicitly listed. This resolves the earlier missing format list for this revision;the1.3.74 release history remains separately dated.

The card backs up settings,presets andIRs. No numeric minimum/maximum capacity,speed class,recorded-loop inclusion orcross-version restoration is established here. This is not a claim that any unformatted card works orthat physical card-size standards prescribe the supported filesystem. Current1.8 equivalence andactual restore behavior remain untested;no card was formatted,downloaded to oroperated.

The current GuideH PDF still fails through the reader with unsupported document/pdf type. Exact Shopee searches resurfaced the existing GH andSevenStereo offers,without new condition/stock verification. They do not resolve manufacturer specifications;all older prices and qualifications remain.

### Tone Master Pro — Virtual Capo polyphony and tracking trade-offs

**[November 2026 revision](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates).** Firmware 1.8.87 corrects a one-semitone error in the previous public beta at positive Virtual Capo settings from +1 to +12. The 1.8.85 rebuild removed Resolution and Tracking. The following settings apply to the earlier guide.

Checked **2026-11-03**, manufacturer **Model Guide firmware1.4,printedp88**, [original document reproduction](https://www.scribd.com/document/830997091/OM-2274900000-Tone-Master-Pro-Model-Guide-EN). Cover,contents and Fender imprint identify this revision; host-generated summaries excluded.

**Virtual Capo** explicitly provides **polyphonic ±12-semitone transposition**. Higher **Resolution** improves polyphony while compromising natural transients; faster **Tracking** also trades transient behavior for lower latency. Blend mixes shifted and dry audio. No numerical latency or synth-note polyphony follows from this description.

This supplements the older pitch inventory; current GuideH remains inaccessible. Current installed behavior and simultaneous DSP capacity are unverified. No download or device test.

### Tone Master Pro — feedback generator and pitch-block dry paths

Checked **2026-11-04** in the manufacturer **Model Guide firmware1.4, printed pp85–87**, [original document reproduction](https://www.scribd.com/document/830997091/OM-2274900000-Tone-Master-Pro-Model-Guide-EN). Cover,contents and Fender imprint identify this revision; generated host descriptions are excluded. Current GuideH remains reader-inaccessible, so current1.8 equivalence and installed behavior are unverified.

| Field | Historical algorithm distinction / qualification |
|---|---|
| Processing / Feedback Generator | **Firmware1.4 guide p86:** simulated feedback swells work at low volume or with headphones. **Attack** sets onset speed, **Level** sets effect/dry balance and **Type** selects the emphasized harmonic interval. This is generated feedback processing, not proof of a general instrument-tone engine or synth-input polyphony. |
| Pitch / delayed harmony and bypass trails | **Firmware1.4 guide pp85–86:** Chromatic and Diatonic provide Delay,Feedback,Tap Division andSpillover. Spillover retains delay trails after **effect bypass**; it does not independently establish preset-change or global-volume coverage. Their single-note recommendation is not an explicit universal chord prohibition. |
| Pitch / pedal dry-path distinction | **Firmware1.4 guide p87:** Pedal Shifter removes dry audio; Position moves from unison to the selected interval and can use expression or a parameter-change switch. **Pedal Detune** instead blends detuned and dry sound,with Shallow/Deep modes. Neither description certifies input-note polyphony. |

The GH MUSIC STORE Shopee item71552895/40320736069 still exposes the older Rp41.360.000,two-month cache;no price orstock update is claimed. Existing offer qualifications remain. No download,device operation orsignal measurement;current algorithms,exact concurrency andprimary NAM announcement remain unresolved.

### Tone Master Pro — unsaved Scene recall and signal-path wrap exception

Checked **2026-11-04**, [manufacturer US release history,1.6.34,May14,2025](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). Historical introduction behavior;current installed firmware and hardware operation untested.

- **Scene Change Behavior** is global. **Maintain Changes**, the default, recalls each scene’s last modified state within a preset;multiple scenes can be edited before one preset save. This is unsaved-state recall, not automatic persistent saving. **Discard Changes** reloads the last saved scene state;save the preset before switching scenes if those edits should survive. This setting doesnot establish expression-position recall or global analog-volume assignment.
- **Wrap-Around Signal Path** controls whether the main-screen chain wraps instead of scrolling offscreen. At1.6.34 it is **not implemented for Instrument Parallel2**. It changes display presentation,not physical routing capacity or the ten footswitch LCDs;later equivalence remains unverified.
- The same release permits block replacement in any Scene rather than only Base preset. Preserve the separate manual rule that shared blocks/order/routing andScene Edit determine cross-scene effects;this is not an independent rig perScene.

No software installed,device operated orworkflow changed. Current GuideH census,IR-file limits andqualified exact-stock prices remain open.

### Tone Master Pro — exact USB channel directions

Checked **2026-11-04**, manufacturer **firmware1.5 manual,printedp37**, [original document text reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual);generated host FAQs excluded. Directions below are explicit relative to the processor, avoiding ambiguous interface input/output numbering.

| Mode | Processor → computer | Computer → processor |
|---|---|---|
| Standard |1/2 processed stereo from Instrument orMic/Line,or both summed according to template;3 dry Instrument;4 dry Mic/Line |1/2 monitoring mix assignable toOutput1,Output2 orHeadphones;3/4 disabled |
| Reamp |1/2 processed stereo according to template;3/4 disabled |1/2 monitoring mix remains available;3 feedsInstrument processing;4 feedsMic/Line processing |

A four-channel interface therefore doesnot provide four simultaneously independent processed recording buses. Reamp mode doesnot preserve the standard mode’s dry3/4 recording feeds. The previously retained analog-loop bypass,physical-input muting andpower-cycle reset remain applicable to this manual revision. Monitoring destinations do not establish global expression attenuation orloopback recording. Current1.8 behavior untested.

The official current owner/manual-light andGuideH links again failed as unsupported document/pdf. A [Choptones own-pack tutorial](https://www.choptones.com/blogs/tutorials/quick-guide-loading-choptones-presets-irs-on-the-fender-tone-master-pro),dated2026-09-07,describes desktop USB-C import of its.preset/.wav files;this is a supplier workflow lead,not manufacturer verification of all accepted formats,lengths,rates,slot counts ormobile restrictions. Those IR limits remain unresolved;no files downloaded orapps run.

### Tone Master Pro — exact Shopee snapshot reconciliation

Checked **2026-11-04**. [Seven Stereo Bandung,shop16879370/item21195037830](https://shopee.co.id/Fender-Tone-Master-Pro-Multi-effects-Guitar-Processor-Tonemaster-i.16879370.21195037830) opened successfully,reader cache **four days old**,at **Rp33,585,000**. The search result still showed an older three-month snapshot andJuly delivery dates;these are different retrieval snapshots,not proof of a price orstock change. Preserve both observations. The newer relative “tomorrow before12:00” delivery promise andlate-arrival voucher up toRp10,000 do not establish present availability orreduce the asking price.

The separate [Malang offer,shop1408254222/item27020240400](https://shopee.co.id/Fender-Tone-Master-Pro-Multi-effects-Guitar-Processor-tonemaster-Multi-FX-Efek-Gitar-Elektrik-Electric-Listrik-i.1408254222.27020240400) remains search-only,four-week cache,at **Rp33,585,000**,seller **SEVEN STEREO Malang,Kota Malang**. Do not merge its identity orstock withBandung.

For both: exact processor titles are visible,butcondition,new/used status,selected variant,bundle/accessories,stock,warranty/import region,shipping/tax andcheckout total remain unverified. Neither establishes acondition-qualified new/used range. No seller contacted orpurchase made;olderGH andnon-Shopee observations retained.

### Tone Master Pro — Song strip labels and Gig View source details

Checked **2026-11-04** in the manufacturer-authored **firmware1.5 owner manual,printedpp7,29,35**,[original text reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Cover,chapter andpagination identify the source;host-generated FAQs/AI guidance excluded. Current1.8 equivalence andphysical operation untested.

**Song Custom Label Display** selects **LABEL+PRESET NAME** or **LABEL ONLY** on the existing scribble strips inSong/Setlist modes. It doesnot add displays orpublish a label-character ceiling. Global footswitch defaults/colors andthe later16paged assignments remain separately documented.

Pressing the navigation encoder toggles **Gig View**. My Presets/Favorites/Factory Presets show the active preset name andnumber;this simplifies the touchscreen butdoesnot certify that every edit/control islocked. Songs Gig View presents an alphabetized Song list;Setlist Gig View preserves numbered selected-Setlist order. InSetlist Gig View,the far-left switches select **Next Song/Previous Song**,while the navigation encoder scrolls Setlists. These are Song/Setlist navigation functions,not proof ofsequential individual-preset down/up oradditional footswitches. Song Notes andsaved-preset reuse retain their separate existing qualifications. No app,firmware,download ordevice operation.

### Tone Master Pro — synth assignment readout and pitch-control qualifications

Checked **2026-11-04**, [manufacturer cumulative release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), exact dated entries below. No installed-firmware or hardware test.

| Field | Version-specific behavior / evidence boundary |
|---|---|
| Display / Cerberus assignment frequency | **1.7.53,December3,2025** lists a known issue: the current frequency is not always shown while editing Active/Inactive footswitch parameters for the synth spelled **“Cerebrus”** in that issue. The same release names the new model **Cerberus Polysynth**. This is an assignment-editor readout limitation, not proof of missing synthesis, broken pitch tracking or a failed physical scribble strip. Later known-issue lists omit it, but no explicit fix is established here; current status remains unverified. |
| Pitch / historical right-channel adjustment | **1.6.48,August27,2025** lists difficulty adjusting Pitch R on “Micro Pitch”; **1.7.53** reports “Micro Shift Pitch R” knob adjustment fixed. Preserve the manufacturer naming variation. This concerns parameter adjustment, not additional pitch voices, input-note polyphony or measured tracking quality. |

Current Model GuideG/H retrieval returned unsupported document/pdf. The existing exact Shopee GH MUSIC ask remains Rp41.360.000 in a two-month snapshot;other exact items surfaced without new qualified condition/stock evidence. No new price oravailability claim;older sources and independent queues retained.

### Tone Master Pro — 1.8 pitched-delay reverb and sequencing roles

Checked **2026-11-04** against [Fender’s manufacturer update article](https://www.fender.com/articles/instruments/the-latest-tone-master-pro-update-is-here), corroborated by the **1.8.45,June3,2026** category list in [release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). The article has no independent firmware/date stamp; its additions match that release. Introduction is not installed-version confirmation.

| Algorithm | Manufacturer description / practical boundary |
|---|---|
| Prismatic Delay | Pitched delay; separate from a dry-path transposer. Shift range,voice count andinput-note handling unverified. |
| Spectral Reverb | Pitch-shifted reverb; not proof of another dedicated tracking synth. |
| Cirrostratus Synthverb | Synth-textured reverb in the Reverb category; synthesis architecture andinput polyphony unverified. |
| Pitch Sequencer | Sequenced pitch,glide,glitch andfreeze-like sound are advertised. Exact step count,ranges,buffer/freeze implementation andchord support unverified;not automatically equivalent to a phrase looper orSynth block. |
| Step Tremolo / Step Filter / Step Filter Delay | Rhythmic amplitude,filter anddelay choices respectively;filter motion is distinct from note-generating synthesis. Exact step counts andparameter ranges unverified. |

These expand the named creative comparison without claiming extra simultaneous slots. Preserve existing1.8.58 step-effect crash-fix qualification andDSP limits. Exact current model-guide parameters remain pending;no software orfirmware downloaded ordevice operated.

### Tone Master Pro — assignment-page editing and LED-color boundaries

Checked **2026-11-04** against [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), **1.8.45, June 3, 2026**. These are documented interface changes, not a hardware test or installed-version confirmation.

| Field | Revision-qualified behavior |
|---|---|
| Controls / assignment-page editing | **1.8.45:** Drag an assignment right to move it to page two. The 16 paged assignments are not 16 simultaneously visible switches or additional LCDs. |
| Controls / blank Song switch | **1.8.45:** Holding an unassigned Songs Mode switch opens **Add Preset to Song**. This differs from the blank FX assignment shortcut, which opens **Select Assignment Type**. |
| Controls / screen bypass gesture | **1.8.45:** Double-tapping a signal-path block toggles bypass on the main touchscreen; the app supports double-clicking. This does not establish touch-sensitive footswitch LCDs. |
| Display / preset LED colors | **1.8.45:** Preset footswitch LED colors can be assigned in Preset and Song modes; the color menu shows active/inactive choices together. These are **LED** settings, not evidence of color LCD strips. |

Strip diagonal, pixel resolution and color/touch properties remain unverified. Existing page-two MIDI-addressing uncertainty is unchanged. No firmware, software or manual downloaded.

### Tone Master Pro — compound-switch shared settings and strip labels

Checked **2026-11-04** in the manufacturer-authored **firmware1.5 manual,printedpp22–23**, [original document text reproduction](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original cover/pagination identify the revision;host-generated FAQs excluded. Current1.8 equivalence andphysical behavior untested.

| Field | Revision-qualified control / display boundary |
|---|---|
| Controls / compound-switch shared state | **Active LED color,inactive LED color,andlatching/momentary switch type are common to all five assignments on a footswitch**. They are not separately configured per assignment. This qualifies the existing five-function limit;it doesnot add independent switches orindicator states. |
| Display / combined assignment label | Combined assignments appear as **MULTI** on the scribble strip;the user can replace that with a custom label. A MULTI label doesnot enumerate every underlying block,state orparameter value,andLED colors do not establish color pixels in the strip. |

This complements later assignment-page support without treating sixteen virtual positions as sixteen physical LCDs. Strip dimensions/color/touch,page-two MIDI addressing andglobal analog-volume coverage remain unresolved. No download ordevice operation.

### Tone Master Pro — envelope and reverb control revisions

Checked **2026-11-04** against the [manufacturer cumulative firmware history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates):

- **1.6.48,August27,2025:** improved attack retrigger behavior for **Slow Attack**;fixed the **Shimmer Reverb Damping** control. These identify revision-specific envelope/reverb behavior,not a dedicated bowed-instrument synthesizer ornew pitch algorithm.
- **1.8.45,June3,2026:** changed **Filtron Gain-knob sensitivity**,which Fender says should respond more realistically for guitar andbass. This is the effect parameter’s response,not the physical knob count orproof of a wider input range.

These are manufacturer release claims;installed behavior,quantitative response andcurrent tracking performance remain untested. The retrieved history still heads with1.8.58,July15,2026. Current Model GuideH again returned unsupported document/pdf,so no complete current category census is claimed froma third-party list. Existing sources andunresolved global EXP/routing qualifications remain;no local download ordevice operation.

### Tone Master Pro — App Store version and platform reconciliation

Checked **2026-11-04**, publisher **Fender Digital**, exact app ID **1520261115**. No app downloaded or run.

- [US App Store](https://apps.apple.com/us/app/fender-pro-control/id1520261115) lists **Pro Control1.8.4,Jul15**, requiring **iOS15.0 /iPadOS15.0**. This corroborates the [US manufacturer release requirements](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates); it does not establish the installed app or hardware version.
- The [Indonesian App Store response](https://apps.apple.com/id/app/fender-pro-control/id1520261115) was an **eight-month-old crawl**, exposing **1.7.2,28Jan**, with **iOS/iPadOS13.1**. Preserve that historical snapshot; it is not evidence Indonesia currently lacks1.8.4 or that1.8.4 works on13.1. The separate Japanese July15 support-page discrepancy remains unexplained.
- US store metadata also says **macOS10.15+**, while Fender’s desktop requirements say **12.7+**. Exact package/build equivalence is unverified; retain12.7 as the manufacturer-qualified desktop planning minimum rather than lowering it from store metadata.
- Publisher history dates **1.8.2 toJun15** and describes an iPad IR-control clipping fix; **1.8.4** addresses sign-in issues. These are app UI/cloud fixes, not footswitch-LCD hardware changes or proof of current device-wide fault conditions.

Current display physical gaps, exact firmware/app pairing, Android installed build and condition-qualified Shopee stock remain open.

### Tone Master Pro — dry USB pre/post-fader boundary

Checked **2026-11-04**, manufacturer-authored [firmware1.5 manual reproduction, printedpp36–37](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original document text only; current1.8 behavior and hardware routing untested.

The Output Mixer’s **PRE/POST** controls determine whether the dry instrument/mic-line feeds to **USB3/4** are taken before or after their corresponding faders. **PRE is default** and ignores fader position; **POST** makes recorded level follow it. This doesnot establish control by a preset Volume block, master knob or analog expression pedal.

These are recording taps, not additional processed stereo buses. Standard mode sends dry Instrument→USB3 and Mic/Line→USB4; reamp mode disables those outgoing feeds while using incoming3/4 for reamping. Thus the PRE/POST facility doesnot override that mode boundary. Tails, loop audio, headphones and backing-source attenuation remain separate questions. Existing source qualifications and EXP resistance-range conflict remain; no recording, download or device operation.

### Tone Master Pro — historical PAGE-save, Scene and IR corrections

Checked **2026-11-04** in the [manufacturer cumulative release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), **1.6.48,August27,2025**.

- Saving block edits with the **PAGE footswitch** could break its PAGE function;Fender lists this as fixed. This concerns switch behavior,not failed LCD hardware oradditional switches.
- Base Preset amp controls could follow Scene settings when changing presets;the release lists a fix. This doesnot make each Scene an independent signal chain orsupersede the shared-block rules.
- Some IRs for **4×12 British Alnico100** failed toload correctly;the release lists a fix. This is model-specific loading behavior,not proof ofmissing user-IR storage orcompatibility with arbitrary files.

The retrieved history still heads with1.8.58,July15,2026. Installed firmware andfix effectiveness remain untested;no download ordevice operation. Exact Shopee rechecks yielded existing cached asks,not newcondition/stock evidence.

### Tone Master Pro — Scene assignment and IR-state corrections

Checked **2026-11-04**, [manufacturer release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates), **1.7.53,December3,2025**.

| Field | Dated behavior / boundary |
|---|---|
| Controls / Scene assignment persistence | **1.7.53 (2025-12-03):** Fender reports improved footswitch-state consistency across Scenes and corrected assignment discard when switching Scenes in **Discard Changes** mode. It also fixes a Setlist multi-switch-selection screen error. These are software-state corrections,not evidence of defective scribble-strip hardware or additional assignments. |
| Memory / multi-IR Scene behavior | **1.7.53 (2025-12-03):** Fender fixes an IR being swapped in some presets containing multiple IRs and Scenes. This does not establish new IR capacity,universal cross-Scene model substitution or revised shared-block architecture. |

Current retrieved US history still heads with1.8.58,July15,2026;installed firmware andfix effectiveness untested. Current model-guide retrieval remains unavailable;no new qualified Shopee used offer established. No download,update ordevice operation.

### Tone Master Pro — amp-control wiring and Scene command recall

Checked **2026-11-04** in the manufacturer-authored [firmware1.5 manual reproduction, printedpp17,20,22](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original manual body identified by cover/version and pagination; host-generated summaries excluded. Current1.8 equivalence and physical behavior remain untested.

| Field | Exact-model evidence / qualification |
|---|---|
| I/O / external amp control | One rear **AMP CTRL TRS socket** carries **tip=Control1, ring=Control2**. A TRS-to-dual-mono insert cable exposes both. The documented target uses **tip/sleeve shorting**, for channel/reverb/bypass switching. This is not audio, expression voltage or universal compatibility with proprietary amp controllers. |
| Footswitch assignment | AMP CONTROL1/2 assignments allow momentary or latching operation and custom labels. Two control functions do not mean two physical rear sockets or two additional footswitches. Shared assignment-color/type rules remain as recorded. |
| Scene/base commands | Each Scene switch can send its own amp-control and MIDI PC/CC commands when selected. Turning that Scene off loads the base preset and **resends the base preset’s commands**. This is documented command recall, not passive retention of the external device’s prior state or verified feedback from it. |

No cable connected, MIDI sent or device operated. Existing ten-LCD count, Scene topology, global analog-volume uncertainty and source-revision qualifications remain. Targeted Shopee searching repeated existing cached items; no new available-stock or condition claim.

### Tone Master Pro — looper speed, pitch and strip-state boundaries

Checked **2026-11-05**, [manufacturer-authored firmware1.5 owner manual, printed30](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual). Original cover/revision and complete looper prose identified; host summaries excluded. Current1.8 behavior remains untested.

| Field | Revision-qualified evidence |
|---|---|
| Looper / speed and pitch | Half-speed playback produces an **octave-down** result. Recording at half speed and returning to full speed produces **octave-up** playback. Reverse is available during recording, overdubbing or playback. These transform recorded audio; they do not establish pitch-tracking synthesis, independent layers or a doubled duration allowance. Retain later1.7.53 three-minute capacity separately from this manual’s historical one-minute limit. |
| Display / looper strip states | Record/Overdub and Play/Stop scribble strips show their current mode. Corresponding LEDs distinguish capture and playback states; this does not establish LCD color, dimensions or touch support. |

Global looper settings and playback across presets remain documented separately; audio retention after power-off and universal expression attenuation remain unresolved. No download, recording or device operation.

### Tone Master Pro — tuner mode and encoder-operated mixer readouts

Checked **2026-11-05**, [Fender US cumulative release history](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates); retrieved headline remains1.8.58,July15,2026. No software or firmware downloaded or device operated.

- **1.8.45,June3,2026:** adds a strobe tuner, selected from the tuner’s top-right menu. Separately adds **Global Settings→Footswitch→Exit Tuner On Preset Change**. This is a configurable exit policy, not proof that every preset change always exits or mutes every signal source; default state is not specified in that release entry.
- **1.3.74,June3,2024:** enables Global EQ and mixer footswitch control, with parameter levels on scribble strips and faders adjusted using footswitch encoders. These are the existing rotary footswitches and strips, not extra controls or touch-sensitive LCDs. They do not establish continuous analog expression assignment to Master Volume.

Installed behavior, tuner accuracy, current EQ/mixer encoder mapping and universal output attenuation remain untested. Existing source conflicts and physical display gaps are retained.

### Tone Master Pro — conversion rate and external clock precedence

Checked **2026-11-05**, manufacturer-authored [firmware1.5 owner manual, printedpp42,45](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual), **PN7727986000 RevE, ©2025 FMIC**. Original document text; host-generated guidance excluded.

- **Audio conversion:** the specification table lists **32-bit,44.1kHz A/D–D/A conversion**. Separately, DAW-selectable USB audio clocks are **44.1,48,88.2 and96kHz**. These are different stated interfaces; the USB list does not certify a96kHz internal engine, accepted user-IR sample rates or converter performance at every USB setting.
- **External tempo:** MIDI Clock Send and Receive can be enabled in I/O settings. With Receive enabled, the **tap footswitch is disabled** and saved preset tempo is disregarded. Delay/modulation effects respond only when assigned a **Tap Division**; the current incoming tempo appears on the Tap strip and preset view. This is tempo precedence, not analog expression or proof every effect follows clock.

Current1.8 equivalence, clock transport/jitter and installed behavior remain untested. No download, software launch or MIDI transmission.

### Tone Master Pro — cabinet microphone-position selection

Checked **2026-11-05** in the [manufacturer firmware1.5 owner manual reproduction,printedp16](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual),original body only.

The cabinet editor offers **32 microphone placements**: cap,cap edge,cone andcone edge,each ateight distances. Selecting a matrix location loads the corresponding IR. **On-axis** and**45-degree off-axis** are separate orientation choices;off-axis is described as reducing treble. Low/High Cut controls further shape the result. Combo/half-stack cabinet editing andstandalone cabinet blocks expose this workflow.

These selections explain variation within cabinet/microphone libraries;they do not establish32 cabinet models,32 user-import slots,extra simultaneous blocks or a resolved20,000-versus6000 factory total. External Cabinet instead concerns an external non-FR speaker/power-amp path andits Speaker Impedance Curve; it is not another microphone position oracoustic-instrument simulator. Current1.8 behavior andphysical results remain untested;no file downloaded ordevice operated.

### Tone Master Pro — firmware-qualified meter and EQ-label corrections

Checked **2026-11-05**, [manufacturer release history,firmware1.8.58,July15,2026](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates).

- **Seventy Sixer Compressor:** Fender reports correcting a VU meter that initially did not move after replacing another effect. This identifies a display-update correction,not evidence that compression previously failed.
- **EQ-5:** Fender reports correcting the Band5 label when neither Low Cut norHigh Cut was selected. The note doesnot establish changed filter response,gain range orband count.

These revision-specific claims do not establish which physical screen showed the issue,installed firmware ormeasured behavior. They add no LCDs orfootswitches anddo not resolve global analog-expression coverage. No software downloaded ordevice operated.

### Tone Master Pro — balanced mono loops versus stereo pairing

Checked **2026-11-05**, [manufacturer product specifications,Effects Loop Connection Type](https://www.fender.com/products/tone-master-pro),revision unstated. **Loops1/2: quarter-inch unbalanced mono. Loops3/4: quarter-inch TRS balanced mono**,which may be combined as a stereo pair. TRS balanced mono is not stereo on one socket;four loops do not mean four stereo pairs. The listed **10kΩ loop impedance** doesnot supply separate send-output andreturn-input ratings ormaximum loop level.

The [manufacturer-authored firmware1.5 manual,printed4](https://manualzz.com/doc/84104650/fender-tone-master-pro%C2%AE-owner-s-manual) separately describes1/2 as analog pre-buffer loops and3/4 as movable within the signal path. On/off state saves per preset. This routing distinction doesnot establish automatic level matching with every external effect. Preserve the later firmware-qualified mic/line placement andUSB reamp bypass of1/2. Current installed behavior untested;no cable connected,device operated orfile downloaded.

### Tone Master Pro — legacy Song assignment correction

Checked **2026-11-06**, [Fender manufacturer release history,1.8.58,July15,2026](https://support.fender.com/hc/en-us/articles/46768129660315-Fender-Tone-Master-Pro-Firmware-and-Pro-Control-App-Updates). Fender documents a correction for editing presets in **Songs created before1.8** sometimes removing the preset from its assigned footswitch in that Song. The trigger and affected object matter: this is an assignment-persistence defect,not merely the older blank-strip display issue,andthe note doesnot say the underlying My Presets record was deleted.

This supplements the existing Song/Setlist shared-edit rules andten-LCD layout. It doesnot establish recovery ofalready-lost assignments,automatic migration ofevery historical Song,orcurrent installed/regression status. No device edits,firmware download,update orrestore performed. Current guide-H details,physical strip specifications,global expression coverage andcondition-qualified Shopee stock remain open.

### Tone Master Pro — primary firmware1.8 expression scope

Checked **2026-11-06** in the [direct Fender owner manual](https://www.fmicassets.com/Damroot/Original/10032/OM_2274900000_Tone-Master-Pro_EN.pdf),cover **Firmware v1.8**,printed23–25 and33–36. Cover andprinted24 were visually inspected;these selected chapters are not a full-manual audit. The PDF is49pages,132,952,762bytes,SHA256 `1d14e848328193235dd614b2e4f6e8475655ed27ae0adef8279ca8e5a784b477`. The manufacturer wording explicitly requires placing a Volume Pedal block in each preset for EXP Live Mode volume operation. This current primary source corroborates the older revision-qualified record;it does not turn live position recall into universal assignment.

Heel/toe values andslower/slow/normal/fast/faster tapers are per assignment. Switchless bypass can be off,heel-down ortoe-down,with≥300ms endpoint dwell;this is block bypass,not proof ofuniversal mute. The pictured0%/100% values belong to **Pedal Shifter Position**,so they are not adopted as a Volume Pedal dB range. Global EXP/CTRL printed34 lists polarity,switch behavior andamp-control polarity;no separate analog master-volume assignment is established there. Printed36 assigns the **master knob**,not analog EXP,to headphones/output1/output2. Phones,tails,recorded loops andUSB attenuation remain unresolved for expression. No device operated orfirmware installed. GuideH is252,466,827bytes by HEAD andwas not retrieved;its exact algorithm census remains deferred.
