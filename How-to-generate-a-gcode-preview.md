Read this FIRST:
---
### You should use `200x200` for thumbnail size!
- Ignore any other value and use **200x200** instead.
- For the TJC display insert **180x180**.
---
This firmware allows to show a preview ([DACAI screens may need a firmware upgrade](https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-generate-a-gcode-preview#dacai-screen-units)) of G-code  
that have a jpeg thumbnail (maximum of 20kbytes) coded in base64 and automatically embedded using a script by the slicer.

>[!WARNING]
>If you send the G-code file to the micro SD card using Octoprint, the thumbnail  
and any other information additional to pure G-code could be stripped.  
>Test if your firmware and screen are capable to show a preview; use this:
>- [Cura G-code test file](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/cura/SimpleCuraTest.gcode)
>- [Orca/Prusa/Super Slicer G-code test file](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/SimpleSlicerTest.gcode)  
(use right-click and select "`save link as...`")

>[!IMPORTANT]
>In order to see the thumbnail preview, 2 requirements must be met:
>1. The slicer must embed the thumbnail data in the G-code file using the provided `.py` script.
>2. The printer firmware must support thumbnail.  
>("G-code Preview" must be enabled in "Advanced Settings" and`HAS_GCODE_PREVIEW` must be enabled in source code).

>[!CAUTION]
>Your G-code file name must have only standard characters, do not use Chinese, Russian or other special characters.

---

CHEP video review of the G-code preview feature: <https://youtu.be/Q-OA9_t9bGc>

[![CHEP video review of the G-code preview](https://img.youtube.com/vi/Q-OA9_t9bGc/sddefault.jpg)](https://youtu.be/Q-OA9_t9bGc)

## Prerequisites 
To be able to generate G-code with thumbnail it is necessary to install **[Python 3](https://www.python.org/downloads/)** and a script/plugin in your slicer.  
For Windows, **Python** can be installed through the Microsoft Store.  
*Remember to update your `PATH`!*  
Orca/Prusa/Super Slicer also requires the Python <a href="#check">`Pillow`</a> library.  
- To install: `pip install Pillow`

The scripts are only tested with the latest stable slicer version.  
There is no guarantee of support for unstable versions (Alpha, Beta, etc.)

First download the **correct** script/plugin:

* [Cura](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/cura/CreateJPEGThumbnail.py)
* [Orca/Prusa/Super Slicer](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/CreateHeaderAndThumbnail.py)

Use right-click and select "`save link as...`".

## Install the script/plugin

### For Orca/Prusa/Super Slicer
- Find which Python version you have and it's directory location.  
<sub>Open **CMD** *Command Prompt* and type</sub>  
<sup>`python --version`</sup> or <sup>`python3 --version`</sup>  
<sup>`where python`</sup> or <sup>`where python3`</sup>

```r
C:\Users\User>python --version
--> Python 3.11.4

C:\Users\User>python3 --version
--> Python 3.10.12
```
```sh
C:\Users\User>where python
--> C:\Program Files\Python311\python.exe
--> C:\Program Files\msys64\mingw64\bin\python.exe
--> C:\Users\User\AppData\Local\Microsoft\WindowsApps\python.exe

C:\Users\User>where python3
--> C:\Program Files\msys64\mingw64\bin\python3.exe
--> C:\Users\User\AppData\Local\Microsoft\WindowsApps\python3.exe
```

- Then take that information and enter it into PrusaSlicer like so:

<img src="https://github.com/classicrocker883/MRiscoCProUI/assets/18502096/1d73e6ba-08ba-4a92-9a05-65174bdb94c9" width="756" height="312">

Save the downloaded script in a **known location**

![Prusa 2](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/prusasettings2.png)

Write the location of your Python installation and script on the slicer.  
**Print settings > Output options > Post-processing scripts**

![Prusa 3](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/prusasettings3.png)

For Orca the location of the **Post-processing-Scripts** box is at `Prepare / Process / Others`, you may need to enable the `Advanced` switch:

![Orca Scripts](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/Orca-PostProcessingScript.png)  

Requires expert mode to be enabled in the upper right corner of the program to see the setting.  
In **Printers > General > Firmware**, write **200x200/JPG** (**180x180** for TJC display) for the G-code thumbnails.
 
For Prusa Slicer v2.4+   
![PrusaSlicer2.4+](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/prusasettings1.png)

For Prusa Slicer v2.5+  
![PrusaSlicer2.5+](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/prusasettings4.png)

For Orca Slicer  
![Orca thumbnails](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/orca-prusa-super|slicer/Orca-PrinterSettings.png)

#### MAC devices
Most MAC come with python2 installed from factory, install and verify that you have python3.  
You might need to open a Mac terminal and type `which python3`. This will output the python3 path, for example:  
`/Library/Frameworks/Python.framework/Versions/3.9/bin/python3`

This path will then need to be copied into the **Post-processing scripts** section of PrusaSlicer, followed by a space, then the path to the python script.  
All in one line, like this:

```sh
/Library/Frameworks/Python.framework/Versions/3.11/bin/python3 /Users/<User>/Desktop/GCodePreview/PrusaSlicer_JPEG_Preview.py;
```
<a href="#check">Also check that you have the Pillow library installed.</a>

### For Cura

Go to the `Help` menu on **Cura** and select `Show Configuration Folder` in Windows you will get an explorer opened in the path inside of your user profile folder: `C:\Users\<User>\AppData\Roaming\cura\...`, Close **Cura** and save the downloaded script in the `scripts` folder:

![Cura 1](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/cura/curacopyscript.jpg)

Open **Cura**, go to menu **Extensions > Post Processing > Modify G-Code** and press `Add a script`, then select the script from the `Post Processing Plugin` **popup**:

![Cura 2](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/cura/curasettings1.png)

Pay attention to the name of the selected script `Create JPEG Thumbnail`.  
You may need to add the value `200` like so:

![Cura 3](https://raw.githubusercontent.com/classicrocker883/MRiscoCProUI/HEAD/slicer%20scripts/cura/curasettings2.png)

## Octoprint
Because the printer does not have the preview data if you print from Octoprint, it is not possible to show in the printer display, if you want to see the generated thumbnail in Octoprint, you must to install the plugin [Slicer Thumbnails](https://plugins.octoprint.org/plugins/prusaslicerthumbnails/)

![Slicer Thumbnails](https://plugins.octoprint.org/assets/img/plugins/prusaslicerthumbnails/screenshot_thumbnail.png)

## Troubleshooting
### Remove cache
Try removing the **pycache** folder from the path where you saved the script.

### Check Python
In Windows, open a **CMD** window to check where Python is installed with
these commands:

```sh
>python -V
Python 3.10.4   <-- Could be other 3.1.X version (V is in uppercase)
```

```sh
>where python
C:\Python\python.exe   <-- It is an example and depends on your Python installation
```

### Check if you have Pillow installed
```sh
>pip list Pillow
Package Version
------- -------
Pillow  9.1.1   <-- Pillow must be on the list!
```

### Check Headers
Open your script file with a text editor and compare with the posted file maybe it is corrupt.  
Check if the extension of the file is `*.py` and not `*.py.txt` (some computers could hide the file extension)

#### Header from the Prusa / Super Slicer script
```python
#!/usr/bin/env python3

# ------------------------------------------------------------------------------
# Orca / Prusa / Super Slicer post-processor script for the Professional Firmware
# URL: https://github.com/mriscoc/Ender3V2S1
# Miguel A. Risco-Castillo
# version: 2.2
# date: 2023/12/10
#
# Contains code from the jpg re-encoder thumbnail post processor script:
# github.com/alexqzd/Marlin/blob/Gcode-preview/Display%20firmware/gcode_thumb_to_jpg.py
# ------------------------------------------------------------------------------
```

#### Header from the Cura script
```python
#------------------------------------------------------------------------------
# Cura JPEG Thumbnail creator post processing script
# MRiscoCProUI firmware
# Miguel A. Risco-Castillo
# ClassicRocker883
# version: 2.2
# date: 2024-05-25
#
# Contains thumbnail code from:
# https://github.com/Ultimaker/Cura/blob/master/plugins/PostProcessingPlugin/scripts/CreateThumbnail.py
#------------------------------------------------------------------------------
```

<h3 id=check>Installing the Pillow Python library</h3>

Some systems come with python2 installed from factory, which does not incorporate pip.
Install *pip* using:
```sh
python3 -m ensurepip --upgrade
```
-OR-
```sh
python3 get-pip.py
```

Pillow library could be missing, to install it use:
```sh
pip install --upgrade Pillow
```

You may also add `python3 -m` as prefix before *pip* to suppress any warnings.

### QR code screen glitches
If you get a screen as the image then you have an incompatible font in your screen unit. You can try to correct
this, flashing your screen unit with a compatible display asset: https://github.com/classicrocker883/MRiscoCProUI/wiki/How-to-update-the-display

![QRGlitches](https://user-images.githubusercontent.com/2745567/163877924-c8e3af32-ba6c-4a72-944a-1c3d15870c98.png)

### DACAI screen units
The current Ender 3S1 and some new Ender 3V2 that have a [DACAI](https://user-images.githubusercontent.com/2745567/156829472-2c38a4ab-bdde-4c21-b78f-a30692c96500.jpg) screens may need a firmware upgrade, download the firmware from [display assets](https://github.com/classicrocker883/MRiscoCProUI/blob/HEAD/display%20assets/dacai_update.zip?raw=true). Put the **firmware.zlib** file in the root of your micro SD card and install it in the screen unit. Versions of DACAI displays known to work with G-Code Preview: v1.1, v1.2, v1.3, v1.4 and v1.5

![No-preview-in-DACAI](https://user-images.githubusercontent.com/2745567/159108705-46486467-bce8-4719-b7b1-27cb594b0e6d.jpg)
