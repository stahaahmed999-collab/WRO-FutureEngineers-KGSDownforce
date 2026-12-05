# Latest V6 — control flow, startup integrity and reproducibility

## Reachability versus definition

```text
CyberPi starts
  -> on_start(): servo neutral, ultrasonic LED brightness

Button A event handler 1
  -> state_2_alt(): gyro-gated corner only
  -> return
  +  Front ultrasonic >= 15 cm: khula(); otherwise: band()

Button A event handler 2
  -> line(): count 12 Quad RGB marker transitions

Invoked by the restored button-A mode dispatcher:
  khula() -> state_1() -> state_2_alt() + state_3_khula() loop
  band() -> state_3_band() -> optional camera detection -> manuever()
```

## Detailed parameter rationale

- `DETECTION_DISTANCE=120` applies to the initial side-opening selection. Raw ultrasonic API units have not been independently verified.
- `FRONT_STOP_DISTANCE=50` ends the current straight-following loop before a corner. It is not itself a time.
- `str_ang=90` is servo neutral; commands ±30° from this value are discrete servo offsets rather than a measured Ackermann steering angle.
- `spd=40` is used in steady wall-following. Calls to `forward(50)`, `forward(30)` and `forward(15)` occur elsewhere.
- `TILT=math.radians(29)` and `diff / math.cos(TILT)` define the current correction formula; the team's separately reported best experimental correction was 30°.
- `sublevel` is incremented by edge detection and a five-second sleep; completion uses `straight(50)` rather than an explicit timed five-second final leg.
- `band()` selects camera 1 for `dir=-1` and camera 2 otherwise, but no event path currently launches it and no explicit red/green conditional appears.

## Failure-mode analysis

| Potential problem | Current source evidence | Proposed verification |
|---|---|---|
| Open routine cannot launch | No call to `khula()` | Wire a single explicit mode entry and test |
| Obstacle state initialization | `band()` does not itself call `state_1()`; `oppsensor` starts at 0 | Initialize navigation state before wall following and verify on robot |
| Button collision | Two handlers for `@event.is_press("a")` | Consolidate handler design and test event scheduling |
| Undefined side sensor | `oppsensor=0` before `state_1()` | Require initialization as a precondition |
| Unbounded motion | Gyro/ultrasonic while loops lack timeout | Add motor-stop safety deadlines |
| Stop-induced yaw drift | Team observed physical braking slide | Record physical stop distance and heading change |
| No documented color mapping | Same sign ID in both branches | Confirm camera training and color identifier per mode |
| Parking absent | No dedicated parking state | Clearly mark as future work |

**Preservation policy:** The submitted V6 file is unchanged. All corrective actions above are future validation recommendations, not claims that a patched robot program has been tested.
