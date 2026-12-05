# Obstacle Challenge: implemented pieces and deadlock

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Requirement and plan

Obstacle navigation adds colored pillars and requires avoiding them without crashing or losing the track boundary. The two opposed cameras face down about 45°, with one camera chosen based on travel direction in the band() code path. The intended reaction is color detection, motor stop, steering center, reverse 14 via straight(-14), a four-part gyro-steered detour, forward 13 via straight(13), and return to wall tracking.

## Function inventory

state_3_band() uses wall-distance bins at 15, 17.5, 20 and 22.5 and monitors detect_sign_location(2, cam_side, cam) or detect_sign_location(2, "bottom", cam). On detection it invokes the stop–reverse–manuever–forward sequence. manuever() uses several nominal 90° yaw goals with straight travel 4 and 15.67 between turns. The code’s geometry is fixed open-loop for portions of the maneuver, making consistent traction particularly important.

## What has been physically observed

The team reports that the robot has turned in response to a recognized green/red object during partial experiments. However, the full obstacle routine has not been demonstrated as reliable, and there is no documented full obstacle completion dataset. Braking slip is the main observed problem: while the robot stops, tires continue to slide, producing small orientation errors that accumulate across the subsequent maneuver.

## Why the software is a deadlock

The current source also contains reachability issues, and the actual startup route does not call band(). Even if a developer manually invoked band(), initial sensor selection can remain oppsensor=0 because band() omits state_1(). The gyro loops have no timeout; camera detection checks a single sign identifier without explicit red/green mapping; and parking is absent. The team identifies braking-induced turning overshoot and limitations of the mBot2 platform as the principal unresolved integration issues. They report about 1 cm sliding after a stop and up to approximately 5 degrees added rotation. More recently, finished turns were reported in the range greater than 93 degrees and less than 110 degrees against a 90-degree command; this supersedes any claim that the obstacle maneuver presently remains within ±1.75 degrees.

## How to unblock the system experimentally

The next defensible test isolates one capability at a time: report raw color detection using camera 1, report the same for camera 2, verify direction assignment and relevant wall sensor, trigger stop while recording physical slide distance, conduct one 90° yaw turn after the vehicle has fully settled, and finally test a single obstacle with generous clearance. Each step should produce a saved trial log with pass/fail criteria before attempting multi-obstacle runs.

## Safety and honesty in competition reporting

Do not describe a complete obstacle mode, automatic parking or automatic open/obstacle selection as implemented by V6. The current code does not include that selection gate. The correct engineering outcome is a credible partial prototype plus detailed next steps, not an invented success rate.
