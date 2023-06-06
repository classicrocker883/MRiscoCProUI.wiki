<html>
<body style="background-color:#707070;">
<h1 align="center">JUNE 2023</h1>
<p><a style="float:right" target="_blank"rel="noopener noreferrer nofollow"><img src="https://user-images.githubusercontent.com/18502096/197379769-0ee09e3b-e637-4353-ac5a-e0090256df47.jpg" width="270" height="480" align="right" style="max-width: 100%;"></a></p>
<h3 align="center">Version: <span style="font-size:125%">2.1.3d</span></h3>
<h2 align="center">What's new in this release</h2>
<ul>
<li>Mesh insets now save after restarting</li>
<li>Runout icon indicator over the Extruder flow dashboard icon</li>
<li>Dashboard Speed percentage also flashes speed in mm/s intermittently</li>
<li>Enhanced Gcode preview --- Preview QR code removed</li>
<li>Improved 3D/BL/CR-Touch auto leveling</li>
<li>Multiple Probing is now Extra Probing</li>
<li>Improved UBL Mesh viewer</li> 
<li>Bed Tramming Wizard --- Find average or absolute values</li>
<li>New <span style="font-size:125%">C35</span> custom g-code to launch Bed Tramming Wizard</li>
<li>Added toolbar option for parking head.</li>
<li>Force axes home to allow parking at pause</li>
<li>Raise Z when printing is aborted</li>
<li>Fix a possible bug with filename drawing in printing page</li>
<li>Fix Crash after removing SD card</li>
<li>Added <span style="font-weight:bolder">Creality Cloud Support</span></li>
<li>Adjust encoder knob speed rates</li>
<li>Fix stepper motor noise</li>
<li>Several minor bug fixes and Misc. optimizations</li>
<li>and many more fixes from latest <a href="https://github.com/MarlinFirmware/Marlin">Marlin's <i>bugfix 2.1.x</i></a></li>
</ul>
<p>Modifications in Source Code (<i>for custom builds</i>):</p>
<ul>
<li>TJC support to enable preview and grid mesh viewer</li>
<li>Added <strong>Creality CV laser module support</strong> with automatic file type detection</li>
</ul>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%">Note 1:</span></span> Due to lack of flash memory space in the Aquila's GD32/N32|F103<strong>RC</strong>T6 some features had to be disabled in the ProUI of <b>UBL</b> and <b>BLT</b> versions, including, but not limited to: TBA.</p>
</blockquote>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg><span style="font-size:115%">Note 2:</span></span> The latest releases are promoting UBL versions over ABL (BLT - BL Touch), but ABL/BLT versions will be available. MPC autotune is available for the hot-end as a replacement to PID autotune.</p>
</blockquote>
<p>This firmware is based on <a href="https://github.com/mriscoc/Ender3V2S1/">Mriscoc's Professional Firmware for the Creality Ender 3 V2/S1</a>.
<br>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-install-the-firmware">How to install the firmware</a></p>
<br>
This is a <strong>universal firmware</strong> that has been optimized and enhanced for both the Voxelab Aquila and Creality Ender 3 V2/S1. This firmware has also been developed to include support for <strong>HC32F460</strong> chips (aka <b>H32</b>) which is included in some Aquila X2 and C2 models.<br>
(However, it should be noted that it may not <i>yet</i> be fully available for "<strong>H32</strong>" labeled printers having the monochrome <big>
12864</big> LCD screens).
<br>
<dt style="float:left">***</dt><dt style="float:right">***</dt>
<dd><i>BL/3D/CR-touch may not be working for HC32 - such as in the <big>UBL</big>  and <big>BLT</big> versions.</i></dd><dd style="float:right">***</dd>
<dt>***</dt>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img align="left" src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024101.jpg?alt=media&token=e3e4d698-c94e-45e7-a737-40cc7cee8a9c&_gl=1*avq7fv*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTQyMC4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a></p>
<p><a target="_blank" rel="noopener noreferrer nofollow"><img src="https://firebasestorage.googleapis.com/v0/b/vsix-e2247.appspot.com/o/20230601_024312.jpg?alt=media&token=cbf0e249-625c-4b53-ba59-3c3d9baae963&_gl=1*1u5bnq0*_ga*MTE1MDg0NDQ3My4xNjg1ODIwMDE3*_ga_CW55HF8NVT*MTY4NTgyMDAxNi4xLjEuMTY4NTgyMTU2OS4wLjAuMA.." width="270" height="480" style="max-width: 100%;"></a><p>
This shows the two types of meshviewer as an example.<br>
The newer colorful one has a more rainbow like characteristic</p></p>
<br>
<h2>Requirements</h2>
<p>Compatible main boards with the following chips may use this firmware:</p>
<ul>
<li>GD32F103RCT6</li>
<li>N32F103RCT6</li> 
<li>Creality V<big>4.2.2</big></li>
<li>Creality V<big>4.2.7</big></li>
<dd><sup>STM32F103RET6 / RCT6</sup></dd>
<li>BTT SKR Mini E3 <sub><big>V3</big></sub> / <sub><big>V2</big></sub></li>
<dd><sup>STM32F401RC / STM32G0B1RE / STM32F103RE</sup></dd>
<br>
<li>A DWIN color display with encoder knob</li>
<dt style="float:right"><sub>DACAI, TJC, or SYNWIT displays may be used if enabled</sub></dt>
<dd>For using <b>ProUI</b><big><sub><u>ONLY</u></sub></big></dd>
<br>
<li>The following Touch or legacy monochrome screens are not supported by <span style="font-weight:bold">ProUI:</span></li>
<dd><sup><big>Aquila Pro / D1 / C2</big></sup></dd>
<dd><sup><big>Ender-3 / Pro</big></sup></dd>
</ul>
<p><span style="font-variant:small-caps;font-size:110%">Firmware files not yet posted under <b>Assets</b> may be available at a later time. <br>Feel free to make a request for anything specific.</span></p><p><em> You can still use this source code to compile firmware for other printers, but they will not be able to use the Professional User Interface.
You may also modify your printer to meet these requirements</em>.</p><br>
<h2>Versions</h2>
<ul>
<li><strong>Default-NP</strong>: If you have a near to stock machine then use this version</li><sup>Default No Probe</sup>
<li><strong>MM</strong>: If you do not have an auto leveling probe to create a bed mesh (for non-flat build surface) then use this version</li><sup>Manual Mesh</sup>
<li><strong>BLT</strong>: Use this version if you have a CR/3D/BL-Touch level sensor installed.</li><sup>BL-Touch</sup>
<li><strong>UBL</strong>: Similar to both MM and BLT - with more options, and the ability to view the mesh</li><sup><a href="https://marlinfw.org/docs/features/unified_bed_leveling.html" rel="nofollow">Unified Bed Leveling</a></sup>
</ul>
<p>You can download the firmware's <strong>latest files</strong> from the <i>Assets</i> at the bottom of<br>
the <strong><a href="https://github.com/mriscoc/Ender3v2/releases/latest">release page</a></strong>.<br>
<h3>UBL Information</h3>
<p>Binaries with UBL in their filename are similar to the bilinear leveling of <i>BLT</i>, but with extra features to provide users with more control and information. There are multiple guides about UBL, it's recommend reading about it before using this type of leveling system.</p>
<ul>
<li><a href="https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/" rel="nofollow">https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/</a></li>
<li><a href="https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin" rel="nofollow">https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin</a></li>
<li><a href="https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/" rel="nofollow">https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/</a></li>
</ul>
<br>
<h2>Special versions</h2>
<dt>These are the special configurations offered:</dt>
<dd>(List of file prefixes and suffixes)</dd>
<ul>
<li>- [ *-IS* ]<br> | Input Shaping *| _Only_ if you have means to do the initial calibration - Requires special breakout boards.</li>
<li>- [ *-MPC* ]<br> | MPC Autotune **| (replaces **PID** for hotend)</li>
<li>- [ *-Default-NP* ]<br> | Default-No Probe |</li>
<li>- [ *-BLT* ]<br> | BL-Touch | (Auto Bed Leveling - Bilinear)</li>
<li>- [ *-MM* ]<br> | Manual Mesh | (Mesh Bed Leveling)</li>
<li>- [ *-UBL* ]<br> | UBL | (Unified Bed Leveling)</li>
<li>- [ *-ProUI* ]<br> | ProUI | (ProUI **ENABLED**) - Toolbar, Gcode model preview, and other special features and options.</li>
<li>- [ *-NoPro* ]<br> | No ProUI | (ProUI **DISABLED**) - Does not have features listed.</li>
</ul>
*Do not use `Input Shaping` (file ending with _-IS_) if you **do not** have the necessary devices for calibration.
<ul>
<li>All firmware version types have Linear Advance enabled <dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/LinearAdvance">Linear Advance</a> - M900</dd></li>
<li>Input Shaping is enabled with files ending with "<i>-IS</i>"<dd><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/InputShaping">Input Shaping</a> - M593</dd></li>
<li>MPC is enabled in firmware files containing "<i>-MPC</i>"<dd><a href="https://marlinfw.org/docs/features/model_predictive_control.html">Model Predictive Temperature Control</a></dd></li>
<dt>MPC has proven to be a better algorithm for keeping the nozzle temperature stable, and is also very useful for high power heaters. It does take some getting used to how it works if you are unfamiliar with it. It's recommended for advanced users, so stick to the default PID versions, especially if your printer is relatively stock</dt>
</ul>
<br>
<h1>Firmware features</h1>
<ul>
<li>Universal Marlin Support</li>
<dt>- Support for Model predictive temperature control "MPC"</dt>
<dt>- Support for Linear Advance and Input Shaping</dt>
<li>DWIN / DACAI / TJC / SYNWIT display support</li>
<li>Up to <b><span style="font-size:110%">300°c</span></b> Hotend</li>
<li>Improved support for <span style="font-variant:small-caps">Manual Mesh</span> and <span style="font-variant:small-caps">CR/3D/BL-Touch</span></li>
<li><b>Manual</b> and <b>Probe Assisted</b> bed tramming</li>
<li>Tramming Wizard for <span style="font-variant:small-caps">Auto Bed Leveling</span> versions</li>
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
<dt>- Able to view <span style="font-variant:small-caps">Bed</span> or <span style="font-variant:small-caps">Nozzle</span> temp on a graph during printing
<li>Lock screen</li>
<li>Customizable pre-heat functions</li>
<li>Enable/disable encoder beep/tick sound</li>
<li>Preview g-code thumbnail (use <a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-generate-a-gcode-preview">this </a>guide)</li>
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
<br>

</ul>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif" alt="latest release" style="max-width: 100%;"></a></p>
<br>
<p><strong>Select Color Menu</strong><br><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg" width="270" height="480" style="max-width: 100%;"></a></p>
<br>
<p><strong>Octoprint bed visualizer support</strong><br>
<a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png" width="350" height="225" style="max-width: 100%;"></a></p>
<br>
<br>
</ul>
<h2>More info on the Wiki pages</h2>
<ul>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-install-the-firmware"><strong>How to install the firmware</strong></a></p>
</li>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/Manual-Mesh"><strong>How to make the Manual Mesh</strong></a></p>
</li>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/3D-BLTouch"><strong>How to install a 3D/BLTouch</strong></a></p>
</li>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/Color-Themes"><strong>How to apply a color theme</strong></a></p>
</li>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/Octoprint"><strong>Octoprint settings</strong></a></p>
</li>
</ul>
<br>
<h2>Precompiled firmware</h2>
</body>
</html>
