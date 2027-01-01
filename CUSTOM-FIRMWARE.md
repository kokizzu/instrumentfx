# Custom firmware for multi-effects processors

[InstrumentFX](README.md) · [Editor apps](EDITOR-APP.md) · [Official firmware updates](FIRMWARE-UPDATES.md) · [Web editors](WEB-EDITOR.md) · [Discontinued firmware](#discontinued-firmware)

Choose a model to see its stock specifications. The numbered entries under each firmware describe what changes, including any features you lose. Firmware links lead to project pages, release notes or demonstrations. Some builds are experimental or available only to their creators.

A **patch** modifies a specific factory version. A **replacement** runs a different program on the pedal. Later factory releases may include some of the same features.

**Before flashing,** check the exact model, hardware revision and base firmware. Back up your presets and confirm how to restore the original firmware. This list summarizes developer documentation and reported tests as of 2027-01-01.

1. **HeadRush**
    1. [Gigboard](brand/HEADRUSH.md#gigboard)
        1. [NAM Mod for Legacy HeadRush](https://github.com/lolgab/mods-for-legacy-headrush) — patch for 2.7
            1. Play Neural Amp Modeler (NAM) captures in the Anxiety OD slot. The author reports testing this substitution on the Gigboard and labels the extra standalone blocks experimental.
        2. [Gigboard NAM Mod](https://github.com/iosumurillo/Gigboard_NAM_Source) — patch for 2.7
            1. Run NAM captures in the audio engine and add 13 effect pedals with touchscreen graphics. The project also adds five reverbs.
    2. [MX5](brand/HEADRUSH.md#mx5)
        1. [NAM Mod for Legacy HeadRush](https://github.com/lolgab/mods-for-legacy-headrush) — patch for 2.7
            1. Use the Anxiety OD slot to run NAM amp or pedal captures. The extra standalone NAM blocks remain untested on the MX5.
        2. [Forge Patch Mod](https://github.com/SiulGalvan/Headrush-Forge-Patcher) — patch for 2.7
            1. Control NAM models and levels on the touchscreen and use MXBRIDGE-lite for two-way MIDI editing. The bridge disables USB MIDI while USB audio is active.
        3. [MX5-flex](https://github.com/japes98/mx5-flex) — Flex Prime 5.2.0 port for MX5 only
            1. Add NAM playback, drums and the practice tool. Files transfer over USB. The port lacks Wi-Fi, Bluetooth and cloud features, and the author has not tested USB audio.
        4. [MX5 VENENO v12](https://github.com/pagueobaixista-afk/headrush-mx5-veneno) — patch for 2.7
            1. Run up to four NAM blocks in a rig, including two A2 PRO and two LITE blocks. The [developer’s post](https://www.reddit.com/r/HeadRush/comments/1ymo4ew/im_a_bassist_and_built_a_custom_firmware_for_the/) describes the bass setup.
            2. Add 17 effects, including Drop Starcz with capo and mix controls. Trigger switches on press and use Rig Hold to prevent accidental changes.
        5. [MX5 Bridge](https://github.com/TicT4x/MX-Edit) — firmware add-on for 2.7, paired with MX-Edit
            1. Edit the live signal chain over USB MIDI from Windows, macOS or Linux. Move blocks, manage rigs and back up setlists from the computer.
        6. [ReNexus 1.0.2](https://github.com/SiulGalvan/ReNexus) — MX5-only port using MX5 2.7 and Flex Prime 5.2.0
            1. Open the Flex Prime web editor on a computer over a local USB network connection, even when offline.
    3. [Pedalboard](brand/HEADRUSH.md#pedalboard)
        1. [NAM Mod for Legacy HeadRush](https://github.com/lolgab/mods-for-legacy-headrush) — patch for 2.7
            1. Add NAM and NAM TWO as separate distortion choices while retaining Anxiety OD. Two instances of each allow up to four NAM blocks per rig.
        2. [Forge Patch Mod](https://github.com/SiulGalvan/Headrush-Forge-Patcher) — patch for 2.7
            1. Add NAM playback, on-screen pedal graphics and bidirectional MIDI integration with the project’s modified desktop editor.
        3. [HeadRush Bridge](https://github.com/TicT4x/MX-Edit#headrush-pedalboard-beta) — beta add-on for 2.7
            1. Edit rigs live over USB MIDI with MX-Edit. The Pedalboard beta uses All Rigs and cannot edit songs in setlists.
2. **Hotone**
    1. [Ampero II Stomp MP-300](brand/HOTONE.md#ampero-ii-stomp-mp-300)
        1. [Dubshift Patch 1.1](https://dubshift.dev/patch) — alpha patch for 2.5.0
            1. Draw eight user drum patterns, align loop length to the beat and trigger fills or a temporary freeze by holding a footswitch.
            2. Automate parameters with two low-frequency oscillators (LFOs) per patch or move two controls together on a touchscreen XY pad.
        2. [Dubshift Stomp 2.2](https://dubshift.dev/stomp) — alpha replacement built from 2.5.0
            1. Play through four guitar chains alongside a drum sequencer and four synth parts. The project lists up to 11 different effects active in a preset.
    2. [Ampero Mini MP-50](brand/HOTONE.md#ampero-mini-mp-50)
        1. [Dubshift Patch 1.2](https://dubshift.dev/patch) — alpha patch for 2.2
            1. Store four scenes per patch, switch them by foot or MIDI and optionally glide between settings.
            2. Add ten effects including granular processing, freeze and pitch repeats. Tie loops to whole bars and automate parameters with two LFOs.
        2. [Dubshift Groovebox 2.2](https://dubshift.dev/groovebox) — alpha replacement built from 2.2
            1. Run two synths, a 64-step sequencer and four bar-synced loop clips alongside a nine-slot guitar chain.
        3. [AmperoMini-CFW](https://github.com/lucuha/AmperoMini-CFW) — source build
            1. Choose effects independently for all nine slots with Free Chain. Load up to 25 user IRs and 10 NAM A2 Lite models, and see DSP and memory usage.
        4. [HSM Studio 1.1](https://github.com/hsmariotti/HSM_AMPERO_MINI_FIRMWARE) — patch for 2.2
            1. Recall four scenes with onboard or external switches, keep tap tempo across presets and use global EQ. The [1.1 update](https://www.reddit.com/r/HotoneAmpero/comments/1ylqco2/update_hsm_custom_firmware_v11_and_new_hsm_editor/) also lets the editor back up scenes with presets.
        5. [kkerors mod](https://github.com/teslatess/kkerors-ampero-mini) — patch for 2.2
            1. Add an A/B screen with two named presets, each selectable by touch or footswitch. Customize tile and footswitch ring colors. Switching still has a gap.
        6. [Remap](https://github.com/MarcosToledo/remap) — patch for 2.2, [OG V5 and Machine V8](https://www.reddit.com/r/HotoneAmpero/comments/1yxic5t/ampero_mini_custom_firmware_update_now_two/) tested on hardware
            1. Assign an effect or group of effects to each footswitch and see the assignments on screen. Both editions use the same controls with different graphics. Installation erases user presets.
    3. [Ampero One MP-80](brand/HOTONE.md#ampero-one-mp-80)
        1. [Ampero One Custom Effects](https://github.com/ZakVander/ampero-one-custom-effects) — patch for 3.1, tested on the pedal
            1. Replace selected models in FX1 and FX2 with custom effects, including an asymmetric gate with an octave-up option and a distortion with a five-point shaping curve. Edit their parameters on the pedal or in the adapted editor.
3. **IK Multimedia**
    1. [TONEX ONE](brand/IK-MULTIMEDIA.md#tonex-one)
        1. [OpenRig](https://github.com/askitcommv-bit/openrig-tonex-one) — replacement for the original ONE, excludes the ONE Plus
            1. Play NAM A2 Lite captures, use two amps and cabinets, and arrange 14 blocks with parallel or frequency-split paths.
            2. Cycle through 2–16 slots with the onboard switch and let delay and reverb tails continue through preset changes.
        2. [ToneX One NAM firmware](https://github.com/johnborillo/tonex-one-cfw) — alternative firmware alongside stock, exact stock version unspecified
            1. Run two 48 kHz NAM A2 Lite amps together. A five-second footswitch hold returns to the original TONEX firmware until the next power cycle.
    2. [TONEX Pedal](brand/IK-MULTIMEDIA.md#tonex-pedal)
        1. [OpenRig](https://github.com/askitcommv-bit/openrig-tonex-one) — replacement for the full-size pedal since OpenRig 1.5.16
            1. Play NAM A2 Lite captures and blend two paths with independent levels, stereo pan and polarity. The full-size build supports the pedal’s DIN MIDI controls.
        2. [Stack Six](https://github.com/rclaycock/unstock/tree/main/stack-six) — experimental full-size IK129 build. The project publishes components and test notes.
            1. Choose among six stereo tremolo sounds at 48 kHz, including harmonic and optical tremolo. The developer tested the standalone signal path on the full-size pedal.
4. **Line 6**
    1. [Helix Floor](brand/LINE6.md#helix-floor) · [Discontinued port](#discontinued-firmware)
        1. [HX Unbound Floor](https://github.com/Suddl3/hx-unbound-floor) — experimental patch for 3.80.0
            1. Run Neural Amp Modeler (NAM) A2 Lite captures as amp blocks on the Floor. The optional interface adds input and output meters and a QWERTY keyboard for naming presets.
    2. [Helix LT](brand/LINE6.md#helix-lt)
        1. [Helix LT NAM](https://github.com/andreidevs/helix-lt-nam) — experimental patch for 3.80.0
            1. Select a NAM A2 Lite capture as an amp block. The author confirmed playback on one LT. Two NAM blocks on the same path remain unverified.
        2. [Helix LT NAM HGR3 V18](https://github.com/R3DMAC/helix-lt-nam) — experimental build requiring the matching HX Edit V18
            1. Play converted captures with a recurrent model and cabinet convolution. This repurposes user IR slots 1–8.
    3. [HX Effects](brand/LINE6.md#hx-effects)
        1. [HX Effects NAM, Amps and Effects](https://github.com/scottlynn73/hx-effects-nam-lite) — experimental patch for 3.80.0
            1. Add amp and cabinet modeling to the effects-only unit. The amp builds expose 111 amps, 112 preamps and 41 legacy cabinets, with up to two cabinets per preset.
            2. Load NAM A2 Lite captures via IR slots and select the NAM block under mono distortion.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Run a capture with tone controls after the model. An owner tested an earlier build on HX Effects. The author marks the newer loudness change as untested on this unit.
        3. [NAM A2 Lite for HX Effects](https://github.com/tavishrox/pod-go-nam-lite) — experimental 3.80.0 patch
            1. Use up to three NAM blocks per preset and six snapshots. Optional builds also add amp, preamp and classic cab models.
    4. [HX One](brand/LINE6.md#hx-one)
        1. [Flux Momentary](https://github.com/andrewthirtythree-collab/hxone-mod) — patch for 3.83.0a
            1. Activate FLUX only while holding TAP/FLUX. Release the switch to return to the original sound. The two stock tap and toggle modes remain available.
    5. [HX Stomp](brand/LINE6.md#hx-stomp)
        1. [HXtra](https://github.com/wisemandenny/hxtra) — patch for [3.80.0](https://github.com/wisemandenny/hxtra/blob/main/docs/building.md)
            1. Increase snapshots from three to six per preset. Tap the active snapshot switch to change banks.
            2. Use holds on FS1–FS5 for extra actions, including virtual switches FS6–FS10. See DSP use for each block and the total.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Run NAM directly in the amp section, with up to three NAM blocks in the author’s tests. Converted captures occupy user IR slots.
        3. [hx-stomp-nam](https://github.com/nocaseguy/hx-stomp-nam) — experimental replacement loaded into RAM on the three-switch Stomp
            1. Run an A2 Full model on the Stomp’s DSP without permanently changing the firmware. This proof of concept sums the inputs to mono and has no preset storage. Restarting restores the stock system.
        4. [StompMod 1.2.0](https://github.com/gati263/stompmod) — experimental HXtra fork for 3.80.0
            1. Show all six snapshot names in their own colors on the home screen. Add model pictures to the editor and model browser and show a beat indicator next to the tempo.
        5. [HXtra bass](https://github.com/muetze-online/hxtra-bass/tree/v1.2.1-bass.6) — v1.2.1-bass.6 for the standard Stomp
            1. Mix the dry bass signal back into Path A at the output and save the DI level per preset. Use crossover controls on distortion blocks to keep low notes clear.
        6. [HXtra Select](https://github.com/karamican/hxtra-select) — configurable 3.80.0 patch for the standard Stomp
            1. Select six snapshots, long-press controls, compressor gain-reduction meters and a DSP meter independently. The experimental Global EQ shelf still needs hardware verification.
    6. [HX Stomp XL](brand/LINE6.md#hx-stomp-xl)
        1. [Stomp DXL](https://github.com/FredBend/stomp-dxl) — beta patch for 3.80.0
            1. Increase snapshots from four to eight per preset. Use all eight switches for effects and give a switch a second action on hold.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Add NAM captures to the amp menu. Earlier builds ran on an XL. The author has yet to test the ten-knob build on this model.
        3. [HXtraXL 1.0](https://github.com/shorthop-dtgl/HXtraXL) — patch for 3.80.0
            1. Expand to six snapshots, add two-slot NAM A2 Lite support and display DSP use and compressor gain reduction. HX Edit preset exports preserve only the first four snapshots.
    7. [POD Go](brand/LINE6.md#pod-go-and-pod-go-wireless)
        1. [NAM A2 Lite for POD Go](https://github.com/tavishrox/pod-go-nam-lite) — experimental patch for 2.50
            1. Run a NAM capture in the amp block and expand from four snapshots to six. Hybrid mode puts snapshots and stomps side by side.
            2. The [project guide](https://tavishrox.github.io/pod-go-nam-lite/web/pod-go/) reports testing on the Wireless and a shared firmware file. POD Go Edit only shows the first four snapshots.
        2. [POGO](https://github.com/soundshed/pogo) — controller replacement tested on a POD Go originally running 2.50
            1. Repurpose the switches, buttons, encoders, volume knob and expression pedal as configurable USB MIDI controls with up to eight profiles. This replaces the guitar processor’s usual audio workflow.
        3. [PodGO PRO](https://www.reddit.com/r/Line6podgo/comments/1y5mj2f/podgo_pro/) — personal 2.5 mod demonstrated by its creator, no public build in the announcement
            1. Replace the normal views with an eight-stomp layout, a six-snapshot layout and a BPM indicator.
    8. [POD Go Wireless](brand/LINE6.md#pod-go-and-pod-go-wireless)
        1. [NAM A2 Lite for POD Go](https://github.com/tavishrox/pod-go-nam-lite) — experimental patch for 2.50
            1. Select NAM captures by name and use six snapshots instead of four. The project reports testing six snapshots and mixed stomp/snapshot controls on the Wireless.
5. **M-VAVE**
    1. [ANN Blackbox](brand/M-VAVE.md#ann-blackbox) · [Discontinued patch](#discontinued-firmware)
        1. [UltraRig](https://github.com/manuaguirre9/ultrarig) — replacement, alpha 15 for 016, 017, 019, 020, 022 or 023. The author marks 022 as still in testing.
            1. Branch the signal into parallel paths, load NAM A2 Lite captures and recall four scenes within each of 32 presets.
        2. [COMPUTE](https://github.com/alexknip-volgastimme/compute-blackbox) — replacement
            1. Turn a held chord into a 16-step pitch sequence with PITSCHMASCHINE, or freeze a note into a stereo texture.
            2. Put scenes or presets on the footswitches in Live mode. Store up to eight banks of 40 presets if space permits.
        3. [Yet Another FX (YAFX)](https://github.com/daverage/yafx) — replacement
            1. Add polyphonic transposition, momentary Whammy, intelligent harmony and guitar synthesis beyond the stock shimmer and delay detuning.
        4. [Juice-Box](https://github.com/JPMViana/juicebox-nam-player) — replacement for capture playback
            1. Switch between A/B captures from six banks using the right footswitch. The pedal runs NAM A2 Lite and stores eight captures in total.
        5. [OpenPocket](https://github.com/isod89/openpocket) — proof of concept, Blackbox support in testing
            1. Build chains of up to 12 blocks with a NAM amp and user cabinet IRs, compared with six named stock modules.
        6. [TBBR – The Big Black Rig](https://github.com/mystery2312/tbbr) — experimental replacement requiring stock V19
            1. Run NAM A2 Lite and use 24 user IR slots. Arrange blocks on two rows of eight with parallel sections, store 48 presets and switch among eight scenes per preset.
        7. [BassBox Studio](https://victoramorim1308.github.io/openpocket/) — bass-focused OpenPocket fork
            1. Shape the sound with bass EQ and use a [crossover chorus](https://github.com/VictorAmorim1308/openpocket/blob/main/docs/BASS.md) that leaves low frequencies dry. The tuner reads the low B of a five-string bass.
        8. [ClankLab 2.6.0](https://github.com/Malatiel/ClankLab#blackbox-v20) — experimental V20-only firmware, untested on hardware
            1. Emphasize the attack of bass notes while keeping the low end clean. Compare the dry signal with processed settings using the footswitches.
        9. [Disposition](https://github.com/guysoft/disposition-mvave-blackbox-pedal) — experimental V17 build. See the [creator’s demo](https://www.reddit.com/r/guitarpedals/comments/1yg07k9/custom_firmware_for_the_mvave_blackbox_that_turns/).
            1. Capture a phrase after playing it, reverse or stretch the loop and process it through a separate wet channel with delay, reverb or pitch-shifted fragments.
        10. [Dream Synth OS](https://github.com/konradsobotadha-coder/dream-synth-os) — 0.9.0 beta 1
            1. Drive six synthesis engines directly from guitar audio without MIDI conversion. The synth replaces the usual amp and cabinet processing.
        11. [Gamüt](https://undertone.vinspee.me/) — Undertone guitar firmware, an OpenPocket fork. The browser installer excludes units that have run V22 or V23.
            1. Reorder 12 blocks, select from 12 neural amp models, load custom cabinet IRs and edit presets live from a browser.
        12. [PALETTE](https://undertone.vinspee.me/palette-guide.html) — second Undertone firmware, simulator tests only
            1. Combine 20 stereo effects in four reorderable modules with tap tempo and MIDI clock sync. Switching between PALETTE and Gamüt preserves their separate presets.
        13. [NEBULA](https://github.com/isod89/pocket-nebula) — OpenPocket-based replacement, requires stock earlier than V22
            1. Turn the last 5.9 seconds of guitar audio into layers of up to 32 short samples. Freeze a chord, reverse fragments or change their pitches independently.
        14. [POCKET METAL](https://github.com/isod89/pocket-metal) — OpenPocket-based replacement, requires stock earlier than V22
            1. Tune down in one-cent steps or a full octave and use a gate tailored to palm-muted riffs. The firmware includes 60 metal sounds.
        15. [POCKET SYNTH](https://github.com/isod89/pocket-synth) — OpenPocket-based replacement, requires stock earlier than V22
            1. Play a two-oscillator synth or arpeggiator from a normal guitar pickup. Poly mode uses 24 frequency bands to process chords.
        16. [blackbox-fm1](https://github.com/guysoft/blackbox-fm1) — experimental Felucca synth port for V17
            1. Turn the Blackbox into a hardware synthesizer with a remote control panel. The developer verified BLE MIDI communication on Linux. Audio performance with BLE active remains unmeasured.
        17. [BluesBox](https://github.com/Testing7B/BluesBoxSeed) — experimental OpenPocket fork
            1. Assign two groups of effects to the footswitches and set separate guitar and USB playback levels. The blues presets place compression after the cabinet to preserve the guitar volume knob’s control over breakup.
        18. [ettorebox](https://github.com/steponme82/ettorebox-site) — OpenPocket beta for V20 or earlier. The author’s editor remains available. The original firmware repository was unavailable at review.
            1. Save scenes with presets and edit the pedal in a browser over USB or Bluetooth. The editor can back up presets, scenes, captures and settings together.
    2. [CUBE BABY AC](brand/M-VAVE.md#cube-baby-ac)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — acoustic test build
            1. Expand the acoustic pedal’s choice of effects to 44. The AC build omits the Bass Driver and B7K effects.
    3. [CUBE BABY BASS](brand/M-VAVE.md#cube-baby-bass)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — U39.20 test build
            1. Add guitar effects to the bass pedal’s selection. The shared library includes 46 effects, among them Bass Driver and B7K.
    4. [CUBE BABY (electric guitar)](brand/M-VAVE.md#cube-baby-electric)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — U39.20 test build
            1. Use the same 46-effect library as the bass edition, including Bass Driver and B7K on the guitar unit.
    5. [Pocket Amp](brand/M-VAVE.md#pocket-amp) · [Discontinued builds](#discontinued-firmware)
        1. [Pendel](https://github.com/hugelton/Pendel) — replacement
            1. Record and overdub a nine-second tape loop with the volume buttons. The loop sets the tempo for a metronome with adjustable meter.
            2. Choose freely among pitch, modulation, delay and drive effects in three slots before the amp.
        2. [Lumen OS](https://github.com/28spawn/mvave-lumen-os/releases/tag/v0.2.2) — Pocket Amp 0.2.2. The Tank Pro has its own firmware file.
            1. Recall four scenes over [MIDI](https://github.com/28spawn/mvave-lumen-os/blob/main/MIDI.md), map controls differently per preset and switch ten slots independently.
            2. Save groups of blocks for reuse and adjust a three-band output EQ with low and high cuts.
        3. [BARFWARE](https://github.com/barfwave/barfware) — Pendel fork
            1. Record 15-second loops with a count-in and whole-bar quantization. Play through a bass amp model and choose among ten visualizers.
        4. [NIGHTSHADE](https://github.com/mhellar/nightshade-pocketamp) — Pendel fork
            1. Use one wheel to scratch a recorded loop, then freeze, slice, echo or pitch-bend the recording.
        5. [SKRATCH // WOB](https://github.com/mhellar/wobblelooperpocketamp) — Pendel fork
            1. Combine a wobble bass synthesizer with a scratch looper and trigger 36 temporary effects while playing.
    6. [TANK MINI](brand/M-VAVE.md#tank-mini)
        1. [HyperRig](https://github.com/danmigdev/hyperrig) — replacement for 011
            1. Store verse, chorus and solo sounds as scenes and switch between them while playing. The project’s simultaneous guitar and vocal setup requires its separate Raspberry Pi platform.
        2. [UltraRig](https://github.com/manuaguirre9/ultrarig) — replacement, alpha 15 for 009 or 011
            1. Add parallel branches and NAM A2 Lite playback. Each of the 32 presets can recall four scene variations.
    7. [TANK-B](brand/M-VAVE.md#tank-b)
        1. [UltraRig](https://github.com/manuaguirre9/ultrarig) — replacement, alpha 15 for v1 and v2 hardware on factory 100
            1. Split a bass signal into parallel branches and blend effects with a separate path. Add NAM A2 Lite capture playback and four scenes per preset.
    8. [TANK-G](brand/M-VAVE.md#tank-g)
        1. [UltraRig](https://github.com/manuaguirre9/ultrarig) — replacement, alpha 15 for v1 on 97/98 or v2 on 97/98/99
            1. Replace the fixed six-stage chain with editable parallel paths and NAM A2 Lite playback. Assign custom switch actions and recall four scenes per preset.
        2. [GHR AMBIENT](https://github.com/daneguitarist/ghr-ambient-tank-g) — replacement, tested on one v2 unit with 097
            1. Freeze or continuously sample the input into a granular effect, then add swelling repeats, tape warble and reverb. This repurposes the unit for ambient playing.
    9. [TANK-PRO](brand/M-VAVE.md#tank-pro)
        1. [Lumen OS (Tank Pro Edition)](https://github.com/28spawn/mvave-lumen-os) — replacement, [public alpha v0.2.3a](https://github.com/28spawn/mvave-lumen-os/releases/tag/v0.2.3a) for M-VAVE hardware only. Rebrands such as LEKATO are unsupported.
            1. Recall four scenes per preset with the footswitches or [MIDI CC 81](https://github.com/28spawn/mvave-lumen-os/blob/v0.2.3a/MIDI.md) values 0–3. Preset capacity drops from [120 on stock firmware](https://www.m-vave.com/product?id=tank-pro) to 64.
            2. Give FS1–FS4 different jobs in each preset. [Lumen Companion](https://github.com/28spawn/mvave-lumen-os/blob/v0.2.3a/USER_GUIDE.md) maps switches to individual effect parameters and supports press, hold and release actions.
            3. Arrange 12 block positions across eight routing layouts, including parallel paths for a NAM amp and the Polyvoice Synth. The stock chain has ten modules.
            4. Load stereo cabinet IRs up to 4,096 taps at 48 kHz. Stock firmware accepts 1,024 or 2,048 samples in mono at 44.1 kHz.
            5. Match one or all presets to a target loudness using a five-second guitar recording. Check the result on the built-in LUFS meter.
        2. [M-Vave Tank Pro custom firmware](https://github.com/KristjanKruusPriv/m-vave-custom-firmware) — experimental Hard Gate patch for 040
            1. Change the factory gate threshold. The [hardware test](https://github.com/KristjanKruusPriv/m-vave-custom-firmware/blob/main/docs/tank-pro-firmware-workflow.md) confirmed the optional HYST GATE display label. The author provides no audio comparison.
6. **MOOER**
    1. [GE150 original](brand/MOOER.md#ge150-original)
        1. [OpenGE150](https://github.com/dtnprt/OpenGE150) — experimental replacement for the original GE150, tested on the [developer’s pedal](https://www.reddit.com/r/guitarpedals/comments/1ymzbr8/openge150/)
            1. Play NAM A2 Lite captures and assign a different cabinet IR to each stereo output. The replacement has 32 presets and omits the factory models.
            2. Load captures and IRs in a browser and send or receive program changes and control changes over USB MIDI.
    2. [GE200 original](brand/MOOER.md#ge200-original)
        1. [GE200 Wet/Dry Firmware v2](https://github.com/YeziiOxO/ge200-wet-dry-firmware) — patch for 2.0.3
            1. Set each physical output to wet, dry or a custom mix. Monitor your processed tone from one jack and record the dry signal from the other without using the GE200 as your USB interface.
    3. [Prime M2](brand/MOOER.md#prime-m2)
        1. [MIDI Clock BPM Sync](https://github.com/andymann/mooer-prime-m2-custom-firmware) — patch tested on V100
            1. Sync tempo-based effects to clock received over the 3.5 mm TRS MIDI input. The pedal updates its tempo automatically, saving manual taps.
7. **NUX**
    1. [MG-30](brand/NUX.md#mg-30)
        1. [Scissors](https://github.com/P13r00/scissors) — beta patch for English GEN2 firmware 1.0.5 only
            1. Split and recombine the chain at arbitrary blocks with a separate level per path. Keep delay and reverb parallel even when separated.
            2. Assign groups of effects to DOWN, UP and CTRL. Map each expression pedal to three parameters per scene with separate limits. The author flags combined tap-and-hold control as untested.
    2. [Mighty Plug MP-2](brand/NUX.md#mighty-plug-mp-2)
        1. [NUX IR Patcher](https://github.com/tuntorius/nux-ir-patcher) — custom build from 1.5.2, 2.1, 2.2 or 2.3
            1. Replace any of the 19 factory cabinet IRs with your own. The patcher pads or trims each IR to 2,048 samples. This replaces existing slots without increasing the slot count.
    3. [Mighty Plug Pro MP-3](brand/NUX.md#mighty-plug-pro-mp-3)
        1. [mighty-nam](https://github.com/santismo/mighty-nam) — NAMLNK29 revision 2 patch for MP-3 firmware 3.0.5
            1. Use NAM A2 Lite captures in place of the stock amp block. The original amp models become unavailable, while supported NUX effects remain in the chain.
            2. Record 30- or 60-second loops, overdub in independent lanes and undo or redo takes.
8. **Sonicake**
    1. [Matribox II Pro QME-200](brand/SONICAKE.md#matribox-ii-pro-qme-200)
        1. [waveod](https://github.com/zxmarcos/waveod) — replacement for the Pro. The author reports hardware tests and uses an emulator in the [video demo](https://www.youtube.com/watch?v=8go2jCv1maM).
            1. Expand Clone storage from 10 to 33 slots, play native NAM captures and capture an amp or drive through the FX loop without a computer.
            2. Switch among four scenes per preset, build parallel chains on a two-row grid and shift whole chords with Poly Shift.
    2. [Matribox II QME-100](brand/SONICAKE.md#matribox-ii-qme-100)
        1. [UmbraFx](https://github.com/Mgrpoisom/matribox-2-custom-) — patch for 1.3.0, Community Edition tested on hardware
            1. Add an [11-pattern tremolo](https://www.youtube.com/shorts/mKqcDrvPcCY), Brazilian Portuguese menus and a white tap-tempo LED. The separate full edition adds Julianna modulation and scene changes with spillover.
        2. [Modo Cenas V2](https://github.com/William1max/matribox2-modo-cenas) — experimental patch for 1.3.0, tested on the QME-100
            1. Turn CTRL 1–3 into three mutually exclusive scenes. Each changes a group of bypass states. Tap the active switch again to return to the base preset. Models and knob values stay fixed.
    3. [Pocket Master QME-10](brand/SONICAKE.md#pocket-master-qme-10)
        1. [Pocket Master CFW](https://pocketmaster-cfw.guitar-training-generator.com/) — patch for 1.3.3
            1. Recall two scenes plus the base sound per preset, change parameters over MIDI and keep delay and reverb tails between scenes.
            2. Expand the amp list from 22 to 38 and double user storage to ten IRs and ten Clones. The first upgrade from stock erases user IRs and Clones. Keep copies for reloading.
        2. [VFX Firmware for Pocket Master](https://github.com/ricardojlrufino/vfx-firmware/releases/tag/PocketMaster_CFW1.5.1_vfx_v0.1.0-alpha1) — alpha built on CFW 1.5.1 and stock 1.3.3
            1. Load individual effects over USB without reflashing for each one. They overwrite Clone slots. The author warns that selecting an effect as an amp capture could produce loud noise.
        3. [KS Mod (Bass & Synth Edition)](https://github.com/ksdev28/Pocket-Master-CFW--KS-Mod--CustomFirmware) — experimental fork of CFW 1.0.2 on stock 1.3.3
            1. Add five bass and synth modules, namely MicroSynth, OC-2 Oct, J-60 Chorus, Tone Hammer and Ages OD.
        4. [pmaudio](https://github.com/0TheRain0/pmaudio) — replacement application tested with 1.3.3 and CFW 1.5.1
            1. Run a NAM A2 Lite amp on the main chip, load captures as files over USB and turn the two side buttons into USB MIDI controllers.
        5. [Pocket Master USB Routing](https://github.com/TateKim/pocket-master-custom-firmware) — test patch for 1.3.3
            1. Record guitar and computer playback on separate USB channels, mix them in stereo or select the source for each channel independently.
        6. [Pocket Master English UI](https://github.com/hitriy/pm-patch) — patch for Chinese-market 1.3.3
            1. Display the built-in English interface on a unit that normally shows Chinese menus.
        7. [PLEROMA](https://github.com/2ononen/Pleroma) — alternative firmware
            1. Generate evolving ambient backing with drones, chords and textures while the guitar continues through the unit’s effects.
        8. [Pocket Master NAM CFW 1.0](https://pocketmaster-cfw.guitar-training-generator.com/namcfw/) — standalone NAM edition, tested on one unit
            1. Play the A2 Lite network from a NAM capture directly at 48 kHz with 20 model slots. This version drops the stock amps and most effects to free processing power.
        9. [brambleOS](https://github.com/ritwickd35/brambleOS) — experimental build on [community CFW 1.0.2](https://altstrument.org/firmware/sonicake-pocket-master/brambleos)
            1. Use a [multistage Clone engine](https://github.com/ritwickd35/brambleOS/blob/main/CHANGELOG.md) with a swappable cabinet, corrected pitch and octave effects, and additional tape, analog and slapback delays.
        10. [Pocket Master Wind Synth & Pedal](https://github.com/aomarudev/-pocket-master-wind-pedal) — V5 patch for 1.3.3
            1. Play a wind synth with breath control over Bluetooth MIDI and route it through the internal effects. The [page-turner mode](https://youtube.com/shorts/4C6Ks2ScNWE) sends left and right arrow keys to an iPad.
        11. [Molecular](https://github.com/nzimas/molecular) — experimental sound generator
            1. Generate sounds using FM synthesis or physical models, then combine up to five effects and randomize their connections and parameters.
        12. [PocketStack](https://github.com/rclaycock/unstock/tree/main/pocketstack) — experimental build with public components and test notes
            1. Combine Brown ’61 tremolo with delay, plate reverb and a monophonic tuner. This build sends the same mono signal to both headphone channels.
        13. [HAGIWO XOX Groovebox](https://note.com/solder_state/n/n8694082ca1a7) — [demonstration](https://youtu.be/XfmMnUeqyA4) only. The creator does not distribute the firmware.
            1. Repurpose the pedal as a 16-step acid synth and rhythm machine with slide, distortion and delay.
    4. [Smart Box QME-20](brand/SONICAKE.md#smart-box-qme-20)
        1. [Smart Box CFW 1.5](https://smartbox-cfw.guitar-training-generator.com/) — patch for 1.0.6, tested on one unit
            1. Switch between a base sound and two scenes from the footswitches or MIDI, and monitor DSP load on the pedal.
            2. Expand both the user IR and Tone Catch banks from five slots to ten each. Reverting to stock erases both banks.
9. **Soran**
    1. [Dual Stomp](brand/SORAN.md#dual-stomp)
        1. [Open Stomp](https://github.com/JackMechem/open-stomp-firmware) — replacement tested on one Dual Stomp
            1. Build a chain of up to 12 blocks, repeat effects and split into two parallel paths. Assign the onboard expression pedal to individual parameters.
            2. Store four scenes per preset and let delay and reverb tails ring through scene changes. Back up stock presets first because the formats differ.
    2. [Dual Stomp Lite](brand/SORAN.md#dual-stomp-lite)
        1. [Open Stomp](https://github.com/JackMechem/open-stomp-firmware) — replacement tested on one JME-02. See the [developer’s overview](https://www.reddit.com/r/NAM_NeuralAmpModeler/comments/1yixym7/opensource_custom_firmware_for_the_soran_dual/).
            1. Use up to 12 freely ordered blocks with duplicates and two parallel paths. Recall four scenes per preset and place the looper before or after the effects.
    3. [Tiny Stomp](brand/SORAN.md#tiny-stomp)
        1. [Open Stomp](https://github.com/JackMechem/open-stomp-firmware) — replacement tested on one Tiny Stomp. See the [Tiny Stomp demo](https://www.youtube.com/watch?v=gQ9hoj_p1VI).
            1. Run native NAM A2 Lite captures in a 12-block chain with parallel routing and four scenes per preset. Assign an external pedal or footswitch through the EXP/CTRL jack and map commands over USB or Bluetooth MIDI.
        2. [Open Stomp with ITG-DROP](https://www.youtube.com/watch?v=_qzmlhGO6gk) — custom DSP build demonstrated by ISAMU the guitar
            1. Add polyphonic down-tuning to Open Stomp. The video tests the custom pitch shifter from one semitone down to a full octave.
10. **Valeton**
    1. [GP-5](brand/VALETON.md#gp-5)
        1. [Frost](https://github.com/freelender/frost-gp5) — replacement, preview
            1. Arrange presets into song parts and setlists. Step through the parts with the single footswitch or select songs via MIDI.
            2. From 0.4.0, play NAM A2 Lite directly at 48 kHz with 55 capture slots. The stock GP-5 uses SnapTone conversion.
        2. [NAM Loader](https://github.com/OpenGP5/NAM-Loader) — replacement
            1. Dedicate the GP-5 to native A2 Lite playback with 30 captures and 12 cabinet impulse responses (IRs). You get eight presets and a smaller chain with gate and EQ.
        3. [Dreamcatcher](https://github.com/OpenGP5/Dreamcatcher) — replacement
            1. Grab the last few seconds you played, reverse or stretch the loop, then feed it into a granular delay and octave reverb.
        4. [ZENITH GP5](https://stratumaudio.github.io/zenith-gp5.html) — replacement, one edition at a time
            1. Choose an acoustic build with body IRs for piezo pickups, an electric build with amp and drive models, or a bass build with crossover drive and a direct signal blend.
        5. [Frost RU R21.1](https://github.com/lmarkdemon-cmyk/Frost-RU-GP5) — experimental Frost build
            1. Map one or several effects to each of the Chocolate Plus A–D switches per preset. The GP-5 displays which effects are active.
        6. [HALO](https://klangweltaudio.github.io/halo/) — Klangwelt Audio looper firmware
            1. Record and overdub guitar loops, undo layers, play in reverse and add delay or reverb. An optional Chocolate Plus gives direct foot control.
        7. [Terror Studio](https://github.com/felipe2tecnologia/terror-studio) — Frost-based firmware with a browser companion
            1. Set the GP-5 LED to show recording, overdubbing or playback. The companion runs a four-track synchronized looper on the computer using the GP-5 as its USB audio interface.
        8. [GP-5 em Português](https://github.com/pagueobaixista-afk/valeton-gp5-ptbr) — 1.0.6 patch tested on a GP-5
            1. Replace the Chinese menu choice with Brazilian Portuguese while keeping English available.
        9. [Valeton GP-5 English Patch](https://github.com/youlsaion/valeton-gp5-english-patch) — 1.0.6 fork of the [multi-model patch](https://github.com/kosmo-sys/valeton-english-patch)
            1. Translate Chinese interface strings into English on GP-5 units with Chinese menus. Reinstalling stock firmware removes the translation.
        10. [OpenGP5 Tremolo](https://github.com/OpenGP5/OpenGP5/tree/main/firmwares/tremolo) — example replacement in OpenGP5 1.0
            1. Turn the GP-5 into a four-preset tremolo with sine, triangle and square waves. Switch presets and adjust rate, depth and waveform over USB or Bluetooth MIDI.
    2. [GP-50](brand/VALETON.md#gp-50)
        1. [Valeton English Patch](https://github.com/kosmo-sys/valeton-english-patch) — patch for Chinese-language GP-50 firmware 1.0.5
            1. Replace Chinese interface strings with English labels. The change is limited to the interface.
        2. [Peppercorn](https://github.com/sfranjou/Peppercorn) — patch for 1.1.0
            1. Run two LTTC captures together or pair one capture with a cabinet IR. Assign parameters to the home knobs or footswitches, and engage effects automatically when moving the expression pedal.
            2. Add Auto Swell, Cloud Verb, CPU usage and gain-reduction meters for the gate and compressors.
        3. [PBx Guitar](https://github.com/psbarrales/PBx-Guitar) — source-only fork of Peppercorn for 1.1.0
            1. Save three scenes per preset. Use the two footswitches to step through saved scenes and switch among scene, stomp and preset navigation.
        4. [GP-50 Custom Firmware by Dokken](https://github.com/MarioSanzRodrigo/gp50-custom-studio) — Sunset Drive 1.0 based on 1.1.0
            1. Recall a base sound and two scenes with independent volumes, blocks, parameters, IRs and NAM selections. Parameter-only changes can switch without a gap.
            2. Choose among seven home screens and use ten drum rhythms alongside the metronome.
        5. [GP-50 English UI](https://github.com/triumphcapricorn/valeton-gp50-english) — patch for Chinese-market 1.0.5 and 1.1.0
            1. Display English menus while retaining the effects and presets of the selected factory release. On 1.1.0 the patch uses Valeton’s own wording for 94 of the 127 translated strings.
    3. [GP-100](brand/VALETON.md#gp-100)
        1. [OpenGP100](https://github.com/JonSnow1337/gp100-mods) — custom build with its own editor
            1. Put effects in any slot within the processing budget, combine two cabinets in one block and adjust microphone distance and position.
            2. Build your own effects in the project’s editor. Valeton’s editor cannot edit this firmware.
        2. [Valeton English Patch](https://github.com/kosmo-sys/valeton-english-patch) — GP-100 script, untested on hardware
            1. Replace Chinese menu text with English. The developer lists the GP-100 script for community testing.
    4. [GP-150](brand/VALETON.md#gp-150)
        1. [OpenGP150](https://github.com/GalangKangin/OpenGP150) — replacement
            1. Recall four scenes and mix two amp models or two NAM captures in parallel.
            2. Use the project’s Poly Drop effect for downward shifts of 1–12 semitones. The developer describes it as polyphonic. This is a separate algorithm from stock Pitch.
        2. [Valeton Matrix R18](https://simonas.uk/valeton) — experimental patch for 1.1.1
            1. Change block types, repeat effects and bind footswitches independently within DSP and memory limits. Use the Matrix editor for the new blocks.
            2. Add bass synth, Minimoog and stereo balance effects. The author recommends saving on the unit first because Suite can mishandle stock presets.
        3. [VFX Firmware](https://github.com/ricardojlrufino/vfx-firmware/releases/tag/v0.1.0-alpha.2) — alpha 2 patch for 1.1.1
            1. Install third-party VFX effects alongside factory algorithms. This release lets an effect span multiple storage slots.
        4. [Footswitch Banks Mod](https://github.com/weertyixa/gp150-htfw) — firmware patch in GP-150 Studio, hardware operation unconfirmed
            1. Use a single tap on FS1 or FS2 to step through presets within a bank and a double tap to change banks.
        5. [GP-150 English UI](https://github.com/Swadesh1997/valeton-gp150-english) — experimental patch for 1.1.1, file checks only
            1. Select the English text already present in Chinese-market firmware to display the menus in English.
        6. [VFX GP-150 firmware](https://github.com/ricardojlrufino/vfx-gp150-firmware) — waveod-based replacement in development, separate from the VFX patch for 1.1.1
            1. Reorder 12 blocks, use four scenes per preset across 240 presets, and load 20 IRs and 20 NAM A2 Lite captures. Use the computer as an effects loop over USB.
            2. Install VFX effects in 150 slots without reflashing. The waveod polyphonic effects do not work on this port. The looper and expression pedal support remain untested.
    5. [GP-180](brand/VALETON.md#gp-180)
        1. [Valeton Matrix R18](https://simonas.uk/valeton) — experimental patch for 1.1.1, offline checks only for R18 on this model
            1. Repeat effect types and set independent footswitch assignments. The GP-180 needs its own build. Hardware tests of the older WAH/AMP patch do not establish R18 support.
        2. [VFX Firmware](https://github.com/ricardojlrufino/vfx-firmware/releases/tag/v0.1.0-alpha.2) — alpha 2 patch for 1.1.1
            1. Install third-party VFX effects alongside factory algorithms. This release lets an effect span multiple storage slots.
        3. [OpenGP180](https://github.com/freedomcomedelivery/OpenGP180) — R5.1 port of OpenGP150, tested on the author’s GP-180
            1. Use four scenes per preset and eight setlists of up to 32 songs each. Assign the third switch in Stomp or Hybrid mode and hold it in Live Set to advance a scene.
            2. Build a 12-block chain and load up to 15 NAM models, 10 IRs and eight custom effects.
    6. [GP-200](brand/VALETON.md#gp-200) · [Stock 1.9.3](https://www.valeton.net/firmware/#130-131-wpfd-gp-200-gp-200r-gp-200x) now [includes native NAM A2 Lite and Global TAP](https://guitarload.com.br/noticia/valeton-gp-200-nam-a2-lite-nativo-atualizacao/). Check each patch’s supported base version. Compatibility with 1.9.3 is unverified.
        1. [GP-200 Custom 0.8.5](https://github.com/Goaltoday/GP-200-FIRMWARE-MODS) — Goaltoday, patch for 1.8.0 or 1.8.2. [altstrument](https://altstrument.org/firmware/valeton-gp-200/gp-200-firmware-mods) also lists the GP-200X and R. The author excludes the GP-200JR and GP-200LT.
            1. Recall [eight scenes](https://github.com/Goaltoday/GP-200-FIRMWARE-MODS/blob/main/docs/scenes.md) plus the base sound per preset. Each scene can change parameters and bypass states while keeping the same models, order and routing.
            2. Use two effects from the [same family](https://github.com/Goaltoday/GP-200-FIRMWARE-MODS/blob/main/docs/effect-blocks.md), split the chain into two independently panned paths and see DSP usage on screen.
            3. Store up to 32 [48 kHz NAM A2 Lite models](https://github.com/Goaltoday/GP-200-FIRMWARE-MODS/blob/main/docs/NAM.md) and run one natively per preset. Even a bypassed NAM block occupies that slot.
            4. Add Drop Tune, build effects with FX Lab and assign separate on and off LED colors to each footswitch.
        2. [GP-200 Patcher](https://github.com/tntexplosivesltd/gp200-patcher) — patch for 1.8.0 or 1.8.2, including GP-200R and GP-200X
            1. Add a strobe view and footswitch tuning indicators. The in-tune window narrows from ±5 to ±1.5 cents.
            2. Carry tap tempo between presets and display the target patch or effect name on each footswitch label.
            3. Shorten the post-switch fade-in from 113 ms to 9 ms. Those figures measure the fade alone, not the full switching time.
        3. [GP-Snap](https://github.com/GrooveGurus/gp-snap) — patch for 1.8.2
            1. Save four [A–D scenes](https://github.com/GrooveGurus/gp-snap/blob/main/GUIDE.md#english) per preset with their own parameters, volume, BPM and CTRL assignments. Tap the active scene to return to the base sound.
            2. Add a second PRE effect. Up to 42 presets can use scenes or PRE 2. The guide reports freezes with experimental PRE 2 in version 1.0.0.
        4. [Global Tap Tempo](https://github.com/dkzT/gp200-tap-tempo-global) — patch for 1.8.2
            1. Keep the tapped BPM across both preset changes and power cycles. Stock 1.8.2 recalls the tempo saved in each preset.
        5. [AnalogRefactored](https://github.com/macdonald-davidg/AnalogRefactored) — replacement, beta for the GP-200 only
            1. Edit component values such as clipping diodes and capacitors in modeled circuits, and preview an effect’s CPU cost before adding it.
            2. Recall four scenes per patch and store ten user NAM A2 Lite captures for native playback. Unsupported stock effects drop out of imported patches.
        6. [GP Forge](https://github.com/gpforge2026-svg/gpforge) — separate from Goaltoday’s mod. [Firmware v65](https://github.com/gpforge2026-svg/gpforge/blob/9562f15a74b78fd915eba0f685c8197a17cf7538/versoes.json) requires GP Forge Editor v12 or later.
            1. Recall eight scenes per preset, run two effects in a slot and load up to 32 NAM A2 Lite captures with three-band EQ. [Live Studio](https://github.com/copperchain-labs/Live-Studio) documents these additions for v53 compared with stock 1.8.2.
            2. Program tremolo patterns of up to eight steps with individual volume levels. In v65, PULSES mode lets you set how many pulses each step plays.
            3. Above 90% DSP usage, v65 cuts lingering audio from the previous scene or preset first. If that is insufficient, it temporarily mutes one effect and displays MAX.
        7. [Estudio GP-200 2.18](https://github.com/megpietro3-blip/gp200lt-studio) — patch for 1.8.0 derived from Goaltoday Custom 0.8.4 per the [author’s post](https://www.reddit.com/r/ValetonGP2OO/comments/1yxvr6x/i_made_a_free_editorfirmware_for_gp200_gp200lt/)
            1. Store up to eight scenes per preset, adjust gain and volume on NAM blocks and mix two parallel paths with their own pan, polarity and delay. Only the LT build of Estudio 2.18 carries tap tempo across presets.
        8. [GP-200 Firmware English Patch](https://github.com/lshug/valeton-gp200-english-patch) — patch for Chinese-market 1.8.0
            1. Display English text on units locked to Chinese by replacing the menu strings. The developer plans to retire this patch.
    7. [GP-200LT](brand/VALETON.md#gp-200lt) · [Stock 1.9.1](https://www.valeton.net/firmware/#130-132-wpfd-gp-200lt-firmware) now [includes native NAM A2 Lite and Global TAP](https://guitarload.com.br/noticia/valeton-gp-200-nam-a2-lite-nativo-atualizacao/). Check each patch’s supported base version. Compatibility with 1.9.1 is unverified.
        1. [GP-200 Patcher](https://github.com/tntexplosivesltd/gp200-patcher) — patch for LT 1.8.0
            1. Add a strobe tuner, carry tap tempo across presets and shorten the fade-in after a preset change. The author cites testing by LT owners.
        2. [GP-Snap LT](https://github.com/GrooveGurus/gp-snap) — alpha patch for LT 1.8.0, tested only in the emulator
            1. Recall four variations of a preset from an external MIDI controller using CC 80–83. The LT lacks the full-size unit’s A–D switches.
        3. [GP Forge](https://github.com/gpforge2026-svg/gpforge) — dedicated LT build. The [release notes](https://github.com/gpforge2026-svg/gpforge/blob/9562f15a74b78fd915eba0f685c8197a17cf7538/versoes.json) report emulator testing only for lt0.41.
            1. Recall eight scenes over MIDI and select a different amp for each scene in lt0.33.
            2. Add a second effect in each slot and split the signal into paths C and D in lt0.33.
        4. [ANLX Custom Patch LT](https://github.com/4r6nys5zk6-sys/ANLX-200LT-PATCH) — 0.4.8 Community patch for LT 1.8.0
            1. Load NAM A2 Lite profiles, customize scene colors, view input and output meters and adjust global EQ with a spectrum display. The mod also adds Pitch Wham 5 and three wah models.
        5. [Estudio GP-200LT 2.18](https://github.com/megpietro3-blip/gp200lt-studio) — patch for LT 1.8.0 based on ANLX per the [author’s post](https://www.reddit.com/r/ValetonGP2OO/comments/1yxvr6x/i_made_a_free_editorfirmware_for_gp200_gp200lt/)
            1. Keep tapped tempo through preset changes and recall up to eight scenes within a preset. Build parallel A/B paths directly on the pedal, with mix, pan, polarity and delay controls.
        6. [GP-200 Firmware English Patch](https://github.com/lshug/valeton-gp200-english-patch) — LT 1.8.0 example supplied, LT hardware test unconfirmed
            1. Translate Chinese menu strings into English using the project’s LT-specific firmware file example.
11. **Zoom**
    1. [A1 FOUR](brand/ZOOM.md#a1-four)
        1. [Zoom FOUR tools – pitch-knob](https://github.com/spydon/zoom-four-tools/tree/main/firmware) — tested on one A1 FOUR
            1. Add pitch shift, feedback and ring modulation to every patch. Assign controls to the output screen’s knobs while retaining acoustic feedback suppression.
    2. [B1 FOUR](brand/ZOOM.md#b1-four)
        1. [zoom-rhythm](https://github.com/sahandevs/zoom-pedal-rhythm-editor) — patch for 2.00, listed by the developer who tested only the B1X FOUR
            1. Replace built-in drum grooves with your own patterns, including accents and custom time signatures.
    3. [B1on](brand/ZOOM.md#b1on)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Customize the bass effect selection with compatible guitar effects or replace drum samples.
    4. [B1X FOUR](brand/ZOOM.md#b1x-four)
        1. [zoom-rhythm](https://github.com/sahandevs/zoom-pedal-rhythm-editor) — patch for 2.00, tested on a B1X FOUR
            1. Program accented hits, choose the meter and number of bars, and replace multiple rhythm slots in one build.
    5. [B1Xon](brand/ZOOM.md#b1xon)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Swap compatible guitar and bass effects and replace drum samples. Guitar amp effects may also require the shared driver module listed by the author.
    6. [B3n](brand/ZOOM.md#b3n)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — ZD2 firmware builder, [B3n owner report](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor/issues/7#issuecomment-510689930)
            1. Add compatible guitar effects to the bass processor. The owner saw the new effects on firmware 2.00 after they failed to appear on 2.20.
    7. [G1 FOUR](brand/ZOOM.md#g1-four)
        1. [Mycelium USB Audio Bridge](https://github.com/Comet-Flower-Labs/mycelium-usb-audio) — patch installed from Windows 10 or 11
            1. Record directly to a computer in 16-bit, 44.1 kHz stereo over USB. Toggle USB audio from Settings and monitor through the pedal’s output.
        2. [zoom-rhythm](https://github.com/sahandevs/zoom-pedal-rhythm-editor) — patch for 2.00, listed by the developer who tested only the B1X FOUR
            1. Replace stock drum patterns with custom grooves. Set the time signature, bar count and steps per beat.
        3. [Comet Flower Full](https://github.com/Comet-Flower-Labs/comet-flower-updater) — full firmware and effects edition
            1. Add a CPU meter and effects including a two-second delay with spillover, a rotating speaker and a combined compressor, fuzz and flanger. The build replaces the effect library and factory presets.
    8. [G1on](brand/ZOOM.md#g1on)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Add compatible effects from the B1on, MS-50G or MS-60B to the stock guitar selection.
    9. [G1X FOUR](brand/ZOOM.md#g1x-four)
        1. [Mycelium USB Audio Bridge](https://github.com/Comet-Flower-Labs/mycelium-usb-audio) — patch installed from Windows 10 or 11
            1. Record the stereo output at 44.1 kHz, 16-bit over USB while monitoring through the output jack. The author confirms Windows and Linux recording.
        2. [zoom-rhythm](https://github.com/sahandevs/zoom-pedal-rhythm-editor) — patch for 2.00, listed by the developer who tested only the B1X FOUR
            1. Build custom backing rhythms with per-step accents and store them in the pedal’s existing drum slots.
        3. [Comet Flower Full](https://github.com/Comet-Flower-Labs/comet-flower-updater) — full firmware and effects edition
            1. Monitor CPU load while editing and use new drive, fuzz, amp, delay and rotary effects. This edition replaces factory presets and effects while retaining saved patches.
    10. [G1Xon](brand/ZOOM.md#g1xon)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Exchange compatible effects with other ZDL pedals and substitute your own drum samples.
    11. [G3](brand/ZOOM.md#g3)
        1. [PedalForge CabIR](https://github.com/jrgomessep/pedalforge) — patch tested on the original G3 running 2.10
            1. Replace Bomber with a cabinet loader for five 1,024-tap impulse responses.
    12. [G3n](brand/ZOOM.md#g3n)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — ZD2 firmware builder, [G3n owner report](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor/issues/58)
            1. Import compatible B3n effects into the guitar processor. The owner reported success with 2.00 and missing effects with 2.20.
    13. [G5](brand/ZOOM.md#g5)
        1. [PedalForge](https://github.com/jrgomessep/pedalforge) — patch tested on G5 firmware 1.20
            1. Replace stock effects with a NAM A2 Lite block and a cabinet loader for four IRs. The cabinet-only build holds up to 14 IRs.
    14. [MS-50G](brand/ZOOM.md#ms-50g)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — original model only, built from MS-70CDR 2.10
            1. Split the signal into two parallel paths, mix them without using an effect slot and control parameters over USB MIDI.
            2. Assign knobs and the footswitch to live actions in Perform mode and record tempo-synced loops.
        2. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for the original ZDL model
            1. Choose compatible ZDL modules from other Zoom pedals. Some owners report [missing effects after an update](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor/issues/31).
    15. [MS-60B](brand/ZOOM.md#ms-60b)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — original model only, built from MS-70CDR 2.10
            1. Run parallel paths with separate level, mute and solo controls. Use MIDI clock for tempo effects and record loops in whole bars.
        2. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for the original ZDL model
            1. Exchange compatible ZDL effects with other supported Zoom pedals, including guitar effects that use the matching shared driver.
    16. [MS-70CDR](brand/ZOOM.md#ms-70cdr)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — replacement based on 2.10 for the original model only
            1. Route the left and right inputs through independent effect chains, then mix them or send each bus to a separate output.
            2. Assign live controls in Perform mode, loop in sync with MIDI clock and check levels with a spectrum display or loudness meter.
        2. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for the original ZDL model
            1. Add compatible guitar or bass modules alongside chorus, delay and reverb. [User reports](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor/issues/11) describe freezes with some combinations.

## Discontinued firmware

1. **Line 6**
    1. [Helix Floor](brand/LINE6.md#helix-floor)
        1. [Helix Floor NAM Lite](https://github.com/savedadodo/helix-floor-nam-lite/tree/helix-floor) — **DISCONTINUED**. Development moved to [HX Unbound Floor](https://github.com/Suddl3/hx-unbound-floor). The original experimental patch for 3.80.0 was tested on one Floor and lacks later fixes.
            1. Select NAM A2 Lite captures from user IR slots in an amp block, with tone, presence and channel volume controls. The author measured about 35% of one DSP per NAM block.
2. **M-VAVE**
    1. [ANN Blackbox](brand/M-VAVE.md#ann-blackbox)
        1. [blackbox-nam-poc](https://github.com/seallegg/blackbox-nam-poc) — **DISCONTINUED**. The author archived this V20 proof of concept and reports crashes.
            1. Run an approximation of NAM A2 Lite inside a patched factory build. This disables factory amp models, and slots without a NAM capture play no amp.
    2. [Pocket Amp](brand/M-VAVE.md#pocket-amp) — The developer [retired all three builds](https://mmmerle.com/pocket-units/pocket-amp-onyx-discontinued/) and moved development to [Lumen OS](https://github.com/28spawn/mvave-lumen-os/releases/tag/v0.2.2).
        1. [Onyx](https://github.com/keremimo/melodee-fx) — **DISCONTINUED**. The link points to a source fork.
            1. Run neural amp captures in an eight-slot reorderable chain with 2,048-tap cabinet IRs and a 12-voice drum machine.
        2. [Andromeda](https://www.reddit.com/r/NAM_NeuralAmpModeler/comments/1xqu31q/pocket_amp_firmware_ecosystem_onyx_andromeda/) — **DISCONTINUED**. Development preview.
            1. Turn the pedal into an ambient processor with resonators, granular pitch shifting, a tape-style looper and a 16-step generative sequencer.
        3. [Icarus](https://www.reddit.com/r/NAM_NeuralAmpModeler/comments/1xqu31q/pocket_amp_firmware_ecosystem_onyx_andromeda/) — **DISCONTINUED**. Development preview.
            1. Control a two-oscillator synth with single guitar notes and play through a NAM model.
