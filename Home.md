# Welcome to the MRiscoCProUI wiki!

## This is the best firmware for Voxelab Aquila and Ender-3 V2/S1 <br><sub><sup> (or any other similar 3D printer)</sup></sub>

This firmware is based on [Marlin](https://github.com/MarlinFirmware/Marlin) and has been optimized and enhancemented for the Voxelab Aquila and Creality Ender-3 V2/S1 (w/ color LCD + encoder knob).   
This is a **universal firmware** that can be used in both RET6 and RCT6 STM32FX chips that have 256k or 512k Flash memory, as well as other chip types [listed here](#requirements).  
The wiki pages are a supplement to already existing guides.  
Firmware versions for Aquila C2 / Ender-3 (original) having the [monochrome 128x64 LCD's](https://github.com/classicrocker883/MRiscoCProUI/assets/18502096/f48ffc6b-2f51-42b7-9e79-7a541ac17877) are also available.

## Main topics
 - [How to install the firmware](https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-install-the-firmware)
 - [Getting started](https://github.com/classicrocker883/MRiscoCProUI/wiki/Calibration-Guides)
 - [Saving preferences in Configuration Files](https://github.com/classicrocker883/MRiscoCProUI/wiki/Configuration-files)
 - [Installing a BL/3D/CRTouch](https://github.com/classicrocker883/MRiscoCProUI/wiki/3D-BLTouch)
 - [Connecting to a host like Octoprint/Pronterface](https://github.com/classicrocker883/MRiscoCProUI/wiki/Octoprint)
 - [Third party videos](https://github.com/classicrocker883/MRiscoCProUI/wiki/Third-party-videos-and-articles-about-of-Professional-Firmware)

<img align="left" src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main.jpg" width="270" height="480" />
<img src="https://github.com/classicrocker883/MRiscoCProUI/assets/18502096/30ed1822-e5d5-4be5-9283-636390933178" width="270" height="480" />
<img src="https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/screenshots/main-iconset.jpg" width="270" height="480" />


## Requirements
In order to use this firmware, your printer must meet the following requirements:
- A compatible control board:  
(Each board has a specific chip.)  
Voxelab [`GD32`, `N32`, `HC32`, `STM32`]  
Creality [`4.2.2`, `4.2.3`, `4.2.5`, `4.2.7`, `GD32F303`, `V24S1_301`, `V24S1-301F4`, `CR4NTXXC10`]  
BTT SKR Mini E3 [`V1.1`, `V1.2`, `V2.0`, `V3`, `V3.0.1`]
- A DWIN, DACAI, TJC or SYNWIT color display with encoder knob. Touch or legacy monochrome screens are not supported for ProUI features. However 12864 LCD displays can be used.

*You can modify your printer to meet these requirements, or ask for any specific options you would like to be made*.

## Versions
- **Default**(No Probe): this is without any mesh or auto bed level. If you have near to stock then use this version.
- **MM**(Manual Mesh): use this version if you do not have an bed probe for mesh bed leveling.
- **BLT**(BL-Touch): also known as Bilinear Bed Leveling. Use this version if you installed a CR/3D/BLTouch level sensor.
- **UBL**(United Bed Leveling): use this version if you have a bed probe, and want the most out of mesh leveling. This includes multiple slots, tilt mesh, and other options not available in other versions.

You can download the __latest binaries__ from the assets at the bottom of
the __[release page](https://github.com/classicrocker883/MRiscoCProUI/releases/latest)__ or use the __[firmware-selector](https://classicrocker883.github.io/firmware-selector)__.

>[!NOTE]
Due to lack of program memory space in some chips, especially for Voxelab Aquila having 256K memory, not all the features are available for the
precompiled binaries of all the versions.

### UBL versions
Binaries with *_UBL* in their filename have support for [Marlin Unified Bed Leveling](https://marlinfw.org/docs/features/unified_bed_leveling.html), this system is similar to the bilinear leveling but with a few extra features to provide users with more control. There are multiple guides on the web about UBL, we recommend reading about it before using this new leveling system.

* https://marlinfw.org/docs/features/unified_bed_leveling.html
* https://all3dp.com/2/marlin-ubl-unified-bed-levelin-simply-explained/
* https://www.3dmakerengineering.com/blogs/3d-printing/unified-bed-leveling-marlin
* https://hackaday.com/2022/01/14/3d-printering-getting-started-with-universal-bed-leveling/

### Special versions
There are several special configurations offered:

- [Linear Advance](Linear-Advance)
- [Input Shaping (-IS)](Input-Shaping)
- [Model Predictive Temperature Control (-MPC)](Model-Predictive-Temperature-Control)

#### Linear Advance 
[LA](https://marlinfw.org/docs/features/lin_advance.html) tunes the flow and retraction to better dimensional accuracy.  
This is already enabled in all configurations.

#### Input Shaping
[IS](https://marlinfw.org/docs/features/input_shaping.html) introduces an anti-vibration signal to cancel out vibrations in the frame. It improves quality when printing at higher speeds.  
(_Requires specific calibrations!_)

#### Model Predictive Control
[MPC](https://marlinfw.org/docs/features/model_predictive_control.html) has proven to be a better algorithm for keeping the nozzle temperature stable, and is also very useful for high power heaters.  
Otherwise, [PID](https://all3dp.com/2/3d-printer-pid-tuning/) heating works as expected and is fine to use.

### Compiling your firmware flavor
Custom firmware can be built using the source code repository with Microsoft VS Code and PlatformIO.  
Codespaces are offered through Github using a webpage - without needing to download anything to compile.

If there is any binary file you wish made available please choose either [Report a Bug or Feature Request](https://github.com/classicrocker883/MRiscoCProUI/issues/new/choose).  
If you would like any features not covered, [please make a request](https://github.com/classicrocker883/MRiscoCProUI/issues/new?assignees=&labels=Feature+Request&projects=&template=feature_request.yml&title=%5BFR%5D+).
