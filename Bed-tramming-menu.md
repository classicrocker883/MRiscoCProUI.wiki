Bed tramming menu, allows to level the corners to get nozzle (X) and bed (Y) have parallels movements to each other.  

![](https://raw.githubusercontent.com/mriscoc/Marlin_Ender3v2/Ender3v2-Released/screenshots/Manual-leveling.jpg)  

In the Manual mesh version, the nozzle moves over each corner position and then goes down to Z=0, you can use a piece of paper to adjust the knobs.

In the BLTouch version the corners leveling is semi-assisted, the printer does a Z-home and moves the BLTouch over the leveling point then does a metering taking the distance between the corner and Z=0, the result of this relative height is showed in the status line. You can adjust the leveling knobs until the values are similar in the four corners, **they don't need to be zero** because when the bed is warped (most of them are concave/convex, see Fig 1), the corners are always higher/lower than the center Z=0, which is taken as reference. A slight difference between the corner heights of about 0,05 mm is enough. If you try to get zero in the corners, the next time Z is homed you will see again non zero values because of the relative heights of the corners are maintained.

Fig 1. Warped bed as seen with the Octoprint plugin Bed visualizer.  
<img src="https://raw.githubusercontent.com/mriscoc/Marlin_Ender3v2/Ender3v2-Released/screenshots/Bed-visualizer.png" width="300" />

## Tramming Wizard:
If your printer has a CR/3D/BLTouch the **Bed Tramming Wizard** will be enabled, it can help you with the tramming procedure. The relative heights of all corners are compared with the average and the wizard will suggest to you what corner must be raised/lowered. The hardcoded tolerance for the difference between the highest corner and the lowest corner is 0.05 mm. If you run a bed tramming again and Z is homing you could get different values, that is not a bug because the bed tramming wizard uses the average values. Please don't confuse the bed tramming wizard values with mesh leveling values, they are different systems with different ways of calculating data.  

<img align="left" src="https://user-images.githubusercontent.com/2745567/182062178-ff1902b5-5f6e-4aa1-ba43-d4dd3b8d98e4.jpg">

![279850689_3081613732168674_622025523347939854_n](https://user-images.githubusercontent.com/2745567/182062198-37848324-42c6-4375-a66a-ce0f5cea6f5f.jpg)

#### <span><b>Note ➀</b></span>:
If your BLTouch doesn't go to some points, you have unreachable points because your mesh insets, probe/home offsets and/or physical dimensions.
For example, the X probing points are reachable positions if:

> `Probe X position` >  **MAX**( X MIN position (0) + Probe X Offset (-42), Mesh MIN X (10) )  
> `Probe X position` <  **MIN**( X MAX position (230) + Probe X Offset (-42), Mesh Max X (210) )  

Numbers in () are only examples of the default printer physical settings.

If you continue to have a problematic test, disable the HS mode or decrease the probe Z-feed rate, and review your BLTouch wire connections. Be sure to unplug the unused manual Z-end stop limit switch if you haven't done so already.
If nothing helps, then your BLTouch could be incompatible with this firmware or with the standard connectivity. Some users have success re-routing the sensor wires to the Z-end stop limit switch connector while recompiling the firmware for that connection in the source code.

#### <span><b>Note ➁</b></span>:
It is not necessary that the probe or nozzle goes exactly over the knob screws, that only has sense during the Assisted Tramming (G35), in more accuracy printers, where the screw thread type is known and you have the possibility to follow the indications for turn the leveling screws in degrees and minutes.
