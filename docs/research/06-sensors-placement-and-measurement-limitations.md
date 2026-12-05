# Sensors, placement and measurement limitations

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Three ultrasonic channels

The latest source assigns left ultrasonic to port 1, front to port 2, and right to port 3. Left and right sensor centers are around 7 cm high, about 1 cm behind the front axle, facing horizontally outward in perpendicular directions. The front sensor center is about 6.7 cm high and 4.2 cm ahead of the front axle; its front face protrudes about 1.5 cm beyond the structure.

## Quad RGB near the floor

The Quad RGB line sensor is about 7.8 cm long and 2.1 cm wide, centered on the robot, with its nearest underside around 1 mm above the floor and its position about 7.2 cm behind the front axle. Low placement helps detect markings but reduces ground clearance and creates a mechanical interference constraint for very large steering commands.

## Ultrasonic failure modes

Specular reflection, angles of incidence, edge effects, multiple returns, electrical timing, and abrupt outlying values may cause false wall distances. The team observed that inaccurate ultrasonic readings could trigger premature turns or gradual wall drift. Sensor placement and orientation experiments in V3 were an attempt to improve this geometry before V4 returned the side modules to perpendicular mounts.

## Two opposed camera fields of view

V4 uses two Smart Cameras at matching height and approximately 45° downward inclination, physically facing opposite left and right directions. Their opposite directions make them useful for different track orientations. The source’s band() function selects camera 1 and right-side detection when dir = -1, otherwise camera 2 and left-side detection. The team reports successful camera recognition and at least one individual reverse-and-turn avoidance sequence, but the supplied V6 lacks a reachable `band()` startup path. These are separate evidence classes: physical team demonstrations and currently auditable script behavior.

## Color semantics are not fully encoded

The team describes red avoidance when clockwise and green avoidance when counterclockwise. However, the actual source calls detect_sign_location(2, ...) with the same target identifier and contains no explicit red-vs-green conditional. It is not possible to assert independent color-dependent path selection from this source alone. The team reports that both cameras have independently recognized trained red and green WRO pillars. The code nevertheless does not expose a documented direction-specific red/green identifier map: verifying how sign identifier 2 is configured remains necessary.

## Sensor values and units

The code compares ultrasonic readings with constants such as 120 and 50. Do not silently convert these into centimeters without verifying the Makeblock API. Some team descriptions used centimeters for wall-distance targets, but source-code units remain those of mbuild.ultrasonic2.get() until checked on device.
