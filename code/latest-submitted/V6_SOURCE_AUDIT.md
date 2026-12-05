# V6 source audit — authoritative current code

**Source:** Team-provided combined CyberPi/mBot2 script, re-supplied December 2026. This file documents the current code as written and does not certify on-robot operation. The adjacent `WRO26v6.py` is a transcription of the team's latest shared source, retaining the original logic (with comment/whitespace normalization).

## What the current source actually specifies

| Element | Source value or expression | Interpretation |
|---|---|---|
| Left / front / right ultrasonic ports | `1 / 2 / 3` | Three sensors addressed individually |
| Straight wall-following motor command | `spd = 40` | Passed to `mbot2.forward(spd)`; physical wheel RPM not demonstrated by this value |
| Turn and avoidance motor commands | `mbot2.forward(15)` or `mbot2.forward(50)` | Distinct from straight-wall command |
| Steering servo center | `str_ang = 90` | Robot's servo neutral command |
| Cornering steer command | `90 + 30*dir` | Nominal ±30° servo-command offset |
| Wall-tracking steering adjustments | ±10°, ±5°, or zero | Coarse discrete bands |
| Mount correction | `TILT = math.radians(29)` | Current setting, not the team's reported best experimental value 30° |
| Yaw correction | `(wrapped_yaw - reference) / cos(29°)` | Only yaw component and a scale factor; no roll mixing in this revision |
| Front corner threshold | `FRONT_STOP_DISTANCE = 50` | Source unit depends on ultrasonic API; do not assume 50 cm |
| Open wall-distance bins | 22.5, 25, 27.5, 30 | As passed from `ultrasonic2.get` |
| Obstacle wall-distance bins | 15, 17.5, 20, 22.5 | As passed from `ultrasonic2.get` |
| Camera choice | `dir == -1` -> camera 1/right, otherwise camera 2/left | Selection coded in `band()` but not launched by the active button path |
| Colour detection | `detect_sign_location(2, cam_side, cam)` or bottom | Camera color/sign identifier 2; red/green branching is not explicit in this source |
| Line count | 12 events | Quad RGB line state transitions |
| Line cooldown | `time.sleep(5)` | Five-second delay after each detected line; **not** final travel time |
| Finish action | `mbot2.straight(50)` | Actual drive API call; no explicit final 5-second timer |

## Function-by-function behaviour

- `reset_heading()` records raw yaw as a reference.
- `corr_yaw()` subtracts the reference, applies one ±360° wrap adjustment, and divides by cos(29°). This differs from the earlier `yaw*cos(tilt) + roll*sin(tilt)` approach.
- `manuever()` (original spelling retained) carries out a multi-stage four-steer-turn sequence, with straight travel of 4 and 15.67 between turns; turning `while` loops have **no timeout**. The first reference is set to `straight_ang` rather than a fresh yaw reading.
- `state_1()` starts with 30 motor command, waits for a side ultrasonic reading above 120, chooses direction and wall sensor, moves at command 50 until the front ultrasonic drops below 50.
- `state_2()` is a timed servo-turn alternative (forward 50 for 1.8). Defined but not invoked in the supplied start path.
- `state_2_alt()` executes an approximately 80° gyro-gated corner turn at command 15, stops, and centers steering. The latest button-A handler now calls `khula()` or `band()` using front ultrasonic port 2; this single-corner function remains callable from the Open navigation loop.
- `state_3_khula()` performs Open wall-tracking at `spd=40`, using five steering bands; finishes when the front sensor is below 50.
- `state_3_band()` performs obstacle-mode wall tracking, checks camera detection, commands stop / reverse 14 / `manuever()` / forward 13 / resume. Its physical reliability is not demonstrated.
- `sens_init()` continuously displays three ultrasonic sensor readings.
- `on_start()` centers the servo and sets ultrasonic LED brightness.
- `khula()` is the intended Open navigation loop, starting with `state_1()` and alternating turn and wall-following, stopping after `sublevel >= 12`; **there is no event/call that invokes it in this source**.
- `band()` is the intended obstacle navigation loop, with direction-based camera selection and camera color mode, but its proposed corner startup remains commented.
- `on_button_a()` selects `khula()` if front ultrasonic distance is ≥15 cm and `band()` otherwise; the team reports physically verifying this selection.
- `line()` is a second button-A event handler. It counts `get_line_sta('all', 1)` transitions and sleeps five seconds after each count.
- `on_button_b()` stops other jobs/motors, centers servo, resets heading and line count, resets ultrasonic lights.
- Joystick up/right/left support sensor readouts or yaw reset.

## Integration blockers (not yet resolved)

1. **Open mode is not reachable from a button or start event.** `khula()` is defined but never called.
2. **Obstacle mode now has a reachable launch path.** However, `band()` may enter with `oppsensor=0` and `dir=-1` unless state initialization is performed earlier; end-to-end obstacle behavior remains unverified.
3. **Button A has two handlers** (`on_button_a` and `line`); actual concurrency/priority is SDK dependent.
4. `band()` does not call `state_1()`. If manually invoked, initial `oppsensor=0` and `dir=-1` remain until established elsewhere.
5. No code automatically chooses Open versus Obstacle from initial parking/front range despite the team's proposed strategy.
6. Gyro turning loops have no timeout or stall recovery, and a raw yaw sample can shift during braking/slide.
7. Obstacle mode does not branch explicitly by red versus green; it calls `detect_sign_location(2, ...)` with the same sign index in either direction.
8. The program has no completed autonomous parking sequence.
9. The team's measured 30° calibration optimum is distinct from the source's chosen 29° runtime setting; the code's wall-following `40` is distinct from the team's experimental 50 RPM operating preference.
10. Physical hardware units and the behavior of vendor SDK calls should be validated on the CyberPi before treating `forward`, `straight`, or ultrasonic numerical values as physical speed, centimeters, or seconds.

## Evidence status

The team reports that its Open Challenge logic successfully completed training runs and that camera-triggered turning occurs in development tests. The **pasted file itself does not expose a launch path to the full Open Challenge** and cannot be independently confirmed to be the executable image used in those past runs. Document the results as team observations and preserve the mismatch pending code reconciliation. Never mark the incomplete obstacle routine or parking as completed.
