Many calibrations: bed tramming, z-offset, mesh leveling... could be affected by temperature. If your printer does not have hardware modifications (stock) you can use the firmware as it is. For Ender-3 V2/S1 Neo, Max, Plus printers, or if you made any hardware changes (bed, hotend, fan duct, etc.) you must adjust some physical parameters.  
If your custom fan duct tutorial indicates to change the home offsets then read this: [How to set the home offsets](https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-set-the-home-offsets).   
Also check the [extended calibrations](https://github.com/classicrocker883/MRiscoCProUI/wiki/Calibration-Guides#extended-calibrations) to properly set up your extruder/hotend.

> If you are using a host like Pronterface or [Octoprint](https://github.com/classicrocker883/MRiscoCProUI/wiki/Octoprint) remember to [set the serial port to 250000 baud](https://github.com/classicrocker883/MRiscoCProUI/wiki/Octoprint#high-speed-serial-communication).

> If you have a **CR-Touch** check the notes about [disabling HS mode](https://github.com/classicrocker883/MRiscoCProUI/wiki/3D-BLTouch#notes-about-crtouch), if you intend to use a mesh larger than 5x5.

## Physical preparation
If you have modified your printer with a custom fan duct, your probe ([CR/3D/BLTouch](https://github.com/classicrocker883/MRiscoCProUI/wiki/3D-BLTouch)) has other offsets than stock or maybe you have a bigger bed or axis, you could require some physical adjustments.
1. Set your physical dimensions ([Min/Max X/Y/Z Positions](https://github.com/classicrocker883/MRiscoCProUI/wiki/Calibration-Guides#finding-the-minmax-position)) before changing the Bed size (`Advanced > Physical settings`). Check if you need to correct the parking position (`Advanced > Set Home Offsets > Park Head`).
2. Set your probe offsets (`Advanced > Probe settings`).
3. Set your mesh inset (`Advanced > Mesh leveling > Mesh inset`) according to your physical dimensions and probe offsets, you can automatically do it pressing Maximize area and then Center area. Always set the mesh inset only after setting physical limits and bed size. If you are using UBL, save your mesh settings in the current mesh slot.
4. If you have a Runout sensor, configure the active mode (`Prepare > Filament Settings > Runout Active`), if not, leave the "Enabled Runout" disabled.
5. _Store_ your settings and _Reboot_ printer.
6. Check if your slicer's printer profile has the same physical settings.

![Physical settings](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/physical-settings-1.jpg)  
![Filament settings](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/filament-settings1.jpg)

### Finding the Min/Max position
This firmware has the X/Y Min/Max position calibrated for an Ender-3 V2 or S1 without modifications. If you have a Neo / Max or do some physical mod, you probably need to adjust your physical settings.

1. Load default settings or set `X/Y Min Position` to 0 and `X/Y Max Position` to a larger number than your bed size.
2. Run `Auto Home` and move your nozzle (`Prepare > Move Axis`) to the (0,0) position. Is your nozzle over the bed corner? outside of the bed? inside of the bed? <br>
**If the nozzle is outside of the bed, the value of Min position is NEGATIVE**.
1. Move your X/Y axis (`Prepare > Move Axis`) until the tip of the nozzle is over the front left corner of the bed, that determines the `X/Y MIN Position`, set the proper values in `Control > Physical Settings`.
2. Save changes, auto home again. <br>
If you move axes to (0,0), the nozzle will be on the corner of the bed.
3. Move the nozzle until you reach the other side of the bed, that is your bed size.
4. Move the nozzle until you reach some physical limitation, that is your **X/Y MAX** position.
5. If your bed is 220x220 move your axes to the position (110,110) the nozzle will be over the center of the bed.
6. Use `Maximize Mesh` and then `Center Mesh` from `Level > Mesh Settings > Mesh Inset` sub menu. <br>
If you are using UBL, save your mesh settings in the current mesh slot.
1. From a console: send the command `G30 X110 Y110` (assuming a bed size of 220x220), the probe will go to the center of the bed. <br>
Correct the probe offset if needed.
2.  Again use `Maximize Mesh` and then `Center Mesh` in Advanced Settings. <br>
If you are using UBL, save your mesh settings in the current mesh slot.
1.  Store your settings (`Control > Store Settings`), or send `M500`. <br>
Optional: Reboot printer.

[min_position](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/min_position.jpg)  
[max_position](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/max_position.jpg)


## Basic calibrations
1. Preheat your printer and wait for thermal stabilization (`Prepare > Preheat`)
2. Do Bed Tramming ([`Prepare > Bed Tramming`](https://github.com/classicrocker883/MRiscoCProUI/wiki/Bed-tramming-menu))
3. Build a mesh leveling (`Level > `[`Build Manual Mesh`](https://github.com/classicrocker883/MRiscoCProUI/wiki/Manual-Mesh) / [`Auto Build Mesh`](https://github.com/classicrocker883/MRiscoCProUI/wiki/3D-BLTouch))
4. If you have a probe, set your probe Z-offset (`Prepare > Z probe wizard`)

## Extended calibrations
1. Hotend and bed MPC/PID (`Control > Hotend MPC/PID > Bed PID`)
2. Material Preheat temperatures (`Control > Temperature > Preheat`)
3. Axes Maximum Speeds, Acceleration, Jerk, Steps (`Control > Motion`)
4. Park position (`Control > Set Home Offsets > Park Head`)
5. Set the filament length between your runout sensor and extruder (`Prepare > Filament Management > Runout Dist mm`)
6. Load and Unload filament length (`Prepare > Filament Management > Load/Unload mm`)

## Software configurations
1. [Slicer start/end G-code scripts.](https://github.com/classicrocker883/MRiscoCProUI/wiki/Slicer-G-code-Scripts)
2. [Slicer post processing scripts.](https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-generate-a-gcode-preview)
3. [Octoprint G-code scripts.](https://github.com/classicrocker883/MRiscoCProUI/wiki/Octoprint)
4. [G-code Thumbnail extension](https://github.com/jkavalik/GcodeThumbnailExtension)

There are several sources for information about of how to do these calibrations on the web and YouTube.

* https://teachingtechyt.github.io/calibration.html  
* https://ellis3dp.com/Print-Tuning-Guide/
* https://youtu.be/xzQjtWhg9VE  
