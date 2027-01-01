# XRecer multi-effects

[Guitar](../all-guitar.md) · [Bass](../all-bass.md) · [Vocal](../all-vocal.md) · [Editor apps](../EDITOR-APP.md) · [Repository](../README.md)

<!-- brand-index begins -->
**Model and section index — A–Z, natural numeric order**

- [XR1](#xr1)
<!-- brand-index ends -->

## XR1

<!-- firmware-pitch:XRecer::XR1 begins -->
### Firmware and pitch audit — XRecer XR1

| Field | Sourced finding |
|---|---|
| Firmware / first hardware release | 2026-11-20 (manufacturer announcement proxy). Announcement dateline and pre-orders on November 20. Page header dated November 19. First actual shipment unverified. [launch 1](https://www.xrecer.com/blogs/article/xrecer-unveils-xr1-a-new-era-of-multi-effects) [launch 2](https://www.xrecer.com/products/xr1) |
| Firmware / latest verification | 1.1.0 — Latest verified. Latest version on the download page. OTA adds 51 models, including vocal processing, expanded footswitch assignments and beta gapless preset changes. Release of the announced 1.2 remains unverified. [firmware 1](https://www.xrecer.com/pages/download) [firmware 2](https://www.xrecer.com/blogs/article/xr1-firmware-1-1-our-first-update) |
| Firmware / release date | 2026-12-14 (day precision) |
| Firmware / release-to-update duration | 0.07 years; observed release span, not continuous support or promised future updates. |
| Firmware / audit date | 2027-01-01; [firmware recap](../FIRMWARE-UPDATES.md). |
| Pitch / note handling | Pitch present; polyphony unverified. Wham, Octaver, Pitch Shifter and Drop Tuner. Chord tracking and semitone ranges unverified. [pitch 1](https://wiki.xrecer.com/docs/effect-list/index.html) [pitch 2](https://wiki.xrecer.com/docs/live-view/index.html) [pitch 3](https://wiki.xrecer.com/docs/fx-chain/index.html) [pitch 4](https://www.xrecer.com/pages/faq) [pitch 5](https://www.xrecer.com/blogs/article/xr1-firmware-1-1-our-first-update) |
| Pitch / preset recall | 16 scenes per preset on two pages of eight. Scene switches can latch or act momentarily. Independent pitch interval recall per scene remains unverified. |
| Pitch / DSP resources | Up to eight blocks per path across four paths, limited by per-path CPU. No pitch-specific load verified. |
| Pitch / qualifications | Combo can pair Scene with Stomp. Recalling a scene restores its stored effects, so verify any stomps that should stay active. |
| Pitch / comparison | [Polyphony, presets and DSP recap](../PITCH-SHIFTING.md). |

Sources checked:

- [XR1 launch announcement](https://www.xrecer.com/blogs/article/xrecer-unveils-xr1-a-new-era-of-multi-effects) — Dated announcement and pre-order timing. The page header and dateline differ by a day. (XRecer, opened 2027-01-01).
- [XR1 product and specifications](https://www.xrecer.com/products/xr1) — Dimensions, controls, AC supply, USB, memory and pre-order batches. (XRecer, opened 2027-01-01).
- [Download Center](https://www.xrecer.com/pages/download) — Firmware 1.1.0 over Wi-Fi and the separate ASIO 6.16.0 installer. (XRecer, opened 2027-01-01).
- [Firmware 1.1 release notes](https://www.xrecer.com/blogs/article/xr1-firmware-1-1-our-first-update) — Added vocal tools, footswitch modes, 51 models and beta preset switching. Firmware 1.2 and a desktop beta are previews here. (XRecer, opened 2027-01-01).
- [XR1 FAQ](https://www.xrecer.com/pages/faq) — Explicit guitar, bass and vocal support, block and CPU limits, offline use, model support, desktop editor plans and switching. (XRecer, opened 2027-01-01).
- [Panel guide](https://wiki.xrecer.com/docs/overview/index.html) — Controls, mode switches, port roles and scene capacity. (XRecer, opened 2027-01-01).
- [Product specifications](https://wiki.xrecer.com/docs/specifications/index.html) — Touchscreen, dimensions, storage, processor and digital audio. (XRecer, opened 2027-01-01).
- [I/O specifications](https://wiki.xrecer.com/docs/io-spec/index.html) — Connector types, level ranges, 48 V phantom and outputs. (XRecer, opened 2027-01-01).
- [Effects list](https://wiki.xrecer.com/docs/effect-list/index.html) — Counted individual rows including stereo variants under their listed category. Also identifies the pitch and vocal algorithms. (XRecer, opened 2027-01-01).
- [Signal chain](https://wiki.xrecer.com/docs/fx-chain/index.html) — Per-scene values, adjacent routes, signal blocks and tail control. (XRecer, opened 2027-01-01).
- [Live View](https://wiki.xrecer.com/docs/live-view/index.html) — Two pages of eight switches, scene and stomp modes and combination layouts. (XRecer, opened 2027-01-01).
- [Expression pedals](https://wiki.xrecer.com/docs/expression-pedal/index.html) — Compatible controllers, calibration and parameter assignments. (XRecer, opened 2027-01-01).
- [MIDI reference](https://wiki.xrecer.com/docs/midi/index.html) — CC30 selects scenes, CC31 emulates footswitch presses. (XRecer, opened 2027-01-01).
- [CapX and NAM](https://wiki.xrecer.com/docs/capx/index.html) — Capture training on the processor and the OS 1.0.0 CapX restriction. (XRecer, opened 2027-01-01).
- [IR Loader](https://wiki.xrecer.com/docs/ir-loader/index.html) — Impulse response truncation. (XRecer, opened 2027-01-01).
- [File Manager](https://wiki.xrecer.com/docs/file-manager/index.html) — Factory and user presets, files and slots. (XRecer, opened 2027-01-01).
- [USB routing](https://wiki.xrecer.com/docs/usb-routing/index.html) — Dry and processed tracks, reamping and driver requirements. (XRecer, opened 2027-01-01).

<!-- firmware-pitch:XRecer::XR1 ends -->

The XR1 processes guitar, bass and vocals. Its dedicated microphone path has independent effects and a separate output. The [manufacturer FAQ](https://www.xrecer.com/pages/faq) also documents simultaneous guitar and vocal recording.

### Hardware and live use

<!-- comparison evidence begins -->
| Field | Verified details | Source |
|---|---|---|
| Dimensions and weight | 351 × 266 × 84 mm (W × D × H), 3.5 kg. Aluminum enclosure. | [Specifications](https://wiki.xrecer.com/docs/specifications/index.html) |
| Display | Shared 10-inch 1280 × 800 touchscreen. The manual shows a color interface, LED rings and dual meters. No individual switch screens shown. | [Panel](https://wiki.xrecer.com/docs/overview/index.html) · [FAQ](https://www.xrecer.com/pages/faq) |
| Controls | Three rotary controls (master, mic out, value), 12 footswitches and one screen button. Separate rear power and ground-lift switches. Eight numbered switches have two pages. The other four handle page/live, tempo/tuner and preset/mode. | [Overview](https://wiki.xrecer.com/docs/overview/index.html) |
| Expression | No onboard treadle or built-in toe switch shown. Two ¼-inch TRS inputs accept expression pedals, a pedal with a switch or single/dual footswitches. Map continuous or on/off parameters per effect. Toe wiring and a global volume assignment remain unverified. | [Pedals](https://wiki.xrecer.com/docs/expression-pedal/index.html) |
| Simultaneous processing | Four paths with up to eight blocks each. The 32 slots are subject to CPU load on each path. Adjacent paths can split and merge. | [Routing](https://wiki.xrecer.com/docs/fx-chain/index.html) · [FAQ](https://www.xrecer.com/pages/faq) |
| Preset memory | 100 patches × 16 preset slots = 1,600 total. Factory-filled and free user counts unverified. Each preset holds up to 16 scenes. | [Files](https://wiki.xrecer.com/docs/file-manager/index.html) · [Live View](https://wiki.xrecer.com/docs/live-view/index.html) |
| Scenes and live switching | Scene switches can latch or return on release. Combo pairs two of Preset, Scene and Stomp. Returning to a scene recalls its stored effect settings. Delay and reverb Tail continues after bypass. Gapless preset changes are beta in 1.1. | [Live View](https://wiki.xrecer.com/docs/live-view/index.html) · [1.1](https://www.xrecer.com/blogs/article/xr1-firmware-1-1-our-first-update) |
| Effects by category | Manual rows including variants, checked 2027-01-01. Amp 88 (13 Parametric, 75 Advance), cab 24 base models, overdrive 45 (8 Parametric, 37 Advance), EQ 14, filter 4, delay 31, reverb 26, pitch 4, modulation 56, dynamics 17, wah 6, volume 2, vocal 8, vocal reverb 4, IR Loader 1 listed row, FX Loop 9. | [Effects list](https://wiki.xrecer.com/docs/effect-list/index.html) |
| Synth and acoustic | Dedicated tracking synth and acoustic simulation unverified. Acoustic Room is a reverb. Vocal Harmoniser is a separate algorithm. | [Effects list](https://wiki.xrecer.com/docs/effect-list/index.html) |
| NAM and CapX | Native A1, A2 Full and A2 Lite playback. TONE3000 lists A2. NAM training runs on the pedal. Proprietary CapX playback is separate. CapX training was unavailable on OS 1.0.0 and remains unverified on 1.1. | [Training](https://wiki.xrecer.com/docs/capx/index.html) · [FAQ](https://www.xrecer.com/pages/faq) |
| IR and capture storage | 1,600 slots each for IRs, NAM and CapX. Import 24-bit 48 kHz WAV cabinet or reverb IRs through XRecer Cloud. Longer IRs truncate to 2,048 samples. | [IR Loader](https://wiki.xrecer.com/docs/ir-loader/index.html) · [FAQ](https://www.xrecer.com/pages/faq) |
| Looper and practice | One looper per preset, up to four minutes per loop, overdub, quantize and eight saved files. Tuner and tap tempo. Drum machine unverified. | [FAQ](https://www.xrecer.com/pages/faq) |
| Analog inputs | Four ¼-inch TS instrument inputs with stereo pairing, XLR mic with switchable 48 V phantom, two ¼-inch TS returns and 3.5 mm TRS AUX. | [I/O](https://wiki.xrecer.com/docs/io-spec/index.html) |
| Analog outputs | Two balanced ¼-inch TRS and two balanced XLR main outputs, balanced XLR mic out, two ¼-inch TS sends, ¼-inch TS CapX out and 3.5 mm TRS headphones. Two unbalanced FX loops. | [I/O](https://wiki.xrecer.com/docs/io-spec/index.html) |
| MIDI | Five-pin DIN in and out with optional thru, plus USB MIDI. CC30 values 0–15 select scenes. Each physical switch can send up to 12 messages. | [MIDI](https://wiki.xrecer.com/docs/midi/index.html) |
| USB audio | USB-C 16-in/16-out, 24-bit 48 kHz with dry DI, processed tracks and reamping. Windows requires ASIO. macOS needs no separate audio driver. | [Routing](https://wiki.xrecer.com/docs/usb-routing/index.html) · [FAQ](https://www.xrecer.com/pages/faq) |
| Power | 100–240 V AC, 50/60 Hz, 120 W maximum. No DC polarity applies. Current draw, battery and USB-powered operation unverified. | [Product](https://www.xrecer.com/products/xr1) |
| Editor platforms | Touchscreen editing. XRecer Control desktop editor planned for early 2027. No released editor or supported OS verified on 2027-01-01. Dual-band Wi-Fi supports cloud files, TONE3000 and OTA updates. A pedal-hosted web editor is unverified. | [FAQ](https://www.xrecer.com/pages/faq) · [Downloads](https://www.xrecer.com/pages/download) |
| New IDR | Unverified on 2027-01-01. No qualified Indonesian hardware offer found in indexed Shopee or other local results. The manufacturer’s USD pre-order price is separate. | [Product](https://www.xrecer.com/products/xr1) |
| Used IDR | Unverified on 2027-01-01. No qualified Indonesian used listing located. | Indexed search only |
<!-- comparison evidence ends -->

### Version and source differences

- The [FAQ](https://www.xrecer.com/pages/faq) reports 50 amps, 13 cabinets, 111 effects and four IR Loader choices. The table above counts the current [manual](https://wiki.xrecer.com/docs/effect-list/index.html) by section. It includes separate stereo rows and counts each base cab once. The [1.1 notes](https://www.xrecer.com/blogs/article/xr1-firmware-1-1-our-first-update) describe 51 additions. Adding those again would risk double counting.
- The [I/O chapter](https://wiki.xrecer.com/docs/io-spec/index.html) reports mic preamp gain of 0–60 dB. The [FAQ](https://www.xrecer.com/pages/faq) lists +15, +25 and +55 dB. The [specification chapter](https://wiki.xrecer.com/docs/specifications/index.html) gives a 450 GFLOPS GPU rating while the FAQ cites 45 for the beta manual. Actual settings and performance need verification.
- The [product page](https://www.xrecer.com/products/xr1) describes USB desktop control. The [FAQ](https://www.xrecer.com/pages/faq) still calls the editor a future release. The Windows driver and cloud account do not establish a working editor.

<!-- model-images:XRecer::XR1 begins -->
<details>
<summary>Product pictures — top and rear ports</summary>

**XRecer XR1 control face**

[![XRecer XR1 control face](images/xrecer-xr1-top-39da5bde718f.png)](images/xrecer-xr1-top-39da5bde718f.png)

[Image source](https://wiki.xrecer.com/img/manual/image1.png). The manual shows a color interface and eight numbered LED rings. This is a panel illustration. A powered unit photographed straight from above remains unverified.

**XRecer XR1 rear connections**

[![XRecer XR1 rear connections](images/xrecer-xr1-rear-01d9609de47d.png)](images/xrecer-xr1-rear-01d9609de47d.png)

[Image source](https://wiki.xrecer.com/img/manual/image2.png). The rear illustration shows the full connector edge, including both EXP inputs and the AC inlet. A hardware photograph is still needed.

</details>
<!-- model-images:XRecer::XR1 ends -->
