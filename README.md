# FlightGear WINCTRL PAP3 MCP · 1.0

A native FlightGear HID profile for the **WINCTRL 3N PAP** (4098:BF0F), the **737-800YV** and the **spring-return A/T switch**. One XML file contains the Nasal code, event bindings and USB report definitions. FlightGear handles the panel directly.

## Install or upgrade

1. Close FlightGear and any other software controlling the panel, including SimAppPro and the optional USB probe.
2. Copy [PAP3.xml](Input/HID/WINCTRL/PAP3.xml) to the active FlightGear data directory under `Input/HID/WINCTRL/PAP3.xml`. For an upgrade, replace the previous file. Keep backups outside the HID search directories. Check for numbered downloads such as `PAP3 (1).xml`.
3. Connect the panel, start the [737-800YV](https://github.com/FGMEMBERS/737-800YV) and unpause. Check the log for `[PAP3 1.0] READY interval-ms=15` and then `LED init complete`. The timing value can differ if overridden.
4. Set altitude to 10000 in the cockpit and turn the hardware knob one step down and back up. Both displays should show 9900 and then 10000.

Only the XML is needed to fly. Remove it and restart FlightGear to uninstall. The aircraft adapter requires `/sim/aero` to equal `737-800YV`. Other 737 models may use different autoflight systems.

## Controls

| Panel control | Behaviour | FlightGear button numbers |
| --- | --- | --- |
| CRS captain / first officer | Independent NAV1 / NAV2 courses, 1° per step | 18–19 / 26–27 |
| IAS / MACH | 100–330 kt or Mach .20–.90, steps of 1 kt or .01 | 20–21 |
| C/O | Switch between the aircraft's IAS and Mach targets | 15 |
| HDG | Heading selector, 1° per step | 22–23 |
| ALT | 0–49900 ft, 100 ft per step | 24–25 |
| V/S wheel | −6000 to +8000 ft/min, 100 per step. Display visible in V/S mode | 39–40 |
| N1 / SPEED / LVL CHG | Aircraft thrust and flight level change commands | 1 / 2 / 4 |
| HDG SEL / LNAV / VOR LOC / APP | Aircraft lateral and approach commands | 5 / 6 / 7 / 8 |
| ALT HLD / V/S | Vertical mode selection | 9 / 10 |
| CMD A / B and CWS A / B | Independent switches | 11 / 13 and 12 / 14 |
| F/D captain / first officer | ON on press, OFF on release | 28 / 30 |
| Disengage bar | Lower to disconnect both AP channels. Raising it leaves them disconnected | 32 |
| A/T ARM | Each upward pulse toggles arming. Spring return is ignored. Disarming clears the A/T request | 41 |

Six readouts follow the aircraft's selected values. The 14 annunciators follow simulator properties, including EFIS power (at least 15 V). Leaving a mode or clicking a virtual button can change the LEDs. HDG SEL and armed VOR LOC may coexist. Arming APP replaces VOR LOC. SPEED and N1 require active autothrottle. Turning a knob does not select a mode.

**Scope.** No magnetic A/T drive, VNAV, bank angle selector, intervention buttons or F/D master indicators. The initial LED reset clears all 17 annunciator channels. The profile does not command the A/T solenoid.

## Timing and troubleshooting

The timer requests one LCD report per tick. The four reports for one update use a single snapshot. If several values change during transmission, the next cycle picks up the latest settings. At idle, unchanged values generate no additional reports. The timer still polls the aircraft.

The default interval is 15 ms, down from 30 ms in 0.9.4. Four ticks nominally take 60 ms instead of 120 ms. Frame rate, simulator scheduling and USB handling determine actual latency. To restore the earlier interval, add this launcher argument and restart:

```text
--prop:/input/pap3/interval-ms=30
```

The device reads the value on open. Use 10–100 ms. Remove the argument to restore the default.

| Symptom | Check |
| --- | --- |
| No READY message | Confirm the active data directory, one XML copy and the HID name in the log. The joystick binding message is separate. |
| READY but no data | Check the aircraft ID, pause state, USB access and competing panel software. |
| Dark LEDs | Check EFIS power, the virtual MCP and the LED initialization message. |
| Frozen display or incomplete updates | Retry at 30 ms and collect Nasal errors and HID output errors for IDs 2 and 240. |
| A/T switch stays physically up | This profile assumes a spring-return switch. A magnetic latch needs a different mapping. |

## Development and validation

The last hardware-tested baseline before this refactor is [845d253](https://github.com/matteocaberlotto/flightgear-winctrl-pap3/commit/845d2538689a4c072a82ef08c6f0a4474d2a3897). Version 1.0 needs a final hardware check at the new cadence.

- `make737YV()` owns aircraft properties, command handlers, display values and named lamp states. A future adapter can expose the same functions through `profile`.
- The LCD encoder owns the four shared segment groups, packet sequence and commit cycle. Report 240 carries 63 payload bytes. FlightGear supplies the report ID.
- Report 2 carries brightness and LED changes. One outstanding payload is kept until the HID callback reads it. Per-step logging is disabled.
- The XML event numbers follow FlightGear numbering. The standalone probe uses zero-based raw bits.

Run the regression from the repository root with Python 3 and a standalone SimGear Nasal executable (tested with SimGear abe3e7c):

```sh
python3 tests/smoke.py /path/to/nasal
```

The test executes the XML's Nasal blocks with mock properties, timers, mode calls and HID callbacks. It exercises all 30 events, both F/D releases, LED transitions, simultaneous changes and sequence rollover. It compares 465 LCD payloads against the baseline SHA-256. It cannot verify FlightGear's HID scheduling, aircraft response or physical latency.

**Hardware check.** Turn ALT and HDG rapidly together, change both courses independently, cross zero in V/S and switch IAS/Mach. Compare final values with the cockpit. Check CMD A/B, APP versus LOC, A/T spring return and both F/D switches. Restart with the panel connected to check for stale LEDs.

### Optional diagnostics

`enumerate.py` lists HID devices. `probe.py` writes to the panel, sets LCD brightness and runs a standalone ALT test. Close FlightGear and other panel software first. These tools import `hid` from the optional Python package `hidapi`. Neither is used by the profile.

## Credits and license

The PAP3 report layout and segment mappings are based on [rswilem/winctrl-xplane-plugin](https://github.com/rswilem/winctrl-xplane-plugin). Aircraft behaviour follows the [737-800YV MCP](https://github.com/FGMEMBERS/737-800YV/blob/master/Models/Instruments/autopilot-panel.xml). See [LICENSE](LICENSE) for GPL v3.
