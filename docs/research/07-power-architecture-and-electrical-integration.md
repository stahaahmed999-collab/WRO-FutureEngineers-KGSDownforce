# Power architecture and electrical integration

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Three battery sources

The completed V4 has the main mBot2 battery rated 3.7 V × 2,500 mAh (approximately 9.25 Wh nominal) and two separate camera batteries each rated 3.7 V × 950 mAh (approximately 3.515 Wh nominal each). The two camera supplies are not described as sharing a single common camera battery. Total stored nominal energy across independent supplies is 9.25 + 3.515 + 3.515 = 16.28 Wh.

## Energy cannot be pooled across separate circuits

Summing nominal energy is useful for inventory, but does not mean any one camera can access 16.28 Wh or that the robot has one big shared battery. Each camera’s 950 mAh module is a separate power domain; the main power pack supports controller, sensors and actuation. A failure or discharge on a camera module can alter perception without necessarily stopping the main drivetrain.

## Regulator and output limitations

The camera power modules are specified by the team as 5 V regulated, with around 1.5 A normal and 2 A peak output. These are module ratings, not measured camera current draw. The team reports approximately one hour of operating time from the main battery. Exact camera runtime remains unknown: 5 V × 1.5 A is a supply capability, not measured Smart Camera consumption; it must not be used as if it were the camera load.

## Electrical checks

The wiring checklist begins with power off, checking polarity and seating of connectors, verifying ports 1–3 for ultrasonic hardware, confirming the independent camera modules, powering one subassembly at a time, and checking that cables cannot strike the gear pair, rotating axle, tires or servo. It is safer to secure cables before running motorized tests; recorded photos may not expose all hidden cable routing.

## System boundary and operating conditions

The main controller’s mounting angle affects IMU readings, not just packaging. Camera batteries and controller battery add weight high on the mast, whereas the stabilizer and under-motor coins add weight toward the rear. Treat total mass and center-of-mass changes as an integrated trade-off: more sensors and power extend capabilities, but increase energy load and can affect tipping resistance.
