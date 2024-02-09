<!--
-Hidden from view-
<body style="background-color:#707070;">
Revised with newer Marlin
Templates:
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25996">Revert M206 Home Offset behavior</a></li>

-->

<html>
<body>
<h1 align="center">JANUARY 2024</h1>
<p><a style="float:right" target="_blank"rel="noopener noreferrer nofollow"><img src="https://github.com/classicrocker883/MRiscoCProUI/assets/18502096/30ed1822-e5d5-4be5-9283-636390933178" width="270" height="480" align="right" style="max-width: 100%;"></a></p>
<h4 align="center">Continually updating with Marlin <b><a href="https://github.com/MarlinFirmware/Marlin">bugfix-2.1.x</a></b></h4>
<h2 align="center">What's new in this release</h2>
<h3 align="center">Version: <b>2.1.3f-HC32</b></h3>
<h3 align="center"> If you have not yet updated your <i>LCD</i> by flashing the new <i>DWIN_SET</i> (updated since: November Rev.1), please do so now!</h3>
<h4 align="center" >**Other chip versions of Latest Build Release <a href="https://github.com/classicrocker883/MRiscoCProUI/releases">linked here</a>**</h4>

</body>
</html>

> [!IMPORTANT]
Previous Issue of it restarting when saving/store settings has been fixed. HOWEVER, now there is a current Issue to be addressed:<br>
The screen <b>freezes and restarts</b> when SD card is inserted. This means that everything <i>so far</i> seems to work correctly as it should, except for when an <b>SD card is inserted</b>, so printing may not be possible <i>unless</i> you use USB serial interface to upload the file (through a slicer or something like Pronterface).
<br>

<html>
<body>
<p>BTT SKR Mini E3 <i>V3</i> / <i>V2</i> / <i>V3.0.1</i> finally supported for ProUI - (4.3" Stock Aquila/Ender-3V2 Color LCD)<br>
<sup>If you have a TFT or <b>other</b> display, you can request firmware *<i>.bin</i> files to be made, or compile your own</sup></p>
<br>
<h3><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-install-the-firmware">How to install the firmware</a></h3>

---

<br>
<p>This is a <b>universal firmware</b> that has been optimized and enhanced for both the Voxelab Aquila and Creality Ender-3 V2/S1.
This is based on <a href="https://github.com/mriscoc/Ender3V2S1/">MriscoC's Professional Firmware for the Creality Ender-3 V2/S1</a>. This particular build release is for the LCD color displays of <b>Voxelab Aquila</b> or similar variant.
</p>
<p>- For <a href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3e-HC32b">JyersUI version go here</a>. It may have less issues.
<br>
- Use the regular <a href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3e-4-2">Aquila build here</a> if you <b>DO NOT</b> have an HC32 chip.
</p>
<p>To update the firmware, choose the file ending in <i>.bin</i> and place it in your SD card:

<sup>(You may need to rename the file if reinstalling or if it doesn't flash the first time)</sup>

- Put it inside a folder named "<i>firmware</i>"
<sup>Or *unless* otherwise specified</sup>
</body>
</html>

> [!IMPORTANT]
> To use <i>this</i> version, you must* <a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-update-the-display">update</a> the <b>DWIN_SET</b> to the LCD screen. New ICON's have been added, and others were remastered.
>
> 1. Choose a <b>DWIN_SET</b> from the "display assets" folder
> 2. Copy it to the root of an SD card
> 3. Remove the name in ( ) from the folder
> <sup> e.g. "DWIN_SET (Original)" => "DWIN_SET"</sup>
> 4. Open the back of the LCD, insert the card
> 5. Turn on power, wait until the screen goes Blue to Red
> 6. Turn off, remove card. Good to go!
>
>> <p>* <i>technically you don't have to reflash the new DWIN_SET, but some ICON's will be missing if you do not.</i></p>
<br>

> [!NOTE]
> ### Please be aware of the following:
> Previous [Gcode Preview Thumbnails issue](https://github.com/classicrocker883/MRiscoCProUI/issues/64) has been FIXED! Thank you @Nazar78 for your help.
>
> While using **_BLT-** or **_MM-** versions, if you encounter the bed Mesh not saving...
> [This workaround](https://github.com/classicrocker883/MRiscoCProUI/issues/41#issuecomment-1600065609) resolves the issue without having to redo the mesh again.
>
>   1. Build Mesh (first time)
>   2. Save Mesh
>   3. After any time you Power Off and Power On -->
>   3a. Go to Control/Advanced Settings/Load Settings
>    -OR-
>   3b. Load this into your Start Gcode
>>     G28 ; Home
>>     M501 ; Load settings
>>     M420 S1 ; Pull your mesh bed level
>>     ;(Remaining Gcode / Start Print)>>>
> If you experience _[this issue](https://github.com/mriscoc/Ender3V2S1/wiki/Slicer-G-code-Scripts)_ as it starts printing --> **Mesh leveling data is drawing over the printing screen**
> Go to **[Slicer Gcode Scripts](https://github.com/classicrocker883/MRiscoCProUI/wiki/Slicer-G-code-Scripts)**
<html>
<body>
<br>
<h4>
Updates to PID Temp Plot Graph, general small fixes and tweaks, otherwise not much else has been changed since last release; Misc. fixes and formatting, merges with Marlin which - more or less - just rearranging the code and optimizing the firmware, but not necessarily to a noticeable extent. Major changes are listed below.
</h4>
<ul>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26550">Fix string buffer warning</a></li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26558">Fix MARKFORGED_INVERSE typos</a></li>
<li>🩹 Fix some serial chars</li>
<li>🧑‍💻 DWIN icon updates, etc.</li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26562">Creality Free Runs fixups</a></li>
<li>🔨 Remove signature.py debug</li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26534">Orca 3D Modular Controller</a></li>
<li>🎨 Whitespace in the rightplace</a></li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26551">Jerk correction for LIN_ADVANCE + CLASSIC_JERK</a></li>
<li>📝 Clean up variant labels</li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26539">Update ProUI Plot graph</a></li>
<li>🔨 Build flag tweaks</li>
<li>🎨 Planner indent</li>
<li>🔧 Optional FAN_INVERTING</li>
<li>🔧 Up to 12 PWM fans</li>
<li>🔧 <a href="https://github.com/MarlinFirmware/Marlin/pull/26556">config.ini / JSON dump by @section</a></li>
<li>🚸 Just "warn" on SD fail</li>
<li>🐛⚡️ <a href="https://github.com/MarlinFirmware/Marlin/pull/26074">FT_MOTION improvements</a></li>
<li>Update - PID Plot graph</li>
<li>🔧 <a href="https://github.com/MarlinFirmware/Marlin/pull/26533">Fix Creality E3 "Free-runs"</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/25636">Creality E3 Free-runs Silent Motherboard</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26529">Fix planner jerk limits</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26517">EDITABLE_DISPLAY_TIMEOUT</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26328">SERIAL_DMA (for some STM32Fx)</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26466">Adjust Progress / Completion</a></li>
<li>⚡️ <a href="https://github.com/MarlinFirmware/Marlin/pull/26513">Use strlcpy with buffer size</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26470">Voxelab Aquila N32 (via Maple)</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26494">Fix tool-change E prime</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26499">Fix thermistor 14 & 60 constexprness</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26487">UI refresh for some events</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26500">DOUBLE_LCD_FRAMERATE</a></li>
<li>🩹 Fix some minor issues</li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26311">Fix BLTouch HSMode deploy</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26483">Update config/schema scripts</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26469">XY_AFTER_HOMING, EVENT_GCODE_AFTER_HOMING</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26478">Fix ProUI hostui.notify('finished')</a></li>
<li>🔨Update MinSerial.cpp</li>
<li>🔧 <a href="https://github.com/MarlinFirmware/Marlin/pull/26446">Configurable FR/Flow edit ranges</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26441">MAX Thermocouples for Heated Bed</a></li>
<li>🧑‍💻 <a href="https://github.com/MarlinFirmware/Marlin/pull/26462">Use ftpl for item strings</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26353">BD_SENSOR_PROBE_NO_STOP</a></li>
<li>🔧 <a href="https://github.com/MarlinFirmware/Marlin/pull/26446">Configurable FR/Flow edit ranges</a></li>
<li>🐛 Fix expand_u8str_P string substitution</li>
<li>⚡️ Tiny string optimization</li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26453">Fix JyersUI/ProUI narrowing</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26308">Fixes for ProUI popup, abort</a></li>
<li>🌐 <a href="https://github.com/MarlinFirmware/Marlin/pull/26428">Regenerate Russian font data</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26434">Fix, clean up ProUI</a></li>
<sup>Color values changed to 'rgb_t' struct</sup>
<li>🧑‍💻 <a href="https://github.com/MarlinFirmware/Marlin/pull/26450">Update pins formatter script</a></li>
<li>🔨 Fix Ender-5 S1 env</li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26440">Fix more MarlinUI title centering</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26439">Fix MarlinUI axis move / UBL strings</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26445">Minor touch calibration improvement</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26444">Fix rotational AxisFlags</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26438">Rotational move items</a></li>
<li>🔧 <a href="https://github.com/MarlinFirmware/Marlin/pull/26344">Define MarlinUI axis moves with lists</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26373">Creality STM32F401RC w/out bootloader</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26410">Fix BTT SKR Mini E3 pins</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26427">Fix legacy auto_build.py</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26423"> Fix updated build script (#) </a></li>
<li>🎨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26426">Python ; cleanup</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26341">BED_ANNEALING_GCODE</a></li>
<li>🔨 <a href="https://github.com/MarlinFirmware/Marlin/pull/26265">Specific package versions</a></li>
<li>🧑‍💻 <a href="https://github.com/MarlinFirmware/Marlin/pull/26367"> Fix M808 debug (#)</a></li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26397">Probe XY Offset followup</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26401">G27 P3 / P4</a></li>
<sup>Use G27 P3 - Move up Z (no X/Y), P4 - Park X/Y only (no Z)</sup>
<li>Change Runout Sensor Endstop Diag. to show "PRESENT" instead of "TRIGGERED"</a></li>
<li><a href="https://github.com/classicrocker883/MRiscoCProUI/pull/84">Fixes #64 [BUG] Crash and reboot after second time gcode preview</a></li>
<li>🧑‍💻 Use FLT_MAX for HUGE_VALF</a></li>
<li>🔨 Fix test of env['PROGNAME']</a></li>
<li>✨ <a href="https://github.com/MarlinFirmware/Marlin/pull/26267">Probe XY Offset value limits</a></li>
<li>🐛 <a href="https://github.com/MarlinFirmware/Marlin/pull/26392">Fix Backlash Compensation layer shift</a></li>
<li>🔨 Minor schema.py updates</a></li>
<li>🧑‍💻 <a href="https://github.com/MarlinFirmware/Marlin/pull/26374">Improve POSTMORTEM_DEBUGGING</a></li>
<li>🌐 <a href="https://github.com/MarlinFirmware/Marlin/pull/26378">Fix long Italian string</a></li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26381">Fix MarlinUI UTF-8 chars</a></li>
<li>🚸 <a href="https://github.com/MarlinFirmware/Marlin/pull/26266">Move Debug menu down</a></li>
<li>🧑‍💻 <a href="https://github.com/MarlinFirmware/Marlin/pull/26264">Update .editorconfig settings</a></li>
<li>🌐 <a href="https://github.com/MarlinFirmware/Marlin/pull/26208">Update Italian language</a></li>
<li>⚡️ <a href="https://github.com/MarlinFirmware/Marlin/pull/26153">Faster COMPACT_MARLIN_BOOT_LOGO (rle16)</a></li>
<li>🔥 <a href="https://github.com/MarlinFirmware/Marlin/pull/26198">Automatic minimum planner junction speed</a></li>
<li>🩹 <a href="https://github.com/MarlinFirmware/Marlin/pull/26167">Fix Input Shaping max_isr_rate with Distinct E factors</a></li>
<li>Added Support for BTT SKR Mini E3 V2.0 / V3.0 / V3.0.1</li>
<li>Misc. probe opts</li>
<li>GCode => G-Code</li>
<li>FxdTiCtrl => FTMotion</li>
<li>Macro comments</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26127">Nonlinear Extrusion Control (M592)</a></li>
<li><a href="https://github.com/classicrocker883/MRiscoCProUI/issues/77">Fix LCD Backlight Timeout and Encoder Tick menu interfere with each other</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26237">Fix tool-change E prime</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26303">More angles for 2x Servo Switching Nozzle</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26332">Patches for MSC SD</a></li>
<li>Update dev scripts</li>
<li>Serial warning followup</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26249">Specify LPC toolchain 1.100301.220327</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26327">CI test for STM32G0</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26299">Fix G33 output</a></li>
<li>Move some config options</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26310">No TMC_HOME_PHASE on tandem steppers</a></li>
<li>misc. formatting, grid condition</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26300">Tweak an 'if' block</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26326">Fix Endstop Test debug menu</a></li>
<li><s>Remove extraneous 'inline'</s><i> Reverted</i></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26306">Warning alerts for non-fatal errors</a></li>
<li>Update config sections</li>
<li>Some settings units</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26223">Fix SanityCheck typo</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26253">Temp report precision option</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26255">More precision in G30 output</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26254[">Use SERIAL_FLOAT_PRECISION for SERIAL_ECHO(float)</a></li>
<li>Added support for the Aquila X3 (inductive proximity sensor bed probe)</li>
<li>Rearranged ICON's, added new ones, remastered old ones.</li>
<li>Allow arbitrary BLOCK_BUFFER_SIZE</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26164">Avoid LCD messages starting with "Error:"</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26170">Fixes for G2/G3 arcs</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26177">Fixes for ProUI, build rename</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26130">Reversible file alpha sorting</a></li>
<li>Linear Advance enabled and shows in menu</li>
<li>Add option to reset single mesh point to Zero</li>
<li>Fix Mesh viewer, shows Green for Negative, Red for Positive</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25340">Configurable SD card retry/timeout</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26142">UI Sound off/on with M300 E<0|1> T<0|1></a></li>
<sup>Use M300 E 0/1 - toggle sound, T 0/1 - for encoder tick/beep</sup>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26141">Fix UBL probe_entire_mesh skips points</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25341">Option to report temperature on error</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25758">More endstops refactoring</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26072">STM32 support 9 UARTs</a></li>
<li>Fix hotend idle timeout checks</li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26082">Fix runout extra length</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25996">Revert M206 Home Offset behavior</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26035">Always use ISR for BABYSTEPPING</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/26033">Ensure BLTouch deploy in HS Mode</a></li>
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/24390">MString helper class</a></li>
<li>Tramming Wizard starts a bit better, fixed mesh viewer values (were limited to 0.20)</li>
<li>Mesh insets now save after restarting</li>
<li>Runout icon indicator over the Extruder flow dashboard icon</li>
<li>Dashboard Speed percentage also flashes speed in mm/s intermittently</li>
<li>Enhanced Gcode preview --- Preview QR code removed</li>
<li>Improved 3D/BL/CR-Touch auto leveling</li>
<li>Multiple Probing is now Extra Probing</li>
<li>Improved UBL Mesh viewer</li>
<li>Bed Tramming Wizard --- Find average or absolute values</li>
<li>New <b>C35</b> custom g-code to launch Bed Tramming Wizard</li>
<li>Added toolbar option for parking head.</li>
<li>Force axes home to allow parking at pause</li>
<li>Raise Z when printing is aborted</li>
<li>Fix a possible bug with filename drawing in printing page</li>
<li>Fix Crash after removing SD card</li>
<li>Added <b>Creality Cloud Support</b></li>
<li>Adjust encoder knob speed rates</li>
<li>Fix stepper motor noise</li>
<li>Several minor bug fixes and Misc. optimizations</li>
<li>and many more fixes from latest <a href="https://github.com/MarlinFirmware/Marlin">Marlin's <i>bugfix 2.1.x</i></a></li>
</ul>
<p>Modifications in Source Code (<i>for custom builds</i>):</p>
<ul>
<li>TJC support to enable preview and grid mesh viewer</li>
<li>Added <b>Creality CV laser module support</b> with automatic file type detection</li>
</ul>
</body>
</html>

> [!NOTE]
The follow may apply to you if the mainboard chip supports 256KB max **and** firmware is *-ProUI*
This may **NOT** apply to *-NoPro* versions


<html>
<body>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%"><b>Note 1</b>:</span></span> Due to lack of flash memory space in the Aquila's GD32/N32|F103<b>RC</b>T6, some features had to be disabled in the ProUI of <b>UBL</b> and <b>BLT</b> versions, including, but not limited to:</p>

<dl>

<dt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Configuration.h</dt>
-----------------------------
<li>HOST_KEEPALIVE_FEATURE</li>
<dd><sup>Sends a busy status message to the host</sup></dd>
<li>PREHEAT_3_LABEL</li>
<dd><sup>'Warmup'</sup></dd>
<li>G26_MESH_VALIDATION</li>
<dd><sup>G26</sup></dd>
<li>NOZZLE_CLEAN_FEATURE</li>
<dd><sup>G12 P&lt;#&gt; S&lt;#&gt; T&lt;#&gt;</sup></dd>
<li>HAS_LOCKSCREEN</li>
<dd><sup>Simple lockscreen</sup></dd>
<li>ACTIVATE_MESH_ITEM</li>
<dd><sup>Active Mesh Leveling menu option</sup></dd>

</dl>
<br>
<dl>

<dt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Configuration_adv.h</dt>
-----------------------------
<li>POWER_LOSS_RECOVERY</li>
<dd><sup>Continue Print after Power-Loss</sup></dd>
<li>M114_DETAIL</li>
<dd><sup>Use 'M114' for details to check planner calculations</sup></dd>
<li>CANCEL_OBJECTS</li>
<dd><sup>Use 'M486' to allow Marlin to skip objects</sup></dd>
<li>AUTO_REPORT_POSITION</li>
<dd><sup>M154 S&lt;seconds&gt;</sup></dd>
<li>EXTENDED_CAPABILITIES_REPORT</li>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&gt; M115_GEOMETRY_REPORT
<dd><sup>M115 output</sup></dd>
<li>REALTIME_REPORTING_COMMANDS</li>
<dd><sup>Report position and state of the machine</sup></dd>

</dl>
</blockquote>
<br>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%"><b>Note 2</b>:</span></span> The latest releases are promoting UBL versions over ABL (BLT - BL Touch), but ABL/BLT versions will be available. MPC autotune is available for the hot-end as a replacement to PID autotune.</p>
</blockquote>
<br>
<h2>Versions</h2>
<ul>
<li><b>[ _Default-NP ]</b>: Use if you have a near stock machine</li><sup>Default No Probe</sup>
<li><b>[ _MM ]</b>: Create a bed mesh without an auto bed probe</li><sup><a href="https://marlinfw.org/docs/gcode/G029-mbl.html" rel="nofollow">Manual Mesh Bed Leveling</a></sup>
<li><b>[ _BLT ]</b>: Use if you have a CR/3D/BL-Touch level sensor installed.</li><sup><a href="https://marlinfw.org/docs/features/auto_bed_leveling.html" rel="nofollow">Bilinear Auto Bed Leveling</a></sup>
<li><b>[ _UBL ]</b>: Similar to both MM and BLT - with more options. Recommended over BLT</li><sup><a href="https://marlinfw.org/docs/features/unified_bed_leveling.html" rel="nofollow">Unified Bed Leveling</a></sup>
</ul>
<p>You can download the firmware's <b>latest files</b> from the <i>Assets</i> at the bottom of<br>
the <b><a href="https://github.com/classicrocker883/MRiscoCProUI/releases/latest">release page</a></b>.<br>
<h3>UBL Information</h3>
<p>Binaries with UBL in their filename are similar to the bilinear leveling of <i>BLT</i>, but with extra features to provide users with more control and information. There are multiple guides about UBL, it's recommend reading about it before using this type of leveling system.</p>
<ul>
<li><a href="https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/" rel="nofollow">https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/</a></li>
<li><a href="https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin" rel="nofollow">https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin</a></li>
<li><a href="https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/" rel="nofollow">https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/</a></li>
</ul>
<h3>Special versions</h3>
<dt>These are the special configurations offered:</dt>
<dd>(List of file prefixes and suffixes)</dd>
<ul>
<li>[ -ProUI ]<br> | ProUI | (ProUI <b>ENABLED</b>)<dt>Toolbar, Gcode model preview, and other special features and options</dt></li>
<li>[ -NoPro ]<br> | No ProUI | (ProUI <b>DISABLED</b>)<dt>Does not have some features listed, but may include others not enabled in ProUI - <i>see <b>NOTE</b> above</i></dt></li>
<li>[ -IS ]<br> | Input Shaping | <i>Only</i> if you mean to do the initial calibration
<dt>(May require a special breakout board, more information below)</dt></li>
<li>[ -MPC ]<br> | MPC Autotune | (replaces <b>PID</b> for hotend)</li>
</ul>
*Reminder: Do not use `Input Shaping` (file ending with <i>-IS</i>) <b>unless</b> you do the necessary calibration. Prints will be effected.
<br>
<h3>Related Information</h3>
<ul>
<li>All firmware version types have Linear Advance enabled <dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/LinearAdvance">Linear Advance</a> - M900</dd></li>
<li>Input Shaping is enabled with files ending with "<i>-IS</i>"<dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/InputShaping">Input Shaping</a> - M593</dd></li>
<li>MPC is enabled in firmware files containing "<i>-MPC</i>"<dd><a href="https://marlinfw.org/docs/features/model_predictive_control.html">Model Predictive Temperature Control</a></dd></li>
<dt>MPC has proven to be a better algorithm for keeping the nozzle temperature stable, and is also very useful for high power heaters. It does take some getting used to how it works if you are unfamiliar with it. It's recommended for advanced users, so stick to the default PID versions, especially if your printer is relatively stock</dt>
</ul>
<sub>How to calibrate <b>Input Shaping</b> <i>without</i> extra hardware</sub>

[Teaching Tech - Input Shaping: Step by Step guide](https://youtu.be/7VLuz3hReYw)

[Chris' Basement - Marlin Input Shaper](https://youtu.be/6zMNwiJX2CQ)

[How to setup Input Shaping](https://youtu.be/1-E-HsOIu3U)
<br>
<br>
<h1>Firmware features</h1>
<ul>
<li>Universal Marlin Support</li>
<dt>- Support for Model predictive temperature control "MPC"</dt>
<dt>- Support for Linear Advance</dt>
<dt>- Support for Input Shaping</dt>
<li>DWIN / DACAI / TJC / SYNWIT display support</li>
<li>Up to <b>300°c</b> Hotend</li>
<li>Improved support for Manual Mesh and CR/3D/BL-Touch</li>
<li><b>Manual</b> and <b>Probe Assisted</b> bed tramming</li>
<li>Tramming Wizard for Auto Bed Leveling versions</li>
<li>Calculate corner values of the bed, for easier bed tramming</li>
<li>Set Bed Screw Inset to easily find each corner</li>
<li>Editable physical dimensions (X/Y bed size and Z height)</li>
<li>Selectable mesh point grid from 3x3 to 9x9</li>
<li>Mesh editor for fine tuning Mesh Points</li>
<li>Improved Mesh viewer (two types of viewers)</li>
<li>Customizable Color theme</li>
<li>Long filename support with scroll</li>
<li>Baby Z-Stepping</li>
<li>Probe Stow/Deploy/Reset menu items</li>
<li>M48 Probe Test to Probe Settings menu</li>
<li>Firmware Retract: adjust retraction settings while printing</li>
<li>Filament management - Advanced pause features
<dt>- change filament mid-print (park head/unload/load)</dt></li>
<li>Configurable park-head position (default x=0 y=220 z=40)</li>
<li>Home axes after disabling motors</li>
<li>Configurable Z feed rate</li>
<li>Live move for all motors</li>
<li>Support for S-curve Acceleration</li>
<li>Restart printer menu item</li>
<li>Allow invert direction of the extruder</li>
<li>Support for filament runout sensor</li>
<dt>- Selectable runout filament sensor active state (LOW/HIGH/MOTION)</dt>
<dt>- Editable runout distance</dt>
<li>Support for SD card extension (Auto-mount menu item)</li>
<li>PID settings menus with viewable temperature plot graph</li>
<dt>- Able to view Bed or Nozzle temp on a graph during printing
<li>Lock screen</li>
<li>Customizable pre-heat functions</li>
<li>Enable/disable encoder beep/tick sound</li>
<li>Preview g-code thumbnail (use <a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-generate-a-gcode-preview">this </a>guide)</li>
<li>New print done screen</li>
<li>Two decimal positions for axis coordinates value</li>
<li>Z-Offset wizard</li>
<li>Editable minimum extrude temperature</li>
<li>Turn off the LCD and Adjustable Brightness</li>
<dt>- LCD Timeout - Automatic turn off (Screen Saver)</dt>
<li>Individual axis homing</li>
<li>Enable 250000 or 115200 bauds</li>
<li>Power failure / power-loss recovery</li>
<li>Enable/Disable Adaptive Step Smoothing</li>
<li>Z-Offset icon blinks to indicate active mesh leveling</li>
<li>Live End-stop diagnostics</li>
<li>Printcounter and Statistics</li>
<li>Toolbar with 11 configurable shortcut actions.</li>
</ul>
<br>
<p>This shows the two types of meshviewer as an example<br>
The newer colorful one has a more rainbow like characteristic</p>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img align="left" src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024101.jpg?alt=media&token=e3e4d698-c94e-45e7-a737-40cc7cee8a9c&_gl=1*avq7fv*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTQyMC4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a></p>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024312.jpg?alt=media&token=cbf0e249-625c-4b53-ba59-3c3d9baae963&_gl=1*1u5bnq0*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTU2OS4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a></p>
<br>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif" alt="latest release" style="max-width: 100%;"></a></p>
<br>
<p><strong>Select Color Menu</strong><br><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg"><img src="https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/2023-November/themes/Select_Colors.jpg" width="270" height="480" style="max-width: 100%;"></a></p>
<br>
<p><strong>Octoprint bed visualizer support</strong><br>
<a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png" width="350" height="225" style="max-width: 100%;"></a></p>
<br>
<br>
</ul>
<h2>More info on the Wiki pages</h2>
<ul>
<li>
<p><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-install-the-firmware"><strong>How to install the firmware</strong></a></p>
</li>
<li>
<p><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/Manual-Mesh"><strong>How to make the Manual Mesh</strong></a></p>
</li>
<li>
<p><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/3D-BLTouch"><strong>How to install a 3D/BLTouch</strong></a></p>
</li>
<li>
<p><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/Color-Themes"><strong>How to apply a color theme</strong></a></p>
</li>
<li>
<p><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/Octoprint"><strong>Octoprint settings</strong></a></p>
</li>
</ul>
<br>
<h2>Requirements</h2>
<p>THIS Release is ONLY compatible with:</p>
<ul>
<li>HC32F460x </li>
<dd><sup>Specifically for <b>KCTA</b>, but also can be used in <b>KETA</b></sup></dd>
</ul>
<p>Source Code is compatible with the following chips:</p>
<ul>
<li>GD32F103R<b>C</b>T6</li>
<li>N32F103R<b>C</b>T6 / N32G455REL7</li>
<li>Creality V<b>4.2.2</b></li>
<li>Creality V<b>4.2.7</b></li>
<dd><sup>STM32F103RET6</sup><sub> *some versions may not fit into RCT6</sub></dd>
<li>BTT SKR Mini E3 <sub><b>V3</b></sub> / <sub><b>V2</b></sub> / <sub><b>V3.0.1</b></sub></li>
<dd><sup>STM32G0B1RE / STM32F103RC / STM32F401RC</sup></dd>
</ul>
</body>
</html>

---

<html>
<body>
<p>Compatible LCD screens:</p>
<ul>
<li>A DWIN color display with encoder knob</li>
<dd>For using <b>ProUI</b><sup><i><u>ONLY</u></i></sup></dd>
<sup>DACAI, TJC, or SYNWIT displays may be used if enabled</sup>
<br>
<li>The following Touch or legacy monochrome screens are not supported by <b>ProUI:</b></li>
<dd><sup><u>Aquila Pro / D1 / C2</u></sup></dd>
<dd><sup><u>Ender-3 / Pro</u></sup></dd>
</ul>
<br>
<p>Firmware files not yet posted under <b>Assets</b> may be available at a later time. <br>Feel free to make a request for anything specific.</p><p><em> You can still use this source code to compile firmware for other printers, but they will not be able to use the Professional User Interface without the specific LCD screen. In that case, you rather use the most current Marlin source code.
You may also modify your printer to meet these requirements</em>.</p>
<br>
<h2>Precompiled firmware</h2>
</body>
</html>