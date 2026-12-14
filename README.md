# FlightGear WINCTRL PAP3 MCP

Use one [PAP3.xml](Input/HID/WINCTRL/PAP3.xml) for the **Boeing 737-800YV**, **Airbus A320 family**, **Airbus A330**, **Boeing 757/767**, **Boeing 777**, **Cessna 172P**, **Cessna 182S**, **Cessna 550 Citation II**, **MD-80** and **MD-11**. FlightGear handles the panel through its native HID subsystem and embedded Nasal. The profile selects the aircraft automatically and synchronizes the available numeric displays with the virtual cockpit.

**Version 1.7.0** · Adds the FGAddon Citation II with automatic LCD startup, dual flight directors and cockpit lighting.

**Hardware tested** · WINCTRL 3N PAP (USB `4098:BF0F`) with the spring-return A/T switch, on Windows.

[Installation](#installation) · [MD-80 and MD-11](#md-80-and-md-11) · [Backlighting](#backlighting) · [Citation II](#citation-ii) · [Cessna KAP140](#cessna-kap140) · [Knobs and displays](#knobs-and-displays) · [Buttons and switches](#buttons-and-switches) · [Airbus notes](#airbus-notes) · [757/767 notes](#757-and-767-notes) · [777 notes](#777-notes) · [Troubleshooting](#troubleshooting)

## Installation

1. Close FlightGear, SimAppPro and any USB diagnostic tools using the PAP3.
2. Copy [PAP3.xml](Input/HID/WINCTRL/PAP3.xml) into `Input/HID/WINCTRL/` under your active FlightGear data directory. Create the WINCTRL folder if needed. When upgrading, replace the previous XML and keep backups outside the HID search paths.
3. Connect the panel, load a supported aircraft and unpause. Power the aircraft's avionics.
4. On the 172P or 182S, complete the KAP140 startup and BARO prompt first. Set 10,000 ft in the cockpit. On the Airbus, select the 100 ft increment. Turn ALT one step down and back up. Both altitude windows should show 9,900 and then 10,000.

Only the XML is needed to fly. Remove it and restart FlightGear to uninstall.

| Supported aircraft | How the profile identifies it |
| --- | --- |
| [737-800YV](https://github.com/FGMEMBERS/737-800YV) | `/sim/aero` must be `737-800YV`. Other 737 models can use different autopilot systems. |
| [A320 family with Octal450's FCU](https://github.com/legoboyvdlp/A320-family) | The profile accepts the `A320` prefix with or without `FDE/`. It requires the aircraft's `fcu.FCUController` and a powered FCU. Examples include A320-200 CFM/IAE and A320neo CFM/PW. |
| [Airbus A330](https://github.com/JMaverick16/Airbus_A330) | A330-200 and -300 (GE, PW, RR), A330-200F (PW, RR). Requires `Airbus_A330`, `libraries.APPanel` and at least 25 V on DC ESS. |
| [Boeing 777 with AFDS](https://github.com/franck-vmd/Boeing-777-Flightgear) | Requires the `b777` namespace or a `777` prefix in `/sim/aero`, plus the AFDS altitude and IAS/Mach selectors. Mode buttons require `b777.afds.input`. |
| [Boeing 757](https://github.com/FGMEMBERS/757-200) and **757 Remastered by MegaCannon** | Both use the `Boeing757` Nasal module and the AFDS MCP altitude selector. |
| [Boeing 767](https://github.com/FGMEMBERS/767-300) | Uses the `b767` module with the same MCP controls as the 757. |
| Cessna 172P (FlightGear default) | Requires the `c172p` module, KAP140 model 3 and the panel state property. |
| [Cessna 182S](https://github.com/HHS81/c182s) | Requires the `c182s` module, KAP140 AP button event and panel state property. |
| Cessna 550 Citation II | FGAddon `Citation-II-yasim` with VN-212 and MS-205. |
| [MD-80](https://github.com/Octal450/MD-80) | MD-81, MD-82, MD-83 and MD-87 |
| [MD-11](https://github.com/Octal450/MD-11) | MD-11 and MD-11F (GE or PW), plus KMD-11 |

## MD-80 and MD-11

The guidance panel needs at least 24 V. Both CMD buttons operate the aircraft’s AP control. The CMD A and B lamps show AP1 and AP2 respectively. Lower the bar to disconnect. The two F/D switches work independently.

| PAP3 | MD-80 FGCP | MD-11 FCP |
| --- | --- | --- |
| CMD A or B | AP switch | AUTOFLIGHT when disengaged, AP disconnect when engaged |
| A/T ARM | Toggle autothrottle | Request autothrottle or disconnect it |
| N1 / SPEED | EPR LIM / SPD SEL | FMS SPD / pull speed selector |
| C/O | IAS/Mach | Knots/Mach |
| HDG SEL / LNAV | Pull heading selector / NAV | Pull heading selector / NAV |
| VOR LOC / APP | VOR LOC / ILS | Unassigned / APPR |
| ALT HLD | ALT HOLD | Push altitude selector |
| LVL CHG | Pull altitude selector to arm capture | Pull altitude selector for level change |
| V/S | Select vertical speed | Select vertical mode if inactive |
| CWS A | Push heading selector | HDG/TRK |
| CWS B | Push altitude selector to cancel arming | V/S or FPA |
| Left / right CRS | NAV1 / NAV2 via radio selectors | NAV1 / NAV2 selected radials |

**MD-80.** Changing the selected altitude clears altitude arming. Turn ALT first, then press LVL CHG and check its lamp. Select V/S before using the wheel.

**MD-11.** ALT changes in 100 ft steps below 10,000 ft and 500 ft steps above it. The V/S wheel can activate vertical mode. In FPA mode the display shows signed tenths of a degree. Speed and heading windows follow the aircraft’s visibility flags.

## Backlighting

The lettering follows the cockpit dimmer independently of LCD and LED brightness. On the A320, A330 and 757/767, move the desired control first after loading. The first detected individual change selects the source for that session.

| Aircraft | Control |
| --- | --- |
| MD-80 / MD-11 | FGCP panel / FCP integral lighting |
| 737-800YV / 777 | Panel lights / master brightness |
| A320 / A330 | FCU backlight brightness or Panel backlight control |
| 757 / 767 | Use the inner MCP knob first for lettering |
| Citation II | Average panel lighting |
| C172P / C182S | Radio Lighting / Radio Lights |

For fixed brightness use `--prop:/input/pap3/backlight=0.5` (50%). Values range from 0 to 1. Remove the argument or use −1 for automatic control.

## Citation II

Let the simulation run. After lamp initialization and availability of the altitude and heading selectors, the panel waits two seconds of simulator time before the first LCD update. Live synchronization starts about half a second later. Brief zeros during startup are normal. C/O is unused.

| PAP3 | Citation II |
| --- | --- |
| CRS left / right | NAV1 / NAV2 selected course |
| IAS / HDG / ALT | Airspeed index marker, heading bug and VN-212 altitude selector (100 ft steps) |
| V/S wheel and display | Active MS-205 V/S target in 100 ft/min steps. The window stays blank outside V/S mode. |
| CMD A / disconnect bar | Toggle the autopilot / disengage it |
| F/D left / right | Select the corresponding powered flight director. A mode button also activates an available idle director. |
| HDG SEL / LNAV | Heading / arm NAV |
| APP / VOR LOC | Arm approach / arm back course (BC) |
| ALT HLD / LVL CHG | Altitude hold / arm ALT SEL for the selected altitude |
| SPEED / V/S | IAS mode / vertical speed mode |
| CWS A / CWS B | Switch the active HSI between NAV1 and NAV2 / toggle low bank. The CWS A lamp indicates NAV2. |

CMD B, N1 and A/T ARM are unused. The driver completes each four-report LCD update before polling the lamps again. On exit it turns off the lighting and finishes any pending LCD sequence.

## Cessna KAP140

Wait for the KAP140 self-test to finish. If BARO appears, confirm the setting in the cockpit. On the 182S the first ALT click can clear the prompt. Check the selected altitude before turning further.

| PAP3 | C172P and C182S |
| --- | --- |
| CMD A or CMD B | Operate the same autopilot. Both LEDs follow AP engagement. |
| Disengage bar | Lower to disconnect an engaged AP. Raising the bar leaves it disconnected. |
| HDG knob / HDG SEL | Set the heading bug in 1° steps / select HDG. |
| Left / right CRS | Set NAV1 / NAV2 course in 1° steps. |
| LNAV / APP / VOR LOC | NAV / APR / REV (reverse sensing). Each lamp indicates armed or active mode. |
| ALT knob | Preselect altitude in 100 ft steps from −1,000 to 35,000 ft. Negative targets leave the ALT window blank. |
| ALT HLD | Switch from V/S to altitude hold. |
| V/S button and wheel | Switch from altitude hold to V/S. With AP engaged and V/S active, adjust by 100 ft/min up to ±2,000 ft/min. Otherwise the V/S window stays blank. |
| LVL CHG | **182S only** — ARM button and altitude arm lamp. |

With the AP engaged, turning ALT also arms altitude capture if no vertical mode is armed. IAS/MACH, C/O, N1, SPEED, A/T ARM, F/D and CWS are unused. The next two tables cover Boeing and Airbus aircraft.

## Knobs and displays

The display follows cockpit changes made with the mouse as well as turns of the physical knobs. Button numbers in the last column are FlightGear HID events.

| PAP3 | Boeing 737-800YV | A320 / A330 | Boeing 777 | 757 / 767 | Events |
| --- | --- | --- | --- | --- | --- |
| Left CRS | NAV1 course | RAD NAV VOR1 course | NAV1 course | NAV1 course | 18 / 19 |
| IAS/MACH | 100–330 kt or Mach .20–.90 | SPD/MACH, managed speed previews on A320 only | 100–390 kt or Mach .400–.950 | 100–399 kt or Mach .400–.950 | 20 / 21 |
| HDG | Heading | HDG or TRK | Heading or track, 001–360° | Heading, 000–359° | 22 / 23 |
| ALT | 100 ft steps, 0–49,900 ft | 100/1,000 ft steps. A320 100–49,000 ft, A330 0–50,000 ft | 100 ft steps, 0–50,000 ft | 100 ft steps, 0–50,000 ft | 24 / 25 |
| Right CRS | NAV2 course | RAD NAV VOR2 course | NAV2 course | NAV2 course | 26 / 27 |
| V/S wheel | 100 ft/min steps, −6,000 to +8,000 ft/min | V/S in 100 ft/min steps or FPA in 0.1° steps. **Wheel direction is reversed on the Airbus.** | V/S −8,000 to +6,000 ft/min or FPA ±9.9° | 100 ft/min steps, −8,000 to +6,000 ft/min | 39 / 40 |

Speed changes by 1 kt per step. Mach changes by .001 on the A330, 757, 767 and 777 and .01 on the 737 and A320. Heading and course knobs use 1° steps. On the 737, the V/S window is blank outside V/S mode. On the Airbus, turning the wheel can select V/S or FPA on the first step, just like the aircraft's FCU.

## Buttons and switches

The Airbus column explains how Boeing-labelled controls map to FCU push and pull actions. The aircraft decides whether to accept a request. LEDs follow simulator feedback, so a press may leave a lamp unchanged.

| PAP3 | Boeing 737-800YV | A320 / A330 | Boeing 777 | 757 / 767 | Event |
| --- | --- | --- | --- | --- | --- |
| N1 | N1 | SPD push — managed speed | Unassigned | THR | 1 |
| SPEED | SPEED | SPD pull — selected speed | A/T | SPD | 2 |
| LVL CHG | Level change | ALT pull — open climb/descent | FLCH | FLCH | 4 |
| HDG SEL | Heading select | HDG pull — selected heading or track | HDG SEL or TRK SEL | HDG SEL | 5 |
| LNAV | LNAV | HDG push — managed navigation | LNAV | LNAV | 6 |
| VOR LOC | VOR/LOC | LOC | LOC | LOC | 7 |
| APP | Approach | APPR | APP | APP | 8 |
| ALT HLD | Altitude hold | A320 ALT push. **A330 lamp only** | ALT HOLD | ALT HOLD | 9 |
| V/S | Vertical speed | V/S or FPA pull | V/S or FPA | V/S | 10 |
| CMD A / B | CMD A / B | AP1 / AP2 | Shared AP | Shared AP | 11 / 13 |
| CWS A | CWS A | HDG–V/S ↔ TRK–FPA | Unassigned | Unassigned | 12 |
| CWS B | CWS B | V/S or FPA push — level off | Unassigned | Unassigned | 14 |
| C/O | IAS/Mach changeover | SPD/MACH changeover | IAS/Mach at Mach .400 or above | IAS/Mach | 15 |
| F/D left / right | Captain / first officer F/D | FD1 / FD2 | Shared F/D | Shared F/D | 28 / 30 |
| Disengage bar | Disconnect both AP channels | FCU AP disconnect | Disconnect AP | Disconnect AP | 33 |
| A/T ARM | Toggle A/T arming | Press the FCU A/THR button | Toggle both A/T arm switches | Toggle A/T arm | 41 |

**Disengage bar.** Lower the bar to disconnect. Raising it leaves the autopilot disconnected. The profile sends one disconnect command when the bar moves down.

**A/T ARM.** Each upward pulse toggles the function. The spring return is ignored. On the 737, disarming also clears the autothrottle request. On the A320, the LED follows the aircraft's A/THR output. The profile does not drive the magnetic latch.

### Airbus notes

- **Selected and managed modes.** Dashes indicate a hidden target. On the A320, turning a speed or heading knob can display a temporary preview. On the A330, press SPEED before adjusting a managed speed. N1 requests managed speed once the cruise level and cost index are set. Use SPEED or HDG SEL to pull, and N1 or LNAV to push. Managed modes depend on the flight plan and FMGC state.
- **Altitude versus level-off.** On the A320, ALT HLD sends an ALT push. On the A330, the aircraft’s `ALTPush` handler is empty, so ALT HLD provides feedback only. Select the target altitude and press **LVL CHG** for open climb or descent. For an immediate level-off request use CWS B. The ALT HLD lamp can indicate managed vertical flight, altitude capture or altitude hold.
- **Courses.** The two CRS knobs set manual VOR courses on the MCDU RAD NAV page. They use `nav[2]` and `nav[3]` and leave the ILS course unchanged.
- **Indicators.** The left and right MA lights show FD1 and FD2. CWS A indicates TRK/FPA. N1 and SPEED distinguish managed and selected speed. CWS B is a momentary command with no dedicated status light. The LCD and lamps go dark when the FCU is off.

### 737-800YV notes

The MCP lamps require at least 15 V on the EFIS supply. HDG SEL can remain lit while VOR LOC is armed. APP replaces VOR LOC when approach is armed. N1 and SPEED require active autothrottle. Both CWS switches control their respective Boeing channels.

The physical VNAV, bank angle selector and intervention buttons are currently unassigned on all supported profiles.

### 757 and 767 notes

These controls also apply to MegaCannon’s 757 Remastered.

- **Altitude.** The knob changes the MCP preselection (`alt-display-ft`). ALT HLD calls the aircraft’s altitude hold command.
- **Speed.** C/O switches between IAS and Mach even on the ground. A/T ARM toggles the single arm switch. Use N1 for THR and SPEED for SPD.
- **Vertical modes.** Select V/S before turning the wheel. SPEED and V/S can light together. LVL CHG lights only when the pitch mode is `FLCH SPD`. The internal `flch-mode` flag can turn on after three seconds in V/S.
- **Navigation.** VOR LOC selects LOC and disables GPS slaving on NAV1. APP calls the aircraft’s approach command. The APP lamp replaces LOC when the glide slope is armed or captured.
- **Shared switches.** Both CMD buttons control the same AP. Either F/D switch sets the shared flight director. Both pairs of LEDs mirror the cockpit state.

### 777 notes

- **Autopilot and flight director.** Either CMD button toggles the same autopilot. Both CMD lights follow it. Both F/D switches control one flight director, so the last switch moved sets both F/D lights. Lowering the disengage bar disconnects the AP without latching the cockpit bar.
- **Autothrottle.** Use A/T ARM to arm both channels, then SPEED to request A/T. The ARM light requires both channels to be armed. SPEED lights when the AFDS reports an active thrust or speed mode.
- **Speed window.** C/O checks indicated Mach, regardless of the selected target. The window stays blank and the knob is inactive in VNAV ALT and VNAV SPD. In VNAV PTH, use speed intervention in the cockpit to regain manual control.
- **Vertical wheel.** Press V/S to activate the mode selected in the cockpit. Each step changes V/S by 100 ft/min or FPA by 0.1°. In other pitch modes the window stays blank and the wheel has no effect.
- **Navigation lights.** LNAV and LOC show armed or active modes. When the glide slope is armed or captured, APP lights and LOC goes out. The two CRS knobs adjust the simulator’s NAV1 and NAV2 radials.

## Shutdown and timing

Use **Esc** or the FlightGear **Exit** menu. The panel starts blanking when the confirmation dialog opens, while HID output is still available. It turns off indicator brightness and backlights. All profiles except the Citation II also send a blank LCD frame. If you cancel, the next dialog change or PAP3 input restores the panel. That input also performs its normal action. A forced exit, crash or shutdown path that bypasses the dialog may leave the panel lit.

The default report interval is **10 ms**. Each LCD update uses four reports from one snapshot. The nominal cycle is 40 ms. Actual latency depends on frame rate, FlightGear scheduling and USB handling. Unchanged values generate no additional display updates.

To try a slower interval, add this launcher argument and restart FlightGear:

```text
--prop:/input/pap3/interval-ms=15
```

The setting is read when the device opens. Accepted values range from 10 to 100 ms. Remove the argument to restore 10 ms.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Citation II shows zeros | Unpause the simulation and wait for automatic synchronization. Check the VN-212 altitude selector and heading bug. |
| 172P / 182S ALT blank or V/S wheel inactive | Check BARO and the selected altitude. For V/S, check that both CMD and V/S lamps are on. |
| Panel unresponsive | Check the active data directory and remove duplicate profiles, including numbered copies. The HID name may appear as `Winwing WINCTRL 3N PAP`. A joystick binding message alone does not confirm the HID profile loaded. |
| Recognized but blank | Check `/sim/aero`, aircraft power, the pause state and competing USB software. |
| 777 knobs work but mode buttons do nothing | Check avionics power and try the same command in the cockpit. |
| A switch acts twice | Check for duplicate assignments in FlightGear's joystick settings and other panel software. |
| No A/THR response | Compare the requested state with the cockpit. Check that the physical lever springs back. |
| Incomplete LCD updates | Try 15 or 30 ms. Collect Nasal errors and HID output errors for report IDs 2 and 240. |
| Panel stays dark after cancelling Exit | Move a knob one step and back. |

For a bug report, include the FlightGear version, aircraft variant, switch type, any Nasal or HID errors and what changed on the hardware and in the cockpit.

### Optional diagnostics

[enumerate.py](enumerate.py) lists HID devices. [probe.py](probe.py) is a standalone ALT test that writes to the panel and changes LCD brightness. Close FlightGear and SimAppPro before running it. Both tools use Python 3 and the optional `hidapi` package. Raw USB bit indices used by the probe differ from FlightGear's button numbers.

## Development

The XML contains six adapter factories, `makeCitation()`, `make737YV()`, `makeAirbus()`, `makeKap140()`, `makeMD()` and `makeAFDS()`. The AFDS factory creates separate profiles for `Boeing757`, `b767` and `b777`. Each profile exposes control handlers, `readDisplay()` and `readLamps()`. The shared HID code encodes LCD segments, sequences packets and synchronizes brightness and LEDs. Report 240 carries the LCD data. Report 2 controls brightness and annunciators.

Before merging a profile change, check all supported aircraft. Switch from Citation II to A320 and back without reconnecting USB. Verify automatic LCD startup each time. On the 172P and 182S, check BARO, AP press and release, NAV/APR/REV lamps and ALT to V/S transitions. Check ARM on the 182S. On airliners, compare all six windows after rapid knob turns, verify both F/D switches, test AP disconnect on the downward stroke, and check Exit, Cancel and a fresh start. Check signed FPA on both Airbus profiles, managed previews on the A320 and three-digit Mach and both RAD NAV courses on the A330. On the 757 and 767, hold SPEED and V/S for five seconds and verify that LVL CHG stays dark. Then select FLCH and return to V/S. On the 777, verify three-digit Mach, shared AP and F/D lamps, both A/T channels and the LOC-to-APP lamp transition.

## Credits and license

The USB protocol and LCD segment mappings build on [rswilem/winctrl-xplane-plugin](https://github.com/rswilem/winctrl-xplane-plugin). Aircraft references include the [737-800YV MCP](https://github.com/FGMEMBERS/737-800YV/blob/master/Models/Instruments/autopilot-panel.xml), [A320 FCU](https://github.com/legoboyvdlp/A320-family/blob/dev/Nasal/FMGC/FCU.nas) and [A320 RAD NAV page](https://github.com/legoboyvdlp/A320-family/blob/dev/Nasal/MCDU/RADNAV.nas).

Distributed under [GNU GPL v3](LICENSE).
