# Assembly sequence and reproduction verification

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Build evidence and uncertainty

The 11-page PDF guide uses team photographs and a plausible Makeblock assembly sequence. Its exact M4 screw lengths, concealed hole positions and bracket choices are proposed when not visible. The team confirmed predominantly M4 screws, nuts and locknuts; the two front wheels couple directly to the servo; the axle is retained by stoppers; and the rear stabilizer uses overlapping brackets with two screws.

## Recommended mechanical assembly order

Begin with the central Makeblock frame members and front/rear attachment points. Fit the central steering servo and couple the rigid two-wheel front assembly to its horn. Install the rear axle through its frame supports, secure the stoppers, and connect both rear wheels. Mount the 180 encoder motor above the rear axle and align the large 66-tooth driver with the small 30-tooth axle gear. Fit the rear stabilizer’s overlapping bracket mount and bolt the U-joint ballast below the motor.

## Sensor and controller placement order

Mount the left and right ultrasonic sensors symmetrically at their measured heights and position relative to the front axle; mount the front ultrasonic forward; position the Quad RGB just above the floor without contact during turns; mount the controller at the measured 30° physical tilt; finally install the twin Smart Cameras on their Makeblock mast facing opposite directions at 45° downward.

## Battery, cable and movement checks

Install the primary battery and the separate camera power modules, then route wiring away from moving gears, wheels and the steering sweep. With power off, verify manual steering can reach the selected ±30° without touching the Quad RGB housing; verify full rear wheel rotation and solid gear engagement; check screw tightness, sensor visibility and battery security. Power systems individually, display ultrasonic readings, then test turning at a low controller setting.

## What a third-party builder needs to verify

Before independent reconstruction, the builder should compare their measured overall envelope and wheelbase with the supplied figures, check camera orientations, check the 66T/30T ratio, confirm servo neutral, note any alternate bracket fit, and test all three battery systems. This documents reproducibility without pretending the precise original concealed screw-hole map has been fully recovered.
