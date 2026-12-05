# Software architecture and code provenance

[← Repository home](../README.md)

## Revision labels
- `history/WRO26v1.py` through `history/WRO26v5.py`: genuine archived team revisions, retained unchanged.
- [`latest-submitted/WRO26v6.py`](latest-submitted/WRO26v6.py): **newest team-supplied development source**, transcribed from the December 2026 message. Python syntax has been parsed, but no CyberPi hardware execution has been performed. **Do not describe this V6 file as a validated competition program.**

## Intended Open Challenge state machine
1. Initialise three ultrasonic sensors: left port 1, front port 2, right port 3.
2. `state_1()` detects which side opens and chooses direction `dir` and opposite wall sensor `oppsensor`.
3. `state_2_alt()` performs a gyroscope-guided cornering turn with a 30° steering command.
4. `state_3_khula()` wall-follows, adjusting steering between ±10°, ±5° and 0° around a 22.5–27.5 cm band.
5. The independent Quad RGB event counts 12 black/blue markings with a 5-second debounce.
6. The source's `khula()` function calls `mbot2.straight(50)` at the finish; this is **not** a verified 5-second forward command.

## Intended Obstacle Challenge
- The two Smart Cameras are physically mirrored, both aimed downward ~45°.
- `band()` chooses camera 1/right for `dir=-1`, or camera 2/left for `dir=1`.
- `state_3_band()` follows a closer 15–22.5 cm wall-distance band; on a camera detection, the plan is stop → reverse 14 cm → `manuever()` → forward 13 cm → resume following.
- Observed issue from team: initial pillar-triggered turns occur, but braking causes sliding, making yaw-derived turns inaccurate. **Reliable completed obstacle avoidance has not been demonstrated.**

## Unresolved implementation issues in supplied V6
1. `@event.is_press("a")` decorates **two** handlers, `on_button_a()` and `line()`; resulting event dispatch requires device testing.
2. `on_button_a()` calls `state_2_alt()` and then immediately `return`s, so its `band()` call cannot execute.
3. `band()` omits `state_1()` and starts with `oppsensor=0`, which is not one of the documented sensor ports. `dir` defaults to -1, bypassing automatic selection until `state_1()` runs.
4. Requested **Open vs Obstacle automatic selection from front ultrasonic** is not implemented in this paste.
5. User-reported best calibration is a 30° tilt; new source uses `TILT=math.radians(29)` and `diff / cos(TILT)`, which is **not identical** to the previous roll/yaw mixing formula. Its actual accuracy needs checking.
6. `spd=40` in this source, but active turning commands use `forward(50)`; reported experimentally preferred speed is 50 RPM. Units of `mbot2.forward(...)` are not independently verified here.
7. The gyro-controlled `while` loops have no timeout and can potentially block if signs or sensor readings are unexpected.
8. The detection call uses `detect_sign_location(...)` after `set_mode("color", cam)`; compatibility with the specific firmware/mode requires verification.
9. The line counter's `time.sleep(5)` blocks that handler for 5 seconds. A **five-second finishing drive** is a team statement, not verified in this code.
10. No completed autonomous parking procedure is present.

## Interpretation
The repository records actual progress, including unresolved bugs. The Open Challenge test observations are team-reported separately; they should **not** be attributed to successful execution of this untested V6 source.

![Open Challenge flowchart](../hardware/diagrams/open-navigation.png)

![Obstacle Challenge development flowchart](../hardware/diagrams/obstacle-navigation.png)

## Authoritative current code review

See [V6_SOURCE_AUDIT.md](latest-submitted/V6_SOURCE_AUDIT.md) for a function-by-function review of the final user-supplied combined source, code-first precedence rules, and outstanding startup/obstacle issues.


## Extended V6 source commentary

See [V6 function/state deep dive](V6_DEEP_DIVE.md) and [full V6 source audit](latest-submitted/V6_SOURCE_AUDIT.md).
