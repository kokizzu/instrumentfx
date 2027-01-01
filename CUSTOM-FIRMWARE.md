# Custom firmware for multi-effects processors

[InstrumentFX](README.md) · [Official firmware updates](FIRMWARE-UPDATES.md)

Each model links to its stock specifications. Each firmware name links to the project or release notes. A **patch** modifies a specific factory version. A **replacement** runs a different program on the pedal. Later factory releases may include some of these features.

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
    3. [Pedalboard](brand/HEADRUSH.md#pedalboard)
        1. [NAM Mod for Legacy HeadRush](https://github.com/lolgab/mods-for-legacy-headrush) — patch for 2.7
            1. Add NAM and NAM TWO as separate distortion choices while retaining Anxiety OD. Two instances of each allow up to four NAM blocks per rig.
        2. [Forge Patch Mod](https://github.com/SiulGalvan/Headrush-Forge-Patcher) — patch for 2.7
            1. Add NAM playback, on-screen pedal graphics and bidirectional MIDI integration with the project’s modified desktop editor.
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
4. **Line 6**
    1. [Helix Floor](brand/LINE6.md#helix-floor)
        1. [HX Unbound Floor](https://github.com/Suddl3/hx-unbound-floor) — experimental patch for 3.80.0
            1. Run Neural Amp Modeler (NAM) A2 Lite captures as amp blocks on the Floor. The optional interface adds input and output meters and a QWERTY keyboard for naming presets.
    2. [Helix LT](brand/LINE6.md#helix-lt)
        1. [Helix LT NAM](https://github.com/andreidevs/helix-lt-nam) — experimental patch for 3.80.0
            1. Select a NAM A2 Lite capture as an amp block. The author confirmed playback on one LT. Two NAM blocks on the same path remain unverified.
    3. [HX Effects](brand/LINE6.md#hx-effects)
        1. [HX Effects NAM, Amps and Effects](https://github.com/scottlynn73/hx-effects-nam-lite) — experimental patch for 3.80.0
            1. Add amp and cabinet modeling to the effects-only unit. The amp builds expose 111 amps, 112 preamps and 41 legacy cabinets, with up to two cabinets per preset.
            2. Load NAM A2 Lite captures via IR slots and select the NAM block under mono distortion.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Run a capture with tone controls after the model. An owner tested an earlier build on HX Effects. The author marks the newer loudness change as untested on this unit.
    4. [HX Stomp](brand/LINE6.md#hx-stomp)
        1. [HXtra](https://github.com/wisemandenny/hxtra) — patch for [3.80.0](https://github.com/wisemandenny/hxtra/blob/main/docs/building.md)
            1. Increase snapshots from three to six per preset. Tap the active snapshot switch to change banks.
            2. Use holds on FS1–FS5 for extra actions, including virtual switches FS6–FS10. See DSP use for each block and the total.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Run NAM directly in the amp section, with up to three NAM blocks in the author’s tests. Converted captures occupy user IR slots.
    5. [HX Stomp XL](brand/LINE6.md#hx-stomp-xl)
        1. [Stomp DXL](https://github.com/FredBend/stomp-dxl) — beta patch for 3.80.0
            1. Increase snapshots from four to eight per preset. Use all eight switches for effects and give a switch a second action on hold.
        2. [NAM A2 Lite for HX](https://github.com/nocaseguy/hx-stomp-nam-lite) — patch for 3.80.0
            1. Add NAM captures to the amp menu. Earlier builds ran on an XL. The author has yet to test the ten-knob build on this model.
    6. [POD Go](brand/LINE6.md#pod-go-and-pod-go-wireless)
        1. [NAM A2 Lite for POD Go](https://github.com/tavishrox/pod-go-nam-lite) — experimental patch for 2.50
            1. Run a NAM capture in the amp block and expand from four snapshots to six. Hybrid mode puts snapshots and stomps side by side.
            2. The [project guide](https://tavishrox.github.io/pod-go-nam-lite/web/pod-go/) reports testing on the Wireless and a shared firmware file. POD Go Edit only shows the first four snapshots.
    7. [POD Go Wireless](brand/LINE6.md#pod-go-and-pod-go-wireless)
        1. [NAM A2 Lite for POD Go](https://github.com/tavishrox/pod-go-nam-lite) — experimental patch for 2.50
            1. Select NAM captures by name and use six snapshots instead of four. The project reports testing six snapshots and mixed stomp/snapshot controls on the Wireless.
5. **M-VAVE**
    1. [ANN Blackbox](brand/M-VAVE.md#ann-blackbox)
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
    2. [CUBE BABY AC](brand/M-VAVE.md#cube-baby-ac)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — acoustic test build
            1. Expand the acoustic pedal’s choice of effects to 44. The AC build omits the Bass Driver and B7K effects.
    3. [CUBE BABY BASS](brand/M-VAVE.md#cube-baby-bass)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — U39.20 test build
            1. Add guitar effects to the bass pedal’s selection. The shared library includes 46 effects, among them Bass Driver and B7K.
    4. [CUBE BABY (electric guitar)](brand/M-VAVE.md#cube-baby-electric)
        1. [UltraRig for Cube Baby](https://ultrarig.app/cube) — U39.20 test build
            1. Use the same 46-effect library as the bass edition, including Bass Driver and B7K on the guitar unit.
    5. [Pocket Amp](brand/M-VAVE.md#pocket-amp)
        1. [Pendel](https://github.com/hugelton/Pendel) — replacement
            1. Record and overdub a nine-second tape loop with the volume buttons. The loop sets the tempo for a metronome with adjustable meter.
            2. Choose freely among pitch, modulation, delay and drive effects in three slots before the amp.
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
6. **MOOER**
    1. [Prime M2](brand/MOOER.md#prime-m2)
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
8. **Sonicake**
    1. [Pocket Master QME-10](brand/SONICAKE.md#pocket-master-qme-10)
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
    2. [Smart Box QME-20](brand/SONICAKE.md#smart-box-qme-20)
        1. [Smart Box CFW 1.5](https://smartbox-cfw.guitar-training-generator.com/) — patch for 1.0.6, tested on one unit
            1. Switch between a base sound and two scenes from the footswitches or MIDI, and monitor DSP load on the pedal.
            2. Expand both the user IR and Tone Catch banks from five slots to ten each. Reverting to stock erases both banks.
9. **Valeton**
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
    2. [GP-50](brand/VALETON.md#gp-50)
        1. [Valeton English Patch](https://github.com/kosmo-sys/valeton-english-patch) — patch for Chinese-language GP-50 firmware 1.0.5
            1. Replace Chinese interface strings with English labels. The change is limited to the interface.
    3. [GP-100](brand/VALETON.md#gp-100)
        1. [OpenGP100](https://github.com/JonSnow1337/gp100-mods) — custom build with its own editor
            1. Put effects in any slot within the processing budget, combine two cabinets in one block and adjust microphone distance and position.
            2. Build your own effects in the project’s editor. Valeton’s editor cannot edit this firmware.
    4. [GP-150](brand/VALETON.md#gp-150)
        1. [OpenGP150](https://github.com/GalangKangin/OpenGP150) — replacement
            1. Recall four scenes and mix two amp models or two NAM captures in parallel.
            2. Use the project’s Poly Drop effect for downward shifts of 1–12 semitones. The developer describes it as polyphonic. This is a separate algorithm from stock Pitch.
        2. [Valeton Matrix R18](https://simonas.uk/valeton) — experimental patch for 1.1.1
            1. Change block types, repeat effects and bind footswitches independently within DSP and memory limits. Use the Matrix editor for the new blocks.
            2. Add bass synth, Minimoog and stereo balance effects. The author recommends saving on the unit first because Suite can mishandle stock presets.
        3. [VFX Firmware](https://github.com/ricardojlrufino/vfx-firmware/releases/tag/v0.1.0-alpha.2) — alpha 2 patch for 1.1.1
            1. Install third-party VFX effects alongside factory algorithms. This release lets an effect span multiple storage slots.
    5. [GP-180](brand/VALETON.md#gp-180)
        1. [Valeton Matrix R18](https://simonas.uk/valeton) — experimental patch for 1.1.1, offline checks only for R18 on this model
            1. Repeat effect types and set independent footswitch assignments. The GP-180 needs its own build. Hardware tests of the older WAH/AMP patch do not establish R18 support.
        2. [VFX Firmware](https://github.com/ricardojlrufino/vfx-firmware/releases/tag/v0.1.0-alpha.2) — alpha 2 patch for 1.1.1
            1. Install third-party VFX effects alongside factory algorithms. This release lets an effect span multiple storage slots.
    6. [GP-200](brand/VALETON.md#gp-200)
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
    7. [GP-200LT](brand/VALETON.md#gp-200lt)
        1. [GP-200 Patcher](https://github.com/tntexplosivesltd/gp200-patcher) — patch for LT 1.8.0
            1. Add a strobe tuner, carry tap tempo across presets and shorten the fade-in after a preset change. The author cites testing by LT owners.
        2. [GP-Snap LT](https://github.com/GrooveGurus/gp-snap) — alpha patch for LT 1.8.0, tested only in the emulator
            1. Recall four variations of a preset from an external MIDI controller using CC 80–83. The LT lacks the full-size unit’s A–D switches.
        3. [GP Forge](https://github.com/gpforge2026-svg/gpforge) — dedicated LT build. The [release notes](https://github.com/gpforge2026-svg/gpforge/blob/9562f15a74b78fd915eba0f685c8197a17cf7538/versoes.json) report emulator testing only for lt0.41.
            1. Recall eight scenes over MIDI and select a different amp for each scene in lt0.33.
            2. Add a second effect in each slot and split the signal into paths C and D in lt0.33.
10. **Zoom**
    1. [B1on](brand/ZOOM.md#b1on)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Customize the bass effect selection with compatible guitar effects or replace drum samples.
    2. [B1Xon](brand/ZOOM.md#b1xon)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Swap compatible guitar and bass effects and replace drum samples. Guitar amp effects may also require the shared driver module listed by the author.
    3. [G1on](brand/ZOOM.md#g1on)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Add compatible effects from the B1on, MS-50G or MS-60B to the stock guitar selection.
    4. [G1Xon](brand/ZOOM.md#g1xon)
        1. [Zoom Firmware Editor custom build](https://github.com/Barsik-Barbosik/Zoom-Firmware-Editor) — firmware builder for compatible ZDL effects only
            1. Exchange compatible effects with other ZDL pedals and substitute your own drum samples.
    5. [MS-50G](brand/ZOOM.md#ms-50g)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — original model only, built from MS-70CDR 2.10
            1. Split the signal into two parallel paths, mix them without using an effect slot and control parameters over USB MIDI.
            2. Assign knobs and the footswitch to live actions in Perform mode and record tempo-synced loops.
    6. [MS-60B](brand/ZOOM.md#ms-60b)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — original model only, built from MS-70CDR 2.10
            1. Run parallel paths with separate level, mute and solo controls. Use MIDI clock for tempo effects and record loops in whole bars.
    7. [MS-70CDR](brand/ZOOM.md#ms-70cdr)
        1. [MIDISTOMP](https://github.com/matujuice/zoom-ms-midistomp) — replacement based on 2.10 for the original model only
            1. Route the left and right inputs through independent effect chains, then mix them or send each bus to a separate output.
            2. Assign live controls in Perform mode, loop in sync with MIDI clock and check levels with a spectrum display or loudness meter.
