# December verification: obstacle braking, heading and working demonstrations

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## What the team physically demonstrated

The latest team account reports that both trained Smart Cameras identify red and green real WRO pillars and that at least one obstacle avoidance motion sequence has completed around a pillar. The team also confirms the robot turns on color detection. These are team-reported partial or local demonstrations: no full official Obstacle Challenge completion count or completion video has been supplied. Open Challenge runs were made on the official WRO layout; the fastest recalled three-lap run was about 1 minute 33 seconds, with an available anticlockwise video.

## Braking slip is the primary physical obstacle

The team estimates that the robot travels another ~1 cm after the stopping command, giving approximately 5 degrees of extra yaw. The unwanted displacement happens when tyre-floor friction is insufficient to arrest forward motion at the intended point. The overshoot matters because each subsequent predefined segment is referenced from a position and heading that may already have shifted. The issue is coupling between motor dynamics, mass, gearing, traction and closed-loop heading control, not merely a numerical gyro calibration constant.

## Separating historical IMU calibration from live obstacle heading

The earlier 113-turn calibration series tested correction settings 25° through 35° and reportedly found best historical nominal heading accuracy about ±1.75° at 30°. The team now explicitly corrects the accuracy relevant to present stop-and-turn obstacle behavior: actual final angles have been observed greater than 93° but less than 110° for a nominal 90° motion. These are not contradictory if treated as different operating conditions, but they must never be conflated. Current stopped-and-sliding overshoot can be 3–20 degrees beyond target, according to the newly reported range; exact measurements and sample count for this range were not provided.

## Why ballast was attempted

The team installed ~125 g of coins in a screwed-down U-joint beneath the rear motor, in addition to the stabilizer, in an attempt to increase contact load and improve braking. The team describes roughly a 1° reduction in faulty turning after the coins were added, and reported that the coins stayed securely fixed after ten laps. The change is small and not supported by isolated paired raw trials. Calling it a braking/traction ballast experiment is accurate; claiming measured aerodynamic downforce would not be.

## Physical operation versus currently pasted code

The team describes initiating Open/Obstacle challenge selection with button A using the front ultrasonic sensor and reports that a comparable mode-selection technique was used at Nationals. They also report the currently uploaded program works well in practice. However, the supplied current V6 text has two button-A decorators; its on_button_a handler calls state_2_alt() and then returns, leaving band() unreachable, and khula() is not invoked. The printed file contains no front-wall mode dispatcher. The documentation therefore preserves both the reported physical observations and the observable source-code discrepancy, without inventing missing lines.

## Follow-up design for reproducible 90-degree avoidance

A corrected obstacle controller would establish mode and direction first; arm only the camera and opposite wall sensor for that route; record a local yaw reference; approach at conservative speed; brake early enough to accommodate measured coast distance; allow the robot to settle; re-read yaw; and turn to a stopping threshold verified under slip. An emergency motion timeout and distance boundary should halt the motor if the yaw target is missed. This is a proposed control improvement, not a validated patch to the supplied original V6.
