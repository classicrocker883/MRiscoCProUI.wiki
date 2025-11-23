<!--
-Hidden from view-
<body style="background-color:#707070;">
Revised with newer Marlin
Templates:
<li><a href="https://github.com/MarlinFirmware/Marlin/pull/25996">Revert M206 Home Offset behavior</a></li>

-->

<html>
<body>
<h1 align="center">NOVEMBER 2025 REV.1</h1>
<h3 align="center">Version: <b>2.1.3g-11-HC32-1</b></h3>
<p><a style="float: right;" target="_blank" rel="noopener noreferrer nofollow"><img src="https://github.com/classicrocker883/MRiscoCProUI/assets/18502096/30ed1822-e5d5-4be5-9283-636390933178" width="270" height="480" align="right" style="max-width: 100%;"></a></p>
<h4 align="center">Continually updating with Marlin <b><a href="https://github.com/MarlinFirmware/Marlin">bugfix-2.1.x</a></b></h4>
<h3 align="center"><sub>⬂ List of recent updates ⬃</sub></h3>
<h3 align="center"><sup><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/What's-New-in-this-Release">What's new in this release</a></sup></h3>
<h3 align="right">⍟<a href="https://classicrocker883.github.io/firmware-selector"> Firmware Selector </a>⍟</h3><a href="https://classicrocker883.netlify.app/firmware-selector"><img src="https://classicrocker883.github.io/assets/img/firmware-selector.gif" width="200" height="200" align="right"></a>
</body>
</html>

>[!TIP]
>You can use the [Firmware Selector](https://classicrocker883.github.io/firmware-selector) to help choose which file to download.
><h3><a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-install-the-firmware">How to install the firmware</a></h3>
><p>To update the firmware, choose the file ending in <i>.bin</i> and place it in your SD card:</p>
><sup>(You may need to rename the file if reinstalling or if it doesn't flash the first time)</sup>
>
>- For an <b>Aquila</b> board, put it inside a folder named "<i>firmware</i>"
>- For a <b>Creality</b> board, put it in the <i>root</i> folder of the drive
><sup>Or *unless* otherwise specified</sup>
><p></p>If you have not yet updated your LCD since: 2024-December,
>
>please flash the new <a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-update-the-display"><i>DWIN_SET</i></a> now!

---

>[!IMPORTANT]
>🚩To use <i>this</i> version, you must✶ <a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-update-the-display">update</a> the <b>DWIN_SET</b> to the LCD screen. New ICON's have been added, and others were remastered.
>
>1. Choose a <b>DWIN_SET</b> from the "display assets" folder
>2. Copy it to the root of an SD card
>3. Remove the name in ( ) from the folder
><sup> e.g. "DWIN_SET (Original)" => "DWIN_SET"</sup>
>4. Open the back of the LCD, insert the card📲
>5. Turn on power, wait until the screen goes Blue🔵 to Red🔴
>6. Turn off, remove card⤵. Good to go!✅
>
>><p>✶ <i>Technically you don't have to reflash the new DWIN_SET, but some ICON's will be missing if you do not.</i></p>
<br>

>[!WARNING]
>### 🚧Please be aware of the following:
>⚠️Previous Issue of it restarting when saving/store settings has been fixed. HOWEVER, now there is a current Issue to be addressed:
>The screen <b>freezes and restarts</b> when SD card is inserted. This means that everything <i>so far</i> seems to work correctly as it should, except for when an <b>SD card is inserted</b>, so printing may not be possible <i>unless</i> you use USB serial interface to upload the file (through a slicer or something like Pronterface).
>
>⚠️Previous [Gcode Preview Thumbnails Issue](https://github.com/classicrocker883/MRiscoCProUI/issues/64) has been FIXED! Thank you @Nazar78 for your help.
>
>While using *_BLT* or *_MM* versions, if you encounter the bed Mesh not saving...
>[This workaround](https://github.com/classicrocker883/MRiscoCProUI/issues/41#issuecomment-1600065609) resolves the issue without having to redo the mesh again.
>
>1. Build Mesh (first time)
>2. Save Mesh
>3. After any time you Power Off and Power On -->  
>3a. Go to Control/Advanced Settings/Load Settings  
>-OR-  
>3b. Load this into your Start Gcode
>>     G28 ; Home
>>     M501 ; Load settings
>>     M420 S1 ; Pull your mesh bed level
>>     ;(Remaining Gcode / Start Print)>>>
> If you experience _[this issue](https://github.com/mriscoc/Ender3V2S1/issues/1009)_ as it starts printing --> **Mesh leveling data is drawing over the printing screen**
> The correct way of set the start G-code script is detailed in: **[Slicer Gcode Scripts](https://github.com/classicrocker883/MRiscoCProUI/wiki/Slicer-G-code-Scripts)**
> Otherwise I would advice just **not** using `G29` to build a mesh in the Gcode, but instead manually make one before printing, or just make one mesh for all prints.

<html>
<body>
<hr>
<details>
  <summary><h1>⬇️<em>Click to expand for detailed information</em>ℹ️</h1></summary>
<br>
<p>This is a <b>universal firmware</b> that has been optimized and enhanced for both the Voxelab Aquila and Creality Ender-3 V2/S1.
<br>This is based on <a href="https://github.com/mriscoc/Ender3V2S1/">MriscoC's Professional Firmware for the Creality Ender-3 V2/S1</a>. This particular build release is for the LCD color displays of <b>Voxelab Aquila</b> or similar variant. However, firmware for <b>Aquila C2</b> monochrome LCD (128x64) are available. If you are using a <b>Creality</b> brand screen you can try the <i>-TJC</i> version.</p>
Firmware for builds are available here:<br>
<ul>
<li><a href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3g-11-1">Aquila Build</a></li>
Voxelab Aquila S3/X3 - use <i>_IND</i> (Induction Probe)
<li><a id="versions" href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3g-11-ender3-1">Ender-3 V2/S1 Build</a></li>
<li><a href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3g-11-C2-1">Aquila C2 Build</a></li>
Having monochrome 12864 LCD
</ul>

<h2>🆕<strong>Recent Updates</strong></h2>
<ul>
<li><code>EDITABLE_HOMING_FEEDRATE</code> is now available in most, if not <b>all</b>, builds</li>
<li><a href="https://github.com/classicrocker883/MRiscoCProUI/releases/tag/2.1.3f-12">Other Aquila Builds linked here</a></li>
<li>Voxelab Aquila S3/X3 and use <i>_IND</i> - Induction Probe</li>
<li>Aquila C2 w/ monochrome 12864 LCD is supported having standard UI</li>
<li>BTT SKR Mini E3 <i>V3</i> / <i>V2</i> / <i>V3.0.1</i> finally supported for ProUI - (4.3" Stock Aquila/Ender-3 V2 Color LCD)</li>
<dd><sup>If you have a TFT or <b>other</b> display, you can request firmware *<i>.bin</i> files to be made, or compile your own</sup></dd>
<li><a href="https://biqu.equipment/products/microprobe-v1-0-for-b1-printers-h2-extruders-ender-3">BIQU MicroProbe V2.0</a> is now supported with <i>_BMP</i> prefix</li>
<li><a href="https://www.creality3dofficial.com/products/spider-high-temperature-hotend?srsltid=AfmBOoopPRKmdI4IKLjNHkuUQmYSSmZaQ---n_GYx-iLFP3SxFEL0MiR">Creality Spider Speedy Ceramic Hotend</a> is now supported with <i>_SPDY5</i> prefix</li>
<li>Creality E3 Free-runs + Ender-3 S1 | <b>F1</b>/<b>F4</b> board support (<a href="#versions">See Ender-3V2 build</a>)</li>
</ul>
<br>
<h2>📚Versions</h2>
<dl>
<dt>These are the configurations offered:</dt>
</dl>
<h3>Bed Leveling Options</h3>
<ul>
<li><b>[ _Default-NP ]</b>: Use if you have a near stock machine</li><sup>Default No Probe</sup>
<li><b>[ _MM ]</b>: Create a bed mesh without an auto bed probe</li><sup><a href="https://marlinfw.org/docs/gcode/G029-mbl.html" rel="nofollow">Manual Mesh Bed Leveling</a></sup>
<li><b>[ _BLT ]</b>: Use if you have a CR/3D/BL-Touch level sensor installed.</li><sup><a href="https://marlinfw.org/docs/features/auto_bed_leveling.html" rel="nofollow">Bilinear Auto Bed Leveling</a></sup>
<li><b>[ _UBL ]</b>: Similar to both MM and BLT - with more options. Recommended over BLT</li><sup><a href="https://marlinfw.org/docs/features/unified_bed_leveling.html" rel="nofollow">Unified Bed Leveling</a></sup>
</ul>
<h3>Special Versions</h3>
<dl>
<dt><sup>(List of file prefixes and suffixes)</sup></dt>
</dl>
<ul>
<dd><ins><b>ProUI Extra Features</b></ins></dd>
<li><b>[ -ProUI-EX ]</b><br> | Toolbar, change bed physical dimensions | (Change other special features and options without having to reflash)</li>
<p></p>
<dd><ins><b>Alternative Boards</b></ins></dd>
<sub>See under Aquila Model</sub>
<li><b>[ _SKR-Mini-E3- ]</b><br> | BTT SKR Mini E3 | (V2.0, V3.0, V3.0.1)</li>
<dd>
<i>V2</i>: <code>STM32F103RC</code> chip<br>
<i>V3</i>: <code>STM32G0B1RE</code> chip<br>
<i>V3_0_1</i>: <code>STM32F401RC</code> chip</dd>
<sub>See under Ender Model</sub>
<li><b>[ _E3-Free-runs ]</b><br> | Creality E3 Free-runs | (Creality board - TMC2209 drivers)</li>
<li><b>[ -S1&lt;F1/F4&gt; ]</b><br> | Creality Ender-3 S1 | (Check to see whether you have F1 or F4)</li>
<dd>
<i>-S1-F1</i>: <code>STM32F103RC</code> chip and <code>CREALITY_V24S1_301</code> board<br>
<i>-S1-F4</i>: <code>STM32F401RC</code> chip and <code>CREALITY_V24S1_301F4</code> board
</dd>
<p></p>
<dd><ins><b>LCD Displays</b></ins></dd>
<li><b>[ DWIN ]</b><br> | Stock DWIN LCD | (No actual prefix)</li>
<li><b>[ TJC- ]</b><br> | Creality TJC LCD | (As aftermarket or sometimes used in stock Creality machines)</li>
<li><b>[ C2- ]</b><br> | Monochrome 128x64 LCD | (Used in Aquila C2 and original Ender-3/CR-10)</li>
<sup>This has <b>NO</b> ProUI capabilities</sup>
<p></p>
<dd><ins><b>Features</b></ins></dd>
<li><b>[ _SPRT13 ]</b><br> | Sprite Extruder | (Uses thermistor # 13)</li>
<li><b>[ _SPDY5 ]</b><br> | Spider Speedy Ceramic Hotend | (Uses thermistor # 5)</li>
<li><b>[ _IND ]</b><br> | Inductive Sensor | (Probe used on X3/S2 models)</li>
<li><b>[ _BMP ]</b><br> | BIQU MicroProbe V2.0 | (Alternative to <b>CR</b>/<b>3D</b>/<b>BL</b>/-<b>Touch</b>)</li>
<sup>Use <b>ONLY</b> this firmware with <i>_BMP</i> if you <b>DO</b> have this probe</sup>
<p></p>
<dd><ins><b>Options</b></ins></dd>
<li><b>[ -IS ]</b><br> | Input Shaping | (Similar to <b>Linear Advance</b>)</li>
<sup>Use <b>ONLY</b> if you mean to do the initial calibration✶</sup>
<li><b>[ -MPC ]</b><br> | MPC Autotune | (Replaces <b>PID</b> for hotend)</li>
</ul>
<sup>✶Reminder: Do not use `Input Shaping` (file suffix <i>-IS</i>) <b>unless</b> you do the necessary calibration.<br>
Prints will be effected regardless. May require a special breakout board or test prints to calibrate.<br>
See <a href="#information"><b>Related Information below</b></a></sup>
<br>
<h3>UBL Information</h3>
<p>Binaries with UBL in their filename are similar to the bilinear leveling of <i>BLT</i>, but with extra features to provide users with more control and information. There are multiple guides about UBL, it's recommend reading about it before using this type of leveling system.</p>
<ul>
<li><a href="https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/" rel="nofollow">https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/</a></li>
<li><a href="https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin" rel="nofollow">https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin</a></li>
<li><a href="https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/" rel="nofollow">https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/</a></li>
</ul>
<h3 id="information">Related Information</h3>
<ul>
<li>All firmware version types have Linear Advance enabled <dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/LinearAdvance">Linear Advance</a> - M900</dd></li>
<li>Input Shaping is enabled with files ending with "<i>-IS</i>"<dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/InputShaping">Input Shaping</a> - M593</dd>
<p><sub>How to calibrate <b>Input Shaping</b> <i>without</i> extra hardware</sub></p>

[Teaching Tech - Input Shaping: Step by Step guide](https://youtu.be/7VLuz3hReYw)

[Chris' Basement - Marlin Input Shaper](https://youtu.be/6zMNwiJX2CQ)

[How to setup Input Shaping](https://youtu.be/1-E-HsOIu3U)
</li>
<li>MPC is enabled in firmware files containing "<i>-MPC</i>"<dd><a href="https://marlinfw.org/docs/features/model_predictive_control.html">Model Predictive Temperature Control</a></dd></li>
<dt>MPC has proven to be a better algorithm for keeping the nozzle temperature stable, and is also very useful for high power heaters. It does take some getting used to how it works if you are unfamiliar with it. It's recommended for advanced users, so stick to the default PID versions, especially if your printer is relatively stock</dt>
</ul>
<br>
<h1>✨Firmware Features</h1>
<ul>
<li>Universal Marlin Support</li>
<dt>- Support for Model predictive temperature control "MPC"</dt>
<dt>- Support for Linear Advance</dt>
<dt>- Support for Input Shaping</dt>
<li>DWIN / DACAI / TJC / SYNWIT display support</li>
<li>Up to <b>300°c</b> Hotend♨️</li>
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
<dt>- Change filament mid-print (park head/unload/load)</dt></li>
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
<li>Preview G-code thumbnail (use <a href="https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-generate-a-gcode-preview">this </a>guide)</li>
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
<li>Toolbar with 12 configurable shortcut actions.</li>
</ul>
<br>
<p>This shows the two types of meshviewer as an example;<br>
the newer colorful one has a more rainbow like characteristic:</p>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img align="left" src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024101.jpg?alt=media&token=e3e4d698-c94e-45e7-a737-40cc7cee8a9c&_gl=1*avq7fv*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTQyMC4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a></p>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024312.jpg?alt=media&token=cbf0e249-625c-4b53-ba59-3c3d9baae963&_gl=1*1u5bnq0*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTU2OS4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a></p>
<br>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif" alt="latest release" style="max-width: 100%;"></a></p>
<br>
<p><strong>Select Color Menu</strong><br><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg"><img src="https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/themes/Select_Colors.jpg" width="270" height="480" style="max-width: 100%;"></a></p>
<br>
<p><strong>Octoprint bed visualizer support</strong><br>
<a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png" width="350" height="225" style="max-width: 100%;"></a></p>
<br>
<br>
</ul>
<h2>🔍More info on the 🌐Wiki pages</h2>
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
<h2>📋Requirements</h2>
Compatible mainboards with the following chips:<br>
<sup>✶Some versions may not fit into certain chip types</sup>
<small>
<ol type="i">
<li><sub><code>RC</code>: 256kb</sub></li>
<li><sub><code>RE</code>: 512kb</sub></li>
</ol>
</small>
<ul>
<li>GD32F103R<b>C</b>T6</li>
<li>N32F103R<b>C</b>T6 / N32G455REL7</li>
<li>Creality | <sub><b>V4.2.2</b></sub> / <sub><b>V4.2.7</b></sub></li>
<dd><sup><code>STM32F103RET6</code></sup></dd>
<li>BTT SKR Mini E3 | <sub><b>V3</b></sub> / <sub><b>V2</b></sub> / <sub><b>V3.0.1</b></sub></li>
<dd><sup><code>STM32G0B1RE</code> / <code>STM32F103RC</code> / <code>STM32F401RC</code></sup></dd>
<li>Creality E3 Free-runs (<a href="#versions">See Ender-3V2 build</a>)</li>
</ul>
<p><br>❓ <strong>The follow may apply to you if the mainboard chip supports 256KB max</strong></p>
<blockquote>
<p><br><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%"><b>Note ➀</b>:</span></span> Due to lack of flash memory space in the Aquila's GD32/N32|F103<b>RC</b>T6, <br>some features had to be disabled in the ProUI of <b>UBL</b> and <b>BLT</b> versions, <br>including, but not limited to:</p>
<dl>
<dt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Configuration.h</dt>
-----------------------------
</dl>
<ul>
<li><code>HOST_KEEPALIVE_FEATURE</code></li>
<dd><sup>Sends a busy status message to the host</sup></dd>
<li><code>PREHEAT_2_LABEL</code></li>
<dd><sup>'ABS'</sup></dd>
<li><code>PREHEAT_3_LABEL</code></li>
<dd><sup>'Warmup'</sup></dd>
<li><code>G26_MESH_VALIDATION</code></li>
<dd><sup>G26</sup></dd>
<li><code>NOZZLE_CLEAN_FEATURE</code></li>
<dd><sup>G12 P&lt;#&gt; S&lt;#&gt; T&lt;#&gt;</sup></dd>
<li><code>HAS_LOCKSCREEN</code></li>
<dd><sup>Simple lockscreen</sup></dd>
<li><code>ACTIVATE_MESH_ITEM</code></li>
<dd><sup>Active Mesh Leveling menu option</sup></dd>
</ul>
<br>
<dl>
<dt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Configuration_adv.h</dt>
-----------------------------
</dl>
<ul>
<li><code>POWER_LOSS_RECOVERY</code></li>
<dd><sup>Continue Print after Power-Loss</sup></dd>
<li><code>M114_DETAIL</code></li>
<dd><sup>Use 'M114' for details to check planner calculations</sup></dd>
<li><code>CANCEL_OBJECTS</code></li>
<dd><sup>Use 'M486' to allow Marlin to skip objects</sup></dd>
<li><code>AUTO_REPORT_POSITION</code></li>
<dd><sup>M154 S&lt;seconds&gt;</sup></dd>
<li><code>EXTENDED_CAPABILITIES_REPORT</code></li>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&gt; <code>M115_GEOMETRY_REPORT</code>
<dd><sup>'M115' outputs Firmware Capabilities (enabled features)</sup></dd>
<li><code>REALTIME_REPORTING_COMMANDS</code></li>
<dd><sup>Report position and state of the machine</sup></dd>
</ul>
<br>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%"><b>Note ➁</b>:</span></span> The latest releases are promoting UBL versions over ABL (BLT - BL Touch), but ABL/BLT versions will be available. MPC autotune is available for the hot-end as a replacement to PID autotune.</p>
</blockquote>
<br>
<p>Compatible LCD Screens:</p>
<em>
    <p>You will not be able to use the Professional User Interface without the specific LCD screen.<br>
    You may modify your printer to meet these requirements.<br>
    Even though firmware is available for the legacy monochrome screens, you can use the most current Marlin source code instead.</p>
</em>
<ul>
<li>A DWIN color display with encoder knob</li>
<sup>DACAI, TJC, or SYNWIT displays may be used</sup>
<br>
<li>The following touchscreen models are not supported by <b>ProUI</b>:</li>
<dd><sup><u>Aquila Pro / D1 </u></sup></dd>
<dd><sup><u>Ender-3 S1 Pro</u></sup></dd>
</ul>
</details>
</body>
</html>

### Special Contributions:

@Nazar78
@gcardoso22
@wlkmanist
@natey416
@bdleung

<br>

<p>You can try the <b>Firmware Selector</b> if you need help choosing the right firmware for your printer.</p><a href="https://classicrocker883.netlify.app/firmware-selector"><img src="https://classicrocker883.github.io/assets/img/firmware-selector.png" width="200" height="200"></a>
<br>

## Precompiled Firmware⤵️