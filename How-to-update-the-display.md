## Do I need to update my LCD configuration?
For Ender-3 V2/S1, or if you have used Alex's firmware for Aquila, and used a *DWIN_SET* to update your display, you **may NOT need to update the display to use this firmware**. However, since the **2023-September** release, the *DWIN_SET* has been updated and includes extra ICON's. So, it is recommended to reflash the LCD display.

Some features, such as G-code preview, need updated firmware to work on some DACAI and TJC displays. Custom icon assets such as Giadej icon set are only supported by DWIN and DACAI displays.

You may need to update to a compatible display firmware / DWIN_SET. You will find the instructions to download and install the display assets from here: https://github.com/classicrocker883/MRiscoCProUI/tree/HEAD/display%20assets

---
## How to install
1. Get an Micro SD card of 8GB or less.
1. Format the SD card to FAT32 and with a 4096/4KB sector allocation size
1. Copy the `DWIN_SET`(DWIN), `private`(DACAI) or `TJC_SET` (TJC) folder in the Root of SD  <sup>
<br>(For Voxelab Aquila, you may choose one of several sets, just rename it to `DWIN_SET`)</sup> 
1. Turn off your printer
1. Disconnect and disassemble the screen unit
1. Install the SD card into the slot of the screen unit
1. Reconnect the screen to the printer
1. Turn on the printer and wait for the display to change color from blue to
  red/orange
1. Turn off the printer, remove the SD card, and reassemble the screen unit  
  
If you weren't able to update the display, verify the format of the SD Card
(FAT32 and allocation unit of 4096 bytes) and the CRC of the files.
  
<img src="https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/display%20assets/DWIN_SET-folder.jpg" height="350" />  
<br>
  
---

## [For Stock display firmware](https://github.com/classicrocker883/MRiscoCProUI/tree/HEAD/display%20assets/stock)  

<a href=https://github.com/classicrocker883/MRiscoCProUI/tree/HEAD/display%20assets/stock><img src="https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/display%20assets/Creality%20Display%20Firmware/preview1.jpg" height="400" /></a>  
  
<br>
  
---

## [For Giadej compilation](https://github.com/classicrocker883/MRiscoCProUI/tree/HEAD/display%20assets/Giadej%20compilation)

<a href=https://github.com/classicrocker883/MRiscoCProUI/tree/HEAD/display%20assets/Giadej%20compilation><img src="https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/display%20assets/Giadej%20compilation/preview1.jpg"  height="400" /></a>  
  
<br>
  
---

**DWIN display**
The original display unit, it supports all firmware functions.  
[![Ender3v2-DWIN](https://user-images.githubusercontent.com/2745567/156829365-a58a3afc-77e3-40b9-9e16-5edfe3073de8.jpg)](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/display%20assets/displays/DWIN.jpg)

**DACAI display**
Some versions need [updated firmware to enable G-code preview](https://github.com/classicrocker883/MRiscoCProUI/blob/HEAD/display%20assets/dacai_update.zip?raw=true).  
[![Ender3S1-DACAI](https://user-images.githubusercontent.com/2745567/156829472-2c38a4ab-bdde-4c21-b78f-a30692c96500.jpg)](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/display%20assets/displays/DACAI.jpg)
  
**SYNWIT (VIEWE) display** 
Initially unsupported due to incompatibilities with QR-codes (removed in latest firmware version) some users [report problems](https://github.com/mriscoc/Ender3V2S1/issues/323) with this screen, but now seems that it is working without issues.  
[![VIEWE](https://user-images.githubusercontent.com/2745567/163235004-1d3f1ed4-e149-4ca8-ae60-438df5f0b70a.png)](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/display%20assets/displays/SYNWIT1.jpg)
[![SYNWIT2R](https://user-images.githubusercontent.com/2745567/209407402-25053f01-6a5d-4c76-90c8-da5aec43100c.png)](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/Ender3V2S1-Released/display%20assets/displays/SYNWIT2.jpg)

**TJC display**
Currently this display needs a [special compile](https://github.com/mriscoc/Special_Configurations/releases/tag/tjc) to show leveling numeric data in the mesh viewer and some displays need [updated firmware to enable G-code preview](https://github.com/classicrocker883/MRiscoCProUI/blob/HEAD/display%20assets/tjc_update.zip?raw=true).

[![TJC](https://user-images.githubusercontent.com/2745567/206931166-24185525-e377-472e-9bed-37a39aab24fb.jpg)](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/display%20assets/displays/TJC.jpg)
