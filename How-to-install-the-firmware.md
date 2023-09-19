## First steps
1. Check if your printer meets the firmware requirements here: https://github.com/classicrocker883/MRiscoCProUI/wiki#requirements
2. Choose the correct firmware version according to: https://github.com/classicrocker883/MRiscoCProUI/wiki#versions
3. Download the latest binary at the bottom of the **[release page](https://github.com/classicrocker883/MRiscoCProUI/releases/latest)**.
4. Shorter the firmware filename to something unique as: fw20221226.bin use a different filename each time.  

Consult a guide to update the firmware of your board, some have specific requirements, the SKR Mini for example,
requires the firmware name to be changed to "firmware.bin".

## Manual installation for Aquila or Ender-3V2/S1 with STM32F1 SoC  

1. Format a 8GB or less Micro SD card to FAT32 with a 4k/4096 sector allocation size
2. Copy the .bin file to a folder "firmware" (Aquila), or root of the drive (Creality Boards/Ender-3)
3. Ensure that the name of the file was not previously used to update the printer.
   If so, it may be necessary to rename the file. A single character change will do.
4. Turn off the printer, disconnect any USB cable and insert the SD card.
5. Turn on the printer, the upgrade firmware process will start automatically.
6. The display will be blank until the upgrade is finished (about 15 seconds).
7. If you are upgrading from the original firmware or other fork, please restore
   defaults.
8. Make the MPC/PID adjust and put the other [calibration parameters](https://github.com/classicrocker883/MRiscoCProUI/wiki/Calibration-Guides)

## Manual installation for Ender-3 S1 with the STM32F4 SoC
If the printer ignores the .bin file at the root of the SD card then try the same as for the F1 version but:  
1. ... 
2. Copy the .bin file to a folder named STM32F4_UPDATE at the root of the card  
3. ...
> Note: Some F4s have problems with the CR-Touch, currently the only solution is using the CR-Touch to create a mesh as reference and edit it manually.

## Manual installation for Ender-3 V2/S1 with the BTT SRK Mini E3 V3
Caution, the BTT SKR Mini E3 V3 board needs a [screen adapter](https://oshwlab.com/mackj12345/skr-mini-to-ender-3-v2-dwin-dispaly-adapter).  
To flash the firmware to this board you need to rename the firmware file to `firmware.bin` 

## Troubleshooting
Sometimes old configuration values stored in the EEPROM can produce unexpected
behaviors, if you have troubles go to the control menu and select `restore defaults`
and `store settings`. Also, some users reported that flashing the firmware again
or flashing an Official firmware version and then the updated firmware will
solve some issues, remember to change the name of the bin file between attempts.  

Try renaming the firmware file to a shorter filename.  

If your display remains blank or the printer doesn't boot try with another SD card with
a size equal to or less than 16GB, format FAT32 and 4096/4K allocation unit
and put in a **renamed** .bin file. Updating the display firmware is **not mandatory**
for this release.  

If you did change the DWIN_SET before and got a display as this:  
  
![Incompatible DWIN_SET](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/2023-September/display%20assets/Incompatible_DWIN_SET.jpg)

Then you need to update to a **compatible** display firmware and DWIN_SET assets. You will find the instructions to download and install the `display assets` from here: https://github.com/classicrocker883/MRiscoCProUI/tree/2023-September/display%20assets

## Remote install  
(You must have `BINARY_FILE_TRANSFER` enabled, disabled by default)  
If you have Octoprint, install the plugin [Firmware Updater](https://plugins.octoprint.org/plugins/firmwareupdater/), with this plugin you be able to transfer and flash the firmware automatically. Check the [requisites](https://github.com/OctoPrint/OctoPrint-FirmwareUpdater/blob/master/doc/marlinbft.md) of the plugin.  
  
![](https://raw.githubusercontent.com/mriscoc/Ender3V2S1/screenshots/octoprint-firmware-update.jpg)

[![Watch the video](https://img.youtube.com/vi/Zv4aY6ALNLk/0.jpg)](https://youtu.be/Zv4aY6ALNLk)


<https://youtu.be/Zv4aY6ALNLk>
