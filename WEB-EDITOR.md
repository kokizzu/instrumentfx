# Web editors hosted by multi-effects processors

[InstrumentFX](README.md) · [Editor apps](EDITOR-APP.md) · [Custom firmware](CUSTOM-FIRMWARE.md) · [Kits and DIY processors](#kits-and-diy-processors)

The effects unit serves the editor at its own network address. Open that address in a browser to edit rigs, sounds or pedalboards. Some pedals use the USB cable as a local network link. A separate website such as [GP200 Studio](https://gp200studio.com/guide/overview), which controls a Valeton GP-200 over Web MIDI, falls outside this list.

## Multi-effects pedals

**HeadRush Core, Flex Prime and Prime** work on stock firmware. Join the same Wi-Fi network on both devices, then turn on **HeadRush Remote** in **Global Settings**. If the local name fails or two identical units share a network, use the [IP address shown on the pedal](https://support.headrushfx.com/en/support/solutions/articles/69000865767-headrush-fx-cannot-connect-to-the-headrush-remote).

**MOD Audio** pedals use USB networking. All three can be reached at `http://192.168.51.1` over USB. For wireless editing, plug in a [compatible USB Bluetooth dongle](https://wiki.mod.audio/wiki/Bluetooth) and join the pedal’s Bluetooth network, then open `http://192.168.50.1`.

1. **HeadRush**
    1. [Core](brand/HEADRUSH.md#core)
        1. [HeadRush Remote](https://support.headrushfx.com/en/support/solutions/articles/69000844140-is-revalver-5-a-software-editor-for-the-headrush-prime-hardware-) — Wi-Fi, introduced in [stock firmware 4.0.0](https://cdn.inmusicbrands.com/Software/SGEE/5/READ%20ME%20-%20HeadRush%20Core%20Firmware%20Update%20Instructions%20v5.0.0.pdf#page=5)
            1. Open `http://headrushcore.local` to edit effect blocks, save rigs and organize setlists.
            2. Use **Hardware Assign** to set up scenes, footswitches, expression controls and LED colors.
    2. [Flex Prime](brand/HEADRUSH.md#flex-prime)
        1. [HeadRush Remote](https://cdn.inmusicbrands.com/Software/SGEE/52/HeadRush%20Flex%20Prime%20-%20User%20Guide%20-%20v5.2.0.pdf#page=68) — Wi-Fi, [stock firmware](https://support.headrushfx.com/en/support/solutions/articles/69000862403-headrush-flex-prime-frequently-asked-questions)
            1. Open `http://headrushflexprime.local` to edit the signal path, adjust block parameters and save presets.
            2. Manage rigs and setlists or change hardware assignments from the browser.
    3. [MX5](brand/HEADRUSH.md#mx5)
        1. [HeadRush Remote (Flex Prime port)](https://cdn.inmusicbrands.com/Software/SGEE/5/HeadRush%20Flex%20Prime%20-%20User%20Guide%20-%20v5.0.0.pdf#page=58) — USB networking, **requires [ReNexus custom firmware](https://github.com/SiulGalvan/ReNexus)** with NexusNET
            1. Connect the MX5 to a computer by USB. NexusNET lets you open the pedal’s rig editor and adjust effect blocks without Internet access.
            2. The [ReNexus README](https://github.com/SiulGalvan/ReNexus#connectivity-modes) gives `http://192.168.7.2` for offline use. The [NexusNET 0.9.0 guide](https://github.com/SiulGalvan/ReNexus/blob/main/docs/README_nexusnet.md) lists `192.168.7.1`. Check which build you have.
            3. The [MX5 release](https://github.com/SiulGalvan/ReNexus/releases/tag/MX5) ports the Flex Prime 5.2 environment. Back up your rigs first. The developer warns that MX5 2.7 rigs can cause errors on 5.2.
    4. [Prime](brand/HEADRUSH.md#prime)
        1. [HeadRush Remote](https://cdn.inmusicbrands.com/HeadRush/FW/4/Finalized%20User%20Guides/HeadRush%20Prime%20-%20User%20Guide%20-%20v4.0.0.pdf#page=65) — Wi-Fi, introduced in [stock firmware 4.0.0](https://cdn.inmusicbrands.com/HeadRush/FW/4/Finalized%20Update%20Guide%20and%20Change%20Notes%20PDFs/READ%20ME%20-%20HeadRush%20Prime%20Firmware%20Update%20Instructions%20v4.0.0.pdf#page=3)
            1. Open `http://headrushprime.local` to change the signal path, adjust effects, save rigs and edit setlists.
            2. Use **Hardware Assign** to build scenes, choose footswitch colors and map footswitches or expression pedals.
2. **MOD Audio**
    1. [Duo](brand/MOD-AUDIO.md#duo)
        1. [MOD Web GUI](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) — USB networking, stock firmware
            1. Open `http://modduo.local` to connect plugins into a pedalboard. Map effect parameters to the [two knobs and two footswitches](https://wiki.mod.audio/wiki/MOD_Duo_User_Guide).
    2. [Duo X](https://wiki.mod.audio/wiki/MOD_Duo_X_User_Guide)
        1. [MOD Web GUI](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) — USB networking, stock firmware
            1. Open `http://modduox.local` to route effects and map several parameters to one knob. Switch control pages to choose which parameter the knob adjusts.
    3. [Dwarf](https://wiki.mod.audio/wiki/MOD_Dwarf_User_Guide)
        1. [MOD Web GUI](https://wiki.mod.audio/wiki/MOD_Web_GUI_User_Guide) — USB networking, stock firmware
            1. Open `http://moddwarf.local` to build pedalboards and assign controls. Save snapshots to recall several parameter changes at once.
            2. Save the pedalboard after editing snapshots so the changes survive a reload.

## Kits and DIY processors

These builds run the effects and serve the editor on the same device. For the Raspberry Pi projects, install the linked software on the Pi that processes the audio.

1. **Blokas**
    1. [Pisound with Raspberry Pi](https://blokas.io/modep/docs/modep-and-pisound/)
        1. [MODEP](https://blokas.io/modep/) — enable the [MODEP module in Patchbox OS](https://blokas.io/modep/docs/setup/)
            1. Join the [Patchbox hotspot](https://blokas.io/modep/docs/running-modep/) and open `http://patchbox.local` or `http://172.24.1.1`. Connect LV2 effect plugins into a virtual pedalboard and adjust their controls.
2. **Raspberry Pi**
    1. [Pi 4 Model B with Codec Zero](https://balazsbencs.github.io/ardor/docs/hardware/)
        1. [Ardor Manager](https://balazsbencs.github.io/ardor/docs/manager/) — requires [Ardor firmware](https://github.com/balazsbencs/ardor)
            1. Start over Ethernet at `http://<pedal-ip>:8080`. Pair with the code on the pedal’s screen. You can then set up Wi-Fi in the editor.
            2. Drag blocks into order, edit their settings, then choose **Save** and **Apply** to hear the new preset.
    2. [Pi 4 or Pi 5 with an audio interface](https://rerdavies.github.io/pipedal/)
        1. [PiPedal](https://rerdavies.github.io/pipedal/Configuring.html) — Wi-Fi or Ethernet, requires the [PiPedal package](https://rerdavies.github.io/pipedal/download)
            1. Open `http://raspberrypi.local` or substitute the Pi’s hostname. Build [presets](https://rerdavies.github.io/pipedal/BuildingPresets.html) with amp models, EQ and effects, then map parameters to MIDI controls.
    3. [Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) with an audio interface
        1. [Alice](https://github.com/teopost/alice) — install the project on the Pi
            1. Open `http://<pi-ip>:8090` to combine Neural Amp Modeler captures with effects. Drag the split and merge points to create parallel paths.
        2. [OpenRig Remote](https://docs.openrig.eu/setup/remote/) — requires the [OpenRig image](https://openrig.eu/download)
            1. Turn on **Remote control** and set a password. Open the displayed address on your network or join the pedalboard’s hotspot and use `http://10.42.0.1`.
            2. **Editor** shows the pedalboard’s rack and presets. **Live** puts scenes, tap tempo, tuning and block controls on a phone screen.
        3. [Pi-MFX](https://github.com/MegaNoob75/Pi-MFX) — follow the [Pi-MFX setup guide](https://github.com/MegaNoob75/Pi-MFX/blob/main/docs/INSTALL.md)
            1. Open `http://pimfx.local:8080` on the same network to build a chain with effects, amp captures and cabinet impulse responses. The browser can also control the looper and drum machine.
        4. [Xupedal](https://github.com/xurihouse/xupedal) — install the Raspberry Pi build
            1. Open `http://<pi-name>.local:8000` over Wi-Fi. Patch pedals together, turn their knobs, save presets and recall them in Stage view.
3. **Tree Fall Sound**
    1. [pi-Stomp v2 and v3](https://treefallsound.github.io/pistomp-manual/product-overview/)
        1. [MOD-UI](https://treefallsound.github.io/pistomp-manual/using/mod-ui/) — bundled with the [pi-Stomp OS image](https://treefallsound.github.io/pistomp-manual/building/software-install/)
            1. Connect to the [pi-Stomp hotspot or your shared network](https://treefallsound.github.io/pistomp-manual/using/quick-start/) and open `http://pistomp.local`. Wire plugins together, assign footswitches and expression pedals, then save the board for standalone use.
        2. [PistompPedalboard](https://github.com/TTeuber/PistompPedalboard) — **v3 only**, requires the [alternative build](https://github.com/TTeuber/PistompPedalboard#raspberry-pi)
            1. Open `http://pistomp.local:8080` on the [local network](https://github.com/TTeuber/PistompPedalboard/blob/main/pedalboard.cpp#L19) to edit the running rig from a phone. The browser and the pedal’s display stay in sync.
4. **Zynthian**
    1. [Zynthian effects unit](https://www.zynthian.org/)
        1. [MOD-UI](https://wiki.zynthian.org/MOD-UI_User_Guide) — requires a [ZynthianOS image](https://wiki.zynthian.org/index.php/Zynthian_Software) with a working MOD engine
            1. Start the MOD-UI engine and open `http://zynthian.local:8888` to connect and edit LV2 effects. The separate [Webconf page](https://wiki.zynthian.org/Accessing_Zynthian_from_your_computer) handles system settings.
            2. Check the image version first. Users reported [startup failures on Vangelis 2610](https://discourse.zynthian.org/t/mod-ui-on-vangelis-2610/13779), and a maintainer has [proposed removing MOD-UI](https://discourse.zynthian.org/t/deprecating-mod-ui/13912).
