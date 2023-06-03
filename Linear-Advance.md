<h3>Background</h3>
<p>This special feature is <strong>experimental</strong> for the stepper's drivers in standalone mode (Creality 4.2.2, 4.2.7, F1, F4) and is here for your test. It is possible to enable it by editing the configuration file, of course, Linear Advance can be used normally in boards where it used to not work before. LA may have Classic Jerk and S-Curve Acceleration disabled and Junction Deviation enabled.</p>
<h2><a href="https://marlinfw.org/docs/features/lin_advance.html" rel="nofollow">Marlin Linear Advance Documentation</a></h2>
<p>Under default conditions, extruder axis movement is treated in the same way as the XYZ linear axes. The extruder motor moves in linear proportion to all the other motors, maintaining exactly the same acceleration profile and start/stop points. But an extruder is not a linear system, so this approach leads, most obviously, to extra material being extruded at the end of each linear movement.</p>
<p>Take the common test-cube as an example. Even with the best tuning the corners are usually not sharp, but bleed out. The top solid infill displays roughness where the print direction changes on perimeters. These problems are minor or even imperceptible at low printing speeds, but they become more noticeable and problematic as print speeds increase.</p>
<p>Tuning the flow can help, but this may lead to under-extrusion when starting new lines. Some slicers include an option to end extrusion early in each move, but this adds more complexity to the G-code and has to be retuned for different temperatures and materials.</p>
<p>Since the root cause is pressure, LIN_ADVANCE de-couples extrusion from the other axes to produce the correct pressure inside the nozzle, adapting to the printing speed. Once Linear Advance is properly tuned, bleeding edges and rough solid infill should be nearly eliminated.</p>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://user-images.githubusercontent.com/2745567/185054698-ce72b18b-66dd-4534-8e3a-e9c6684071f6.png"><img src="https://user-images.githubusercontent.com/2745567/185054698-ce72b18b-66dd-4534-8e3a-e9c6684071f6.png" alt="LA Test" style="max-width: 100%;"></a><br>
From <a href="https://help.prusa3d.com/article/linear-advance_2252" rel="nofollow">Prusa site</a>. Calibration G-code printed with PLA at 215 °C. Most consistent line achieved with K-value 0.05 (green square).</p>
<h3>Advantages</h3>
<ul>
<li>Better dimensional precision due to reduced bleeding edges.</li>
<li>Higher printing speeds are possible without any loss of print quality - as long as your extruder can handle the needed speed changes.</li>
<li>Visible and tangible print quality is increased even at lower printing speeds.</li>
<li>No need for high acceleration and jerk values to get sharp edges.</li>
</ul>
<h3>Important</h3>
<ul>
<li>Some slicers have options to control the nozzle pressure. Common names are: Pressure advance, Coast at end, extra restart length after retract. Disable these options as they will interfere with Linear Advance.</li>
<li>Also disable options like wipe while retract or combing. There should be almost no ooze, once the proper K-Factor is found.</li>
<li>Recheck retraction distance, once Linear Advance is calibrated and working well. It may even be as low as 0, since pressure control reduces the material pressure at the end of a line to nearly zero.</li>
<li>Don't forget to do the <a href="https://marlinfw.org/docs/features/lin_advance.html#calibration" rel="nofollow"><strong>Calibration</strong></a></li>
</ul>
<h3>Evaluating the Calibration Pattern</h3>
<p>The transition between Slow Printing Speed phases and Fast Printing Speed phases are the points of interest to determine the best matching K-Factor. Following illustration shows a magnified view of a line where the K-Factor is too low:</p>
<p><a target="_blank" rel="noopener noreferrer nofollow" href="https://camo.githubusercontent.com/c0753b2bddde1a716dd2350899319f5dc3a30bdd75a68c65637b59db04dabd79/68747470733a2f2f6d61726c696e66772e6f72672f6173736574732f696d616765732f66656174757265732f6c696e5f616476616e63652f6b2d666163746f725f6c6f772e706e67"><img src="https://camo.githubusercontent.com/c0753b2bddde1a716dd2350899319f5dc3a30bdd75a68c65637b59db04dabd79/68747470733a2f2f6d61726c696e66772e6f72672f6173736574732f696d616765732f66656174757265732f6c696e5f616476616e63652f6b2d666163746f725f6c6f772e706e67" alt="LA" data-canonical-src="https://marlinfw.org/assets/images/features/lin_advance/k-factor_low.png" style="max-width: 100%;"></a></p>
<h2>Donations</h2>