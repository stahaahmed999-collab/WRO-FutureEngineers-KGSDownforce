# December verification: batteries, sensors and camera validation

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Power-system commissioning and real-world runtime

The team reports that the mBot2 primary rechargeable battery is integrated with the control shield and recharged using USB Type-C. Its observed running time is roughly one hour, an approximate recollection rather than a fully timed constant-load endurance test. They report no recurrent unexpected resets, servo jitter, camera disconnections or drive brownouts during typical use. The 2,500 mAh battery is the main drive, steering, controller and ultrasonic power source; the two 950 mAh modules independently supply the two Smart Cameras.

## Why module ratings do not specify camera battery runtime

Each camera power module is described as 3.7 V and 950 mAh, representing 3.515 Wh nominal stored energy. Its 5 V, 1.5 A output rating means a maximum nominal continuous delivery capability near 7.5 W; it does not mean the camera constantly consumes 7.5 W. If it actually delivered 7.5 W, an ideal 100 percent efficient conversion would consume the stored energy in 3.515/7.5 = 0.469 h, about 28.1 minutes. At illustrative 85 percent conversion efficiency, this would be about 23.9 minutes. At smaller real currents the runtime could be substantially longer. No camera operating current has been measured and no camera runtime is asserted.

## Ultrasonic physical network

The three ultrasonic sensors are daisy-chained by Makeblock I2C-style interconnect cables, rather than each device having its own direct cable to the CyberPi controller. Only the upstream end of the chain attaches to the controller side. The team reports that the final sensors give consistent distance readings, after replacing earlier modules responsible for incorrect readings. The exact cable lengths, physical order within the chain and electrical bus address map remain unrecorded; source logical IDs left=1, front=2 and right=3 are documented separately.

## Sensor calibration claims and limits

The team did not conduct an ultrasonic-versus-ruler error study. Thus the correct statement is that sensor output seemed consistent in practical navigation and earlier defective sensors were replaced, not a quantified measurement accuracy claim. The Quad RGB identification of blue lines as a dark/black state was explained by the team as an mBlock configuration rather than a separate calibrated optical spectroscopy measurement. The code uses get_line_sta on module 1 and a 5 s cooldown.

## Two-camera orientation trials

Both Smart Cameras are installed at the same height, facing opposite lateral directions and tilted approximately 45 degrees downward. The team reports trying alternative mounting angles and selecting 45 degrees for the best usable field of view. Exact alternative angles and numeric detection coverage were not retained. Both cameras were separately trained to recognize red and green on real WRO pillars. A functional visual detection test is stronger than a hypothetical drawing, but not equivalent to a recorded detection-accuracy percentage.

## Safe test protocol for power and perception

Future validators should measure current draw with an appropriate inline instrument and log battery voltage, runtime, camera power module state, steering activity and motor command profile. For ultrasonics, compare displayed readings with ruler measurements at defined distances. For cameras, record detection fraction at controlled distance, angle, color and lighting conditions. Do not substitute the 5 V 1.5 A module rating for current measured at the cameras.
