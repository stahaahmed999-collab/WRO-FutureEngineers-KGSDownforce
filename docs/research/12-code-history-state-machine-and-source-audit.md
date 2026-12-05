# Code history, state machine and source audit

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Software versions and traceability

The repository preserves WRO26v1.py through WRO26v6.py and earlier mBlock projects. This allows reviewers to inspect previous algorithm attempts rather than treating the last submitted script as an isolated artifact. Revision filenames do not necessarily correspond to physical V1–V4 variants. The latest V6 is recorded byte-for-byte apart from previously noted transcription/comment formatting, with a checksum file in the source directory.

## Event-driven execution model

CyberPi code uses event decorators to trigger startup, button and joystick handlers. A named function is not automatically called merely because it is defined. Therefore call graph reachability is an engineering requirement. In updated V6, on_start centers the steering and illuminates ultrasonics; the button-A handler now dispatches to khula() or band() using a 15 cm front-ultrasonic threshold. The team reports testing the selector. A second button-A handler still runs the line counter, raising concurrency questions. Obstacle navigation state is not initialized automatically inside band().

## State and variable meaning

dir influences the sign of steering commands and camera selection. oppsensor selects the side ultrasonic for wall-following; mainsensor is assigned but not heavily used. sublevel counts observed line events toward a target of twelve. ref is a yaw baseline for corr_yaw(), while straight_ang stores a raw yaw value at the start of obstacle tracking. Undefined initial state can allow sensor requests on index zero if an entry function fails to perform setup.

## Timing and loop risks

The ultrasonic loops and gyro target loops generally lack deadline checks, so disconnected sensors, overshoot or wrong yaw sign can cause indefinite movement. The line-counting handler has busy-wait loops using pass, raising CPU/scheduler contention risk. A robust future revision should add timeouts, motor-stop fallbacks, sensor validity bounds, and explicit state transition records.

## Parameter discrepancy log

The physically measured CyberPi mounting tilt is 30°; V6 uses TILT=29°. The historically preferred speed is 50; V6 uses spd=40 and uses 50 elsewhere. The intended challenge selection from an initial front reading is not in V6. The physical obstacle color strategy is described as red for clockwise and green for counterclockwise, while the code checks sign ID 2 in either case. These mismatches are explicitly documented, not resolved by rewriting the supplied file.

## Documentation code precedence policy

Descriptions of current program behavior are derived from latest V6, even when the team remembers a different intended action. Historical experiments remain valid as reported experiments; measured physical dimensions follow the latest team measurements; planned features are called plans. This precedence rule prevents a polished README from describing functions the source never calls.

## Release readiness criteria

A release-ready full challenge script needs an explicit startup path, a single well-defined button dispatch, known motor command units, verified camera color IDs, a defined direction and sensor initialization, slip-tolerant heading control, stop timeouts, and reproducible on-track validation. Until those exist, preserve V6 as a documented development snapshot.
