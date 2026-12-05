# Testing, failure analysis and engineering choices
[← README](../README.md)

## Open Challenge: actual reported results
- Official-sized track/arena according to team; trials over development included approximately **40–50 runs**.
- Best recalled three-lap time: **1 minute 33 seconds**, counterclockwise recording included in this repository.
- Team reports Open Challenge working successfully after addressing earlier toppling, wall drift and blue-line double counts. No exhaustive per-run raw data has been provided, so do not infer a precise measured final failure rate.
- The attached Open video is **counterclockwise only**; it is not evidence of a completed clockwise run.

## Gyro study: 113 physical test turns
| Correction | 90° turns | Data status |
|---:|---:|---|
| 25° | 10 | No numeric error table retained |
| 26° | 10 | No numeric error table retained |
| 27° | 10 | No numeric error table retained |
| 28° | 10 | No numeric error table retained |
| 29° | 10 | Reported better than distant angles, exact deviation unrecorded |
| **30°** | **13** | **Best, approximate ±1.75° turn error** |
| 31° | 10 | Reported better than distant angles, exact deviation unrecorded |
| 32° | 10 | No numeric error table retained |
| 33° | 10 | No numeric error table retained |
| 34° | 10 | No numeric error table retained |
| 35° | 10 | No numeric error table retained |

The uncorrected angle error was reported as ~±15°. Reduction in error magnitude = (15 − 1.75)/15 = **88.3%**. These are approximate team observations, not statistical confidence intervals. Latest code currently uses **29°**, requiring reconciliation with the best-setting study.

## Steering and motor speed
- Steering commands tested: **10°, 20°, 30°, 40°**. Decreasing steering angle was observed to reduce risk of wobble and tipping; 30° was the selected balance between tight turning and stability; no tipping observed at selected setting in the tests described.
- Motor settings tested: **30, 35, 40, 45, 50, 55, 60, 65, 70 RPM**. The team described higher-speed wobble and falls beyond 50 RPM, roughly worsening by 10 percentage points per additional 5 RPM; there are **no retained per-speed attempt counts or trial-level logs** to calculate actual incidence.
- Chosen physical operating target: **50 RPM at 30°**. The new unvalidated V6 paste nevertheless sets `spd=40` during wall following, with `forward(50)` commands during turns. The discrepancy is recorded, not hidden.

![Qualitative steering-risk trend](../hardware/diagrams/steering-risk-qualitative.png)

![Illustrative speed model](../hardware/diagrams/speed-stability-illustrative.png)

*Figures are explanatory illustrations of reported qualitative/approximate trends, **not measured success-rate charts**. No fabricated run counts or instrument readings are claimed.*

## Other mechanical tests and iterations
- Front tire thicknesses were tried by trial and error; too-thick rubber increased traction and created jerky turning.
- Rear metal stabilizer (~200 g) was added after observed toppling in sharp turns, with an approximate improvement from unstable above ~2 km/h to reported stable maneuvering around ~4 km/h. These speed figures are approximate team reports, not controlled instrumented measurements.
- Coin-stack ballast (~125 g) was fitted into a screwed-in U-joint immediately under the motor. **After ten laps, the team observed no displacement** of the coins. Its independent stability contribution has not been isolated experimentally.
- The major V3 → V4 breakthrough cited by the team is **front steering capability**, not simply a new camera or controller.

## Obstacle Challenge: partial success / current deadlock
- **Reported individual success:** When camera logic detects red/green objects, the robot initiates a turn.
- **Reported failure:** Braking does not provide enough traction and the robot slides; this makes yaw/gyro-based completion of a precisely specified turn inaccurate by a few degrees.
- **Current blockers:** turning accuracy, braking slip, and mBot/CyberPi software/hardware integration limitations.
- **Intended next step:** characterize braking distance and yaw drift on the real arena, test 14 cm reverse / preset turn / 13 cm forward without obstacles, then combine with color identification.
- **No complete, reliably successful three-lap obstacle run has been established.** Autonomous parking is incomplete.

## Historical improvements
- Earlier YFROBOT gear-mesh separation was managed with a rubber-band temporary retention workaround.
- V1 → V2 changes were removal of the foam front bumper and repositioning the AI camera. Moving the ultrasonic sensors forward and experimenting with their mounting angles occurred in V3.
- National V3 steering limitations drove the custom Makeblock V4 frame and directly mounted rigid two-wheel servo steering.

## Evidence boundaries
Team statements and photographs are firsthand descriptions. Calculations are explicitly labeled theoretical. Interpolated trend figures are illustrative. No nonexistent lab notebook, per-run statistics, or completed obstacle tests are asserted.


## Extended technical explanation and sources

- [Gyroscope Mounting Calibration Study](research/08-gyroscope-mounting-calibration-study.md)
- [Speed And Steering Optimization](research/09-speed-and-steering-optimization.md)
- [Open Challenge Implementation And Evidence](research/10-open-challenge-implementation-and-evidence.md)
- [Evidence Matrix And Future Test Plans](research/14-evidence-matrix-and-future-test-plans.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
