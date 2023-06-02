<h1>MAY 2023</h1>
<h2>What's new in this release</h2>
<ul>
<li>Runout icon indicator over the Extruder flow dashboard icon.</li>
<li>Dashboard Speed shows the current axes speed in mm/s intermittently with the speed percentage</li>
<li>Enhanced preview with arbitrary thumbnail size</li>
<li>Preview QR code removed for improve support with some display units</li>
<li>Improved 3D/BL/CRTouch auto leveling</li>
<li>Enable BLTouch HS mode for bed tramming wizard</li>
<li>Set Multiple probing to 0 as default</li>
<li>Better limits for mesh insets editing</li>
<li>New C35 custom g-code for launch the bed tramming wizard.</li>
<li>Added toolbar option for parking head.</li>
<li>Force axes homing to allow parking at pause</li>
<li>Raise Z when printing is aborted</li>
<li>Fix a possible bug with filename drawing in printing page</li>
<li>Fix Crash after removing SD card <a class="issue-link js-issue-link" data-error-text="Failed to load title" data-id="1690297004" data-permission-text="Title is private" data-url="https://github.com/mriscoc/Ender3V2S1/issues/894" data-hovercard-type="issue" data-hovercard-url="/mriscoc/Ender3V2S1/issues/894/hovercard" href="https://github.com/mriscoc/Ender3V2S1/issues/894">#894</a></li>
<li>Several minor bug fixes and Misc. optimizations</li>
<li>and many more fixes from latest Marlin's bugfix 2.1.x</li>
</ul>
<p>In source (need a custom build):</p>
<ul>
<li>TJC support to enable preview and grid mesh viewer</li>
<li>Added <strong>Creality CV laser module support</strong> with automatic file type detection</li>
<li>Added <strong>Creality Cloud Support</strong></li>
<li>Menu items value faster/smooth change rate</li>
<li>More #define flags to disable features to help to reduce code size</li>
<li>Many improvements from the latest Marlin's bugfix sources</li>
</ul>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg>Note</span>1: In latest releases I'm promoting UBL versions over ABL, but ABL versions will be available through custom compile. If you had a <code>G29</code> to make an ABL leveling before each print change it to <code>G29 P1</code> for UBL. MPC is also being incorporated in replacement of the hot-end PID which will continue to be available on custom compiles.</p>
</blockquote>
<blockquote>
<p><span class="color-fg-accent"><svg class="octicon octicon-info mr-2" viewBox="0 0 16 16" version="1.1" width="16" height="16" aria-hidden="true"><path d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z"></path></svg>Note</span>2: Due to lack of program memory space in the STM32<strong>F4</strong>01RCT6 SoC some features had to be disabled for the F4 UBL firmware version, for example: BAUD_RATE_GCODE, INDIVIDUAL_AXIS_HOMING_SUBMENU, SOUND_MENU_ITEM, LONG_FILENAME_WRITE_SUPPORT, BINARY_FILE_TRANSFER, POWER_LOSS_RECOVERY.</p>
</blockquote>
<h2>CV LASER MODULE SUPPORT for Ender-3S1!!</h2>
<p><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/CVLM">https://github.com/mriscoc/Special_Configurations/releases/tag/CVLM</a><br>
<a target="_blank" rel="noopener noreferrer" href="https://github.com/mriscoc/Ender3V2S1/assets/2745567/a9b58e8f-d646-443c-93a2-c1200dc0844a"><img src="https://github.com/mriscoc/Ender3V2S1/assets/2745567/a9b58e8f-d646-443c-93a2-c1200dc0844a" alt="laser-small" style="max-width: 100%;"></a></p>
<p>This firmware is based on <a href="https://github.com/MarlinFirmware/Marlin">Marlin</a>, has been optimized and has enhancements for the Creality Ender 3 V2/S1 printer. This is an <strong>universal firmware</strong> that can be used in both RET6 and RCT6 STM32FX chips that have 256k or 512k Flash memory. The firmware and its wiki are not really intended for beginners but as a supplement to already existing guides.</p>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-install-the-firmware">How to install the firmware</a></p>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main.jpg"><img align="left" src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main.jpg" width="270" height="480" style="max-width: 100%;"></a></p>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main-iconset.jpg"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main-iconset.jpg" width="270" height="480" style="max-width: 100%;"></a></p>
<h2>Requirements</h2>
<p>In order to use this firmware, your printer must meet the following requirements:</p>
<ul>
<li>A compatible control board: Creality 4.2.2, 4.2.3, 4.2.7, V24S1_301 or SKR Mini E3 V3 for Ender series printers with a STM32F103 or STM32F401 SoC.</li>
<li>A DWIN, DACAI, TJC or SYNWIT color display with encoder knob. Touch or legacy monochrome screens are not supported.</li>
</ul>
<p><em>You can modify your printer to meet these requirements</em>.</p>
<h2>Versions</h2>
<ul>
<li><strong>Ender 3v2 MM</strong>: if you have the Ender 3v2 near to stock then use this version (Manual Mesh).</li>
<li><strong>Ender 3v2 BLT</strong>: use this version if you installed a CR/3D/BLTouch level sensor in the Ender 3v2.</li>
<li><strong>Ender 3S1</strong>: use this version if you have an Ender 3S1 printer with CRTouch, (F1 is for the STM32F103 and F4 is for the STM32F401 SoC)</li>
</ul>
<p>You can download the <strong>latest binaries</strong> from the assets at the bottom of<br>
the <strong><a href="https://github.com/mriscoc/Ender3v2/releases/latest">release page</a></strong>.<br>
To know if you have the last release go to the info page in the display of<br>
your printer and compare the release build date with the name of the binary<br>
file. The filename follows the convention:</p>
<blockquote>
<p>Ender3V2-422-MM-<strong>YYYYMMDD</strong>.bin</p>
</blockquote>
<p>Where YYYYMMDD indicates the date of the build. 422 refers to the mainboard<br>
version <strong>4.2.2</strong>, 423 refers to the mainboard version <strong>4.2.3</strong>, and 427 is for the <strong>4.2.7</strong> mainboard version, if you got<br>
a <strong>4.3.1</strong> board use the 422 version. SKRMINI version is currently for the<br>
BTT SKR Mini E3 V3 board (needs a screen adapter).</p>
<p>For example, if you want a firmware for your Ender-3 V2 printer with a control<br>
board version 4.2.2, CRTouch and support for UBL, you should download the file:</p>
<blockquote>
<p>Ender3V2-422-BLTUBL-YYYYMMDD.bin</p>
</blockquote>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://user-images.githubusercontent.com/2745567/168324748-0c6dca47-41f3-4ad5-9146-a1a3caf6a7ce.jpg"><img src="https://user-images.githubusercontent.com/2745567/168324748-0c6dca47-41f3-4ad5-9146-a1a3caf6a7ce.jpg" alt="Identificando_version_de_placa" style="max-width: 100%;"></a></p>
<h3>UBL versions</h3>
<p>Binaries with UBL in their filename have support for <a href="https://marlinfw.org/docs/features/unified_bed_leveling.html" rel="nofollow">Marlin Unified Bed Leveling</a>, this system is similar to the bilinear leveling but with a few extra features to provide users with more control. There are multiple guides on the web about UBL, we recommend reading about it before using this new leveling system.</p>
<ul>
<li><a href="https://marlinfw.org/docs/features/unified_bed_leveling.html" rel="nofollow">https://marlinfw.org/docs/features/unified_bed_leveling.html</a></li>
<li><a href="https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/" rel="nofollow">https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/</a></li>
<li><a href="https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin" rel="nofollow">https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin</a></li>
<li><a href="https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/" rel="nofollow">https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/</a></li>
</ul>
<h3>Model Predictive Temperature Control (<a href="https://marlinfw.org/docs/features/model_predictive_control.html" rel="nofollow">MPC</a>)</h3>
<p>From this version <a href="https://github.com/mriscoc/Special_Configurations/releases/tag/MPC">MPC</a> is being incorporated in all versions. MPC has proven to be a better algorithm for keeping the nozzle temperature stable, and is also very useful for high power heaters.</p>
<h2>Special versions</h2>
<p>There are several special configurations here: <a href="https://github.com/mriscoc/Special_Configurations/releases">https://github.com/mriscoc/Special_Configurations/releases</a></p>
<ul>
<li><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/LinearAdvance">Linear Advance (LA) versions</a></li>
<li><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/InputShaping">Input Shaping (IS) versions</a></li>
<li><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/T5">Marlin #5 temperature sensor V6/Volcano</a></li>
<li><a href="https://github.com/mriscoc/Special_Configurations/releases/tag/T13">Marlin #13 (3950) temperature sensor 300°C support (Sprite Extruder Pro)</a></li>
</ul>
<h2>Community links</h2>
<ul>
<li><a href="https://t.me/ender3v2s1firmware" rel="nofollow">Telegram</a></li>
<li><a href="https://www.reddit.com/r/Ender3v2Firmware" rel="nofollow">Reddit</a></li>
<li><a href="https://www.facebook.com/groups/ender3v2firmware" rel="nofollow">Ender 3V2 Facebook</a></li>
<li><a href="https://www.facebook.com/groups/ender3s1printer" rel="nofollow">Ender 3S1 Facebook</a></li>
</ul>
<h2>Donations</h2>
<p>Thank you for your support, I receive donations through <a href="https://www.patreon.com/mriscoc" rel="nofollow">Patreon</a> and <a href="https://www.paypal.com/paypalme/mriscoc" rel="nofollow">Paypal</a></p>
<p><a href="[https://www.paypal.com/donate?business=85SPAAR6UZEE8&amp;currency_code=USD](https://www.paypal.com/donate?business=85SPAAR6UZEE8&currency_code=USD)" rel="nofollow"><img src="https://camo.githubusercontent.com/361950b331ef676b7eec436a4dbe5a7ce47211a6623dcc889b1f5b7b611b27df/68747470733a2f2f7777772e70617970616c6f626a656374732e636f6d2f656e5f55532f692f62746e2f62746e5f646f6e61746543435f4c472e676966" data-canonical-src="https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif" style="max-width: 100%;"></a></p>
<h1>Firmware features</h1>
<ul>
<li>Universal RCT6/RET6 Ender 3 V2/S1 Support</li>
<li>DWIN / DACAI / TJC / SYNWIT display support</li>
<li>Improved support for Manual Mesh and CR/3D/BLTouch</li>
<li>User configurable power lost recovery enabler</li>
<li>Manual and assisted bed tramming</li>
<li>Tramming Wizard for BL/3D/CRTouch versions</li>
<li>Long filename support with scroll</li>
<li>Axis value in dash board shows actual position of the axes, including Z leveling</li>
<li>Baby Z-Stepping</li>
<li>Firmware Retract</li>
<li>Advanced pause feature</li>
<li>Configurable park-head position (default x=240 y=220)</li>
<li>Filament change support</li>
<li>Filament management (load/unload/park head) in prepare menu</li>
<li>Print Flow on Motion and Tune menu</li>
<li>Home axis after motor disabling</li>
<li>Fastest Z feed rate</li>
<li>Live move for all motors but extruder</li>
<li>Support for S-curve Acceleration</li>
<li>Reboot printer item on control menu</li>
<li>Increase extruder feed rate limit to 150 for BMG users</li>
<li>Allows to invert direction of the extruder on Motion menu</li>
<li>Support for BTT Smart filament sensor</li>
<li>Selectable runout filament sensor active state (LOW/HIGH/MOTION)</li>
<li>Editable runout distance</li>
<li>Support for memory card extensions via Media Update (auto-mount) Enable/Disable menu item</li>
<li>PID popup with temperature plot</li>
<li>Lock screen</li>
<li>Editable physical dimensions</li>
<li>Mesh viewer, leveling progress and editor</li>
<li>Custom pre-heat</li>
<li>Enable/disable beeps sound</li>
<li>View of g-code embedded thumbnail (use <a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-generate-a-gcode-preview">this </a>guide)</li>
<li>New print done screen</li>
<li>Two decimal positions for axis coordinates value</li>
<li>New Z-Offset wizard</li>
<li>New PID settings menus</li>
<li>PID moves the head to the center for more accuracy</li>
<li>Leveling bed temperature linked to bed PID temperature</li>
<li>Editable extrude minimum temperature</li>
<li>Brightness settings on tune menu</li>
<li>Turn off the backlight of the lcd in the tune menu</li>
<li>New status line system, allows the scroll of large messages</li>
<li>Home submenu with individual axis homing</li>
<li>Enabled user setting for 115200 bauds (Creality Box compatibility)</li>
<li>Head parking before recovery after power failure</li>
<li>Offset icon changes to show leveling status</li>
<li>Live end-stop diagnostic page</li>
<li>Move bed to front after cancelling a print.</li>
<li>Editable firmware retracts settings for Tune and filament settings menu</li>
<li>Print Statistics page accessible from the Advanced Settings menu</li>
<li>Toolbar with 11 configurable shortcuts actions.</li>
<li>Support in source code of control menus for LED lights as the Neopixel</li>
<li>Support up to 10 Preheat settings (needs own compile)</li>
<li>Support for Model predictive temperature control "MPC" (needs own compile)</li>
<li>Support for Linear Advance and Input Shaping in the <a href="https://github.com/mriscoc/Special_Configurations">Special Configuration repository</a></li>
<li>TMC Trinamic driver current editor menu when it is supported (not for standalone)</li>
<li>Menu item for enable/disable Adaptive Step Smoothing when it is supported</li>
</ul>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/New-beta.gif" alt="latest release" style="max-width: 100%;"></a></p>
<h3>Manual mesh</h3>
<ul>
<li>Assisted manual bed tramming</li>
<li>Assisted manual mesh leveling menu</li>
<li>Selectable mesh points from 2x2 to 9x9</li>
<li>Mesh viewer</li>
<li>Persistent Z-offset</li>
<li>Move Z to 0 and disable motors option</li>
<li>Mesh editor for fine tuning</li>
<li>Allows to set the Z height after Z home</li>
</ul>
<h3>CR/3D/BLTouch</h3>
<ul>
<li>Safe Probe Z-Homing</li>
<li>Bed auto level</li>
<li>High speed probe</li>
<li>Retry bed level on error</li>
<li>Mesh viewer</li>
<li>Assisted tramming</li>
<li>Selectable mesh points from 2x2 to 9x9</li>
<li>Allows the user to cancel an auto leveling process</li>
<li>Increase Max Probe Offset and Probing Margin to 60 mm</li>
<li>M48 Probe Test to Probe Settings menu</li>
<li>Probe Stow/Deploy in Probe Settings menu</li>
<li>Option to disable HS mode for better compatibility with CRTouch</li>
<li>Option to change the Z Probe feed rate</li>
<li>Configurable Bed auto leveling temperature</li>
<li>Mesh editor for fine tuning</li>
<li>Automatic maximize leveling area</li>
<li>Automatic center leveling area</li>
<li>Editable multiple probing</li>
<li>Leveling mesh creation progress view</li>
</ul>
<p><a href="https://youtu.be/qzYJC2AHbW8" rel="nofollow"><img src="https://camo.githubusercontent.com/b098fc5444fb69017f1ad119056761046cd78b6affc96c70ad3d42eed62b8d22/68747470733a2f2f696d672e796f75747562652e636f6d2f76692f717a594a433241486257382f6d617872657364656661756c742e6a7067" width="640" height="400" data-canonical-src="https://img.youtube.com/vi/qzYJC2AHbW8/maxresdefault.jpg" style="max-width: 100%;"></a></p>
<h3>G-Codes enhanced support</h3>
<ul>
<li>Filament Load Unload G-codes (M701/M702)</li>
<li>Support for M600 filament change</li>
<li>Support for G-code M117 messages</li>
<li>Enable M575 change baud rate by G-code</li>
<li>Extended M75 with filename support, use M75 {{ event.name }} in g-code script</li>
<li>Enable ARC and 'P' parameter to specify complete circles (G2/G3)</li>
<li>G35 support</li>
<li>M155 Geometry report</li>
<li>Native support of marlin brightness and M256 g-code</li>
</ul>
<h3>Support for special nonstandard custom C G-Codes</h3>
<ul>
<li>C10 marks a G-code file as a <a href="https://github.com/mriscoc/Ender3V2S1/wiki/Configuration-files">configuration file</a> to avoid confirm to print and print done dialogs.</li>
<li>Implemented C11 En Rn Gn Bn gcode for colorize UI elements</li>
<li>C108: Cancels screens waiting for user simple confirmation</li>
<li>C29 F### B### L### R### N# T#:  Mesh insets, amount of grid points and bed temperature of the mesh leveling</li>
<li>C100 X### Y###: to sets minimum limits</li>
<li>C101 X### Y### z###: sets maximum limits</li>
<li>C102 X### Y###: sets bed size</li>
<li>C104 U1 T###: unlocks the hotend maximum temperature to ###°C (CAUTION)</li>
<li>C115: Shows ProUI details</li>
<li>C125 X### Y### z###: sets the park position</li>
<li>C412 M#: sets run-out sensor active state (M0:LOW, M1:HIGH, M2:MOTION)</li>
<li>C510: locks/unlocks the screen (C510 U1 to unlock)</li>
<li>C562 E#: inverts the Extruder (E1 to invert)</li>
<li>C810: sets up the toolbar shortcuts</li>
<li>C851 S#### [Z###] Mn: sets probe Z feed rate (S) and set Multiple probing (Mn&gt;1) or disables it (M0), in manual mesh<br>
version, Z parameter can be used to set a manual Z-offset.</li>
</ul>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/themes/Select_Colors.jpg" width="270" height="480" style="max-width: 100%;"></a></p> 
<h3>Advanced settings menu</h3>
<ul>
<li>Advanced mesh leveling editing features</li>
<li>Probe offsets menu (BLTouch version)</li>
<li>Customizable park-head position</li>
<li>Customizable bed size and z heigh up to 999 x 999 x 999</li>
<li>Launch PID for nozzle and bed with graphical feedback</li>
<li>Filament run-out sensor with active state setup (LOW/HIGH)</li>
<li>Filament load and unload lengths menu items in run-out menu</li>
<li>Power-loss recovery enable/disable option</li>
<li>LCD Brightness control</li>
<li>Select Color Sub Menu</li>
<li>Beep/Sound enable/disable option</li>
<li>Selectable mesh point (BLTouch version)</li>
<li>Media Update (auto-mount) for memory card extensions support</li>
<li>Lock screen</li>
<li>End-stop diagnostics</li>
</ul>
<h3>Special Octoprint / Host print support</h3>
<ul>
<li>High speed (250000 baud) serial communication</li>
<li>In screen control of host printing (M73, M75-M77)</li>
<li>Display messages on status line (M117)</li>
<li>Color change of UI elements for visual status report (C11)</li>
<li>Binary file transfer for remote firmware upgrade</li>
<li>List binary (.bin) files (M20) for flash firmware support with BFT</li>
<li>Arc Welder Octoprint plugin support</li>
<li>EEPROM Editor Octoprint plugin support</li>
<li>Host action commands for filament runout</li>
<li>Emergency Parser active</li>
<li>Advanced OK</li>
</ul>
<p><strong>Octoprint bed visualizer support</strong><br>
<a target="_blank" rel="noopener noreferrer nofollow" href="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png"><img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/Bed-visualizer.png" width="350" height="225" style="max-width: 100%;"></a></p>
<h3>Display enhancements</h3>
<ul>
<li>Extended DWIN library</li>
<li>Enhanced status messages</li>
<li>Improved status bar with temperature, flow, fan, z-offset and xyz positions</li>
<li>MPC/PID auto tune progress on display with plot</li>
<li>Leveling progress on display</li>
<li>Boot screen for M997</li>
<li>Transparent icons for better color theme adaptability</li>
<li>New print g-code preview</li>
<li>New print done screen</li>
</ul>
<p><strong>A lot of additions and fixes from Bugfix development branch</strong></p>
<h2>More info on the wiki pages</h2>
<ul>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/How-to-install-the-firmware"><strong>How to install the firmware</strong></a></p>
</li>
<li>
<p><a href="https://github.com/mriscoc/Ender3V2S1/wiki/Octoprint"><strong>Octoprint settings</strong></a></p>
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
</ul>

<h2>Precompiled firmware</h2>
