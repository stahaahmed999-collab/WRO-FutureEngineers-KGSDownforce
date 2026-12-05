# TEAM DOWNFORCE
### WRO Future Engineers 2026 — Engineering Documentation
**Karachi Grammar School · Karachi, Pakistan**

<p align="center"><img src="media/robot_v4/view_01.jpg" alt="Final V4 Makeblock robot" width="550"></p>

Team Downforce documents four physical autonomous-vehicle versions, the final V4 hardware, the actual development journey, code history and current engineering limits. The final V4 is a **custom Makeblock vehicle**, with a front rigid two-wheel steering assembly, single-motor geared rear drive, two mirrored Smart Cameras, three battery sources and rear stabilizing structures. The greatest improvement over V3, as identified by the team, was **turning and steering capability**.

## Meet Team KGS Downforce

<p align="center">
  <img src="media/team.jpeg" alt="The three members of Team KGS Downforce in their team uniforms" width="820">
</p>

<p align="center"><em>Team KGS Downforce — WRO Future Engineers 2026</em></p>

Our three-member team developed and refined the robot through V1–V4. The team reports that everyone contributed to coding, testing and hardware development, with **Ziyad** taking a leading role in programming. This is the team's original photograph, included directly in the GitHub README so it is visible when the repository opens.

[Open the full-resolution team photograph](media/team.jpeg)

**Evidence status:** Open Challenge was physically tested. Obstacle navigation is **incomplete**: color-triggered turns have been observed, but braking slip and heading errors remain unresolved. Autonomous parking is not implemented. The newest V6 source is an **unverified development revision**, not proof of a completed obstacle run.


## Full technical library — extended engineering studies

These 17 stand-alone chapters expand the engineering rationale, calculations, code interpretation, repeatability, failure analysis, and evidence limitations beyond the main README. This is the primary detailed reading path for judges.

- **Project framing and evidence integrity:** [Read the extended study](docs/research/01-project-framing-and-evidence-integrity.md)
- **Design evolution: V1, V2, V3 and V4:** [Read the extended study](docs/research/02-design-evolution-v1-v2-v3-and-v4.md)
- **Dimensional model and mechanical packaging:** [Read the extended study](docs/research/03-dimensional-model-and-mechanical-packaging.md)
- **Steering geometry and tire–floor interaction:** [Read the extended study](docs/research/04-steering-geometry-and-tire-floor-interaction.md)
- **Drivetrain, gearing and kinematics:** [Read the extended study](docs/research/05-drivetrain-gearing-and-kinematics.md)
- **Sensors, placement and measurement limitations:** [Read the extended study](docs/research/06-sensors-placement-and-measurement-limitations.md)
- **Power architecture and electrical integration:** [Read the extended study](docs/research/07-power-architecture-and-electrical-integration.md)
- **Gyroscope: mounting calibration study:** [Read the extended study](docs/research/08-gyroscope-mounting-calibration-study.md)
- **Speed and steering optimization:** [Read the extended study](docs/research/09-speed-and-steering-optimization.md)
- **Open Challenge implementation and evidence:** [Read the extended study](docs/research/10-open-challenge-implementation-and-evidence.md)
- **Obstacle Challenge: implemented pieces and deadlock:** [Read the extended study](docs/research/11-obstacle-challenge-implemented-pieces-and-deadlock.md)
- **Code history, state machine and source audit:** [Read the extended study](docs/research/12-code-history-state-machine-and-source-audit.md)
- **Assembly sequence and reproduction verification:** [Read the extended study](docs/research/13-assembly-sequence-and-reproduction-verification.md)
- **Evidence matrix and future test plans:** [Read the extended study](docs/research/14-evidence-matrix-and-future-test-plans.md)
- **December verification: batteries, sensors and camera validation:** [Read the extended study](docs/research/15-december-verification-batteries-sensors-and-camera-validation.md)
- **December verification: obstacle braking, heading and working demonstrations:** [Read the extended study](docs/research/16-december-verification-obstacle-braking-heading-and-working-demonstrations.md)
- **Reproducibility, team roles, schedule and judging evidence:** [Read the extended study](docs/research/17-reproducibility-team-roles-schedule-and-judging-evidence.md)

- [Evidence matrix and claim traceability](docs/EVIDENCE_MATRIX.md)
- [V6 function and state deep dive](code/V6_DEEP_DIVE.md)
- [New control architecture diagram](hardware/diagrams/robot-control-architecture.png)
- [Source-of-truth policy](hardware/diagrams/source-of-truth.png)
- [Future obstacle verification workflow](hardware/diagrams/failure-recovery-plan.png)
- [Expanded Engineering Journal PDF](documentation/Downforce_2026_EXPANDED_Engineering_Journal.pdf)
- [Fully compiled documentation PDF](documentation/Downforce_2026_EXPANDED_Complete_Documentation.pdf)

![Hardware and code control architecture](hardware/diagrams/robot-control-architecture.png)

**Evidence rule:** Illustrative graphs, calculated performance examples, and proposed assembly steps must never be described as measured trial records. The latest supplied V6 code overrides remembered implementation details, while physical measurements and historical experiments retain their own evidence labels.

## Quick navigation

| Topic | Detailed documentation |
|---|---|
| Overview and evolution | [Project overview](docs/project-overview.md) · [Robot versions V1–V4](docs/robot-evolution.md) |
| Mechanics | [Measurements and design](docs/mechanical-design.md) · [Assembly and inventory](docs/build-and-components.md) · [Full assembly manual (PDF)](docs/Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf) |
| Electronics and perception | [Three-battery electrical architecture](docs/electrical-and-power.md) · [Sensors and cameras](docs/sensors-and-perception.md) |
| Programs and logic | [V6 source file](code/latest-submitted/WRO26v6.py) · [Code status and audit](code/README.md) · [Full-size flowcharts](code/flowcharts.md) · [Previous revisions](code/history/) |
| Validation and results | [Engineering testing and decisions](docs/testing-and-decisions.md) · [Challenge plans and limitations](docs/challenge-strategies.md) |
| Demonstration | [Open Challenge video](media/OPEN_CHALLENGE.mp4) · [Short animated preview](media/OPEN_CHALLENGE_preview.gif) |

## V4 final specifications

| Measurement / part | Reported final configuration |
|---|---|
| Overall length × max. width × height | **25.5 × 20.1 × 27 cm** |
| Main body width (excluding rear stabilizer) | 12 cm |
| Total mass | **1,400 g** (latest measured figure) |
| Wheelbase | 12.2 cm |
| Front tires | 6.3 cm diameter × 1.75 cm wide |
| Rear tires | 6.7 cm diameter × 2 cm wide |
| Steering | Both front wheels rotate together; MS-1.5A servo, ±30° selected command |
| Drive | One rear Makeblock 180 Optical Encoder Motor, common 13 cm axle |
| External gear teeth | **66T motor : 30T axle**, calculated 2.2× axle speed-up |
| Sensors | Three ultrasonic modules, Quad RGB sensor, CyberPi IMU |
| Obstacle cameras | **Two Smart Cameras**, equal height, opposite left/right, 45° downward |
| Batteries | mBot2 **2500 mAh** ×1; camera **950 mAh** ×2; nominal energy total **16.28 Wh** |
| Rear stabilization | ~200 g metal rear stabilizer plus separate **125 g coins** below motor |
| Controller mounting | 30° physically tilted; latest code uses 29° correction |

## Final V4 photos

<p align="center"><img src="media/robot_v4/view_01.jpg" width="340" alt="V4 side view"> <img src="media/robot_v4/view_02.jpg" width="340" alt="Opposite side view"></p>
<p align="center"><img src="media/robot_v4/view_03.jpg" width="260" alt="V4 back view"> <img src="media/robot_v4/view_04.jpg" width="260" alt="V4 overhead view"></p>
<p align="center"><img src="media/robot_v4/view_05.jpg" width="340" alt="Rear stabilizer view"> <img src="media/robot_v4/view_06.jpg" width="340" alt="Front ultrasonic and mast view"></p>

## Hardware blueprint and wiring

![V4 annotated mechanical blueprint](hardware/diagrams/downforce-v4-annotated-blueprint.png)

![Final three-battery power architecture](hardware/diagrams/power-3-batteries.png)

The mechanical drawing is an assembly **reference**, not an assertion that invisible screw holes have been measured. The original blueprints and photo build manual are preserved, and corrections to final mass and power are documented in the text.

## Engineering development V1–V4

| Stage | Design and key lessons |
|---|---|
| V1 | Original YFROBOT-based vehicle with early sensing/steering experiments |
| V2 | Removed the foam front bumper and changed the AI camera position; no ultrasonic sensor relocation or angle change yet |
| V3, Nationals | Moved the ultrasonic sensors forward and experimented with their mounting angles; YFROBOT-based Nationals robot with Ackermann-style steering and limited turning geometry |
| **V4, final** | Custom Makeblock vehicle; direct-servo rigid front-wheel steering; improved cornering; single rear motor; stabilizer; mirrored cameras; below-motor coin ballast |

See [full evolution study with archived version images](docs/robot-evolution.md).

## Physical experimental evidence

### Gyroscope mounting correction

The team tested corrections **25°–35° inclusive in 1° increments**, with 10 × 90° turns at each non-30° setting and 13 at 30°: **113 turns total**. Best reported angular deviation was approximately **±1.75°** at 30°, versus **±15°** without correction, about an **88.3% decrease in error magnitude**. Exact raw readings for the other 10 settings were not supplied. **Newest V6 source sets TILT to 29°**, which is recorded honestly as an unresolved implementation difference.

### Steering and speed selection

The team tested steering commands **10°, 20°, 30°, 40°**, reporting less wobble/tipping with smaller angles and **no tipping at 30°** in the selected trials. It also tested drive settings **30–70 RPM every 5 RPM** (nine configurations) and chose **50 RPM / 30°** as its intended operating compromise. The reported approx. 10-percentage-point additional instability for every 5 RPM above 50 is not supported by surviving per-trial counts, so the chart below is **illustrative, not a measured probability plot**.

![Illustrative speed versus instability](hardware/diagrams/speed-stability-illustrative.png)

![Qualitative steering comparison](hardware/diagrams/steering-risk-qualitative.png)

### Rear coin ballast and personal history

Teammate **Ziyad** exchanged coins with teams from other countries during WRO Singapore the previous year. The team fitted approximately **125 g of these coins** tightly into a U-joint screwed **under the rear motor**. The coins did not move after **ten laps** as reported by the team. This mass is additional to the approximately 200 g rear stabilizer; no independent measured reduction in tipping is attributed to the coins.

### Open Challenge performance

Team-reported fastest remembered three-lap time **1:33**. Historic issues with toppling and double-reading markings were addressed. The recorded video covers **counterclockwise travel** only; it should not be misrepresented as a clockwise demonstration.

**Video, in browser:**

![Short Open Challenge playback preview](media/OPEN_CHALLENGE_preview.gif)

[Play/download the compressed full Open Challenge MP4](media/OPEN_CHALLENGE.mp4) · [Testing notes](docs/testing-and-decisions.md)

### Obstacle Challenge deadlock

The two Smart Cameras point sideways in opposite directions and down at 45°. The intended behavior is detect matching pillar → stop → reverse ~14 cm → gyroscope-controlled preset maneuver → advance ~13 cm → resume wall-following. Individual color-triggered turns have occurred. However, braking produces wheel slide, making heading inaccurate by a few degrees, and complete obstacle operation is **not reliably functional**. The latest V6 paste contains additional unresolved program-flow issues and must not be represented as a successfully completed obstacle program. Parking is not implemented.

![Intended Open flow](hardware/diagrams/open-navigation.png)

![Intended Obstacle flow, incomplete](hardware/diagrams/obstacle-navigation.png)

## Software audit / source integrity

[`WRO26v6.py`](code/latest-submitted/WRO26v6.py) is the **latest supplied December 2026 code transcription**. The team reports physically testing the restored button-A mode selector successfully. Remaining issues include **duplicate button A handlers**, the dependence of Obstacle mode on prior navigation-state initialization (`oppsensor=0` initially), the 29° correction, and `spd=40` despite the experimentally preferred 50 setting. The code is preserved as given to record genuine progress. Details: [Software audit](code/README.md).

## Build from scratch

The [11-page proposed screw-by-screw assembly guide](docs/Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf) includes photographic views and a sequence covering beams, wheels, axle, servo, sensors, mast, motor, stabilizer and wiring. The [updated component/assembly checklist](docs/build-and-components.md) adds the confirmed dual cameras, three batteries and coin ballast. Unverified screw-hole and beam-part identifiers are marked as proposed instead of presented as measured.

## Media and limitations

All real photos are team-provided. The third V4 view was cropped to remove an unrelated foot in the background, without changing the robot. Full-size image flowcharts are included rather than relying on narrow Mermaid diagrams that may clip on mobile GitHub. Video is re-encoded at GitHub-friendly dimensions, with a short GIF preview for inline viewing. Diagrams and analytical plots are labeled as measured, team-reported or illustrative as appropriate.

**Competition outcome claims:** We do not claim obstacle runs, autonomous parking, exact per-trial counts for speed and stability, or calibration error values not recorded by the team.

---

# Detailed engineering documentation

The sections below reproduce the project’s supporting Markdown documentation directly in the main README, so judges can read the engineering story without leaving the repository homepage. The linked source pages remain available as separate files. **The latest supplied V6 code is authoritative for programmed behavior; physical measurements and reported experiments are identified separately.**


## Robot development: detailed version history

[Open the separate source document](docs/robot-evolution.md)

> **Final revision correction (December 2026):** The current V4 robot is 1,400 g, 27 cm tall with two opposing cameras, and three battery sources. Earlier interim values in historical comparisons describe earlier build states, not the final robot.



### Why our robot changed

Physical versions V1–V3 used a YFROBOT car-type steering chassis. These experiments gave the team a foundation in control and sensor positioning. **V3 was the robot used at Nationals.** Following Nationals, the team concluded that the platform's width and turning radius were limiting obstacle navigation, even as software developed. Physical **V4** was therefore designed from Makeblock metal structural components.

### V1 — First YFROBOT-based prototype

The initial vehicle combined a rear-driven axle, servo-based Ackermann steering, mBot2 processing and wall-distance sensing. The main objective was to achieve basic autonomous navigation and understand how the steering system responded to ultrasonic measurements.

<p align="center"><img src="media/robot_v1/top.jpeg" alt="V1 top" width="320"></p>

*Early mechanical arrangement on the prebuilt chassis.*


*Early drivetrain and underside arrangement.*

### V2 — Foam bumper removal and AI camera relocation

The changes from V1 to V2 were limited to removing the foam front bumper and changing the AI camera position. Removing the foam improved front clearance, while repositioning the camera changed its field of view. The ultrasonic sensor positions and mounting angles were not the main V1-to-V2 modifications.

<p align="center"><img src="media/robot_v2/top.jpeg" alt="V2 sensor layout" width="320"></p>

*V2: foam bumper removed and AI camera repositioned.*

### V3 — Nationals robot

In V3, the principal sensor-layout modification was moving the ultrasonic sensors forward and experimenting with their mounting angles to improve detection before turns. These sensor-position and angle experiments belong to V3, not V2. V3 retained the prebuilt chassis and was used at Nationals.

<p align="center"><img src="media/robot_v3/top.jpeg" alt="V3 top view" width="320"></p>


One practical drivetrain problem was separation between a motor gear and an axle gear on the older chassis. Rubber bands were used as a retention workaround to keep them engaged.

<p align="center"><img src="media/rubberband.jpeg" alt="Rubber-band gear workaround" width="320"></p>

**Our key Nationals lesson:** The YFROBOT platform was too bulky and its turning behavior limited clearance around traffic-sign pillars. The previous AI camera was also reported to update too slowly for obstacle response. These problems were better addressed by mechanical redesign and camera replacement than by tuning steering code alone.

### V4 — Final custom Makeblock vehicle

V4 replaced the prebuilt platform with an adjustable Makeblock beam, bracket and plate construction. This changed the front-wheel steering geometry and gave us more freedom to place the servo, rear drive, controller and sensors. The controller remained close to the center, the Smart Camera was mounted high at the front, and a rigid rear stabilizer was added following sideways tipping at speed.

<table><tr><td width="50%"><img src="media/robot_v4/view_01.jpg" width="320"><br><em>V4 final robot</em></td><td width="50%"><img src="media/robot_v4/view_06.jpg" width="320"><br><em>Second view of V4</em></td></tr></table>

#### Key differences

| Attribute | V3 | V4 |
|---|---|---|
| Physical platform | YFROBOT | Custom Makeblock assembly |
| Steering layout | Ackermann, constrained range | Servo-driven 3-linkage front-wheel steering |
| Reported left/right steering range | 30° / 40° | 90° / 90° |
| Robot mass | 0.91 kg | 1.10 kg including stabilizer |
| Camera | XTOOL Education AI Camera 2.0 | Makeblock Smart Camera |
| Servo power | Separate 6 V AA supply | Through mBot2 integrated system |
| Development focus | Reliable wall readings, Nationals performance | Maneuverability, vision response, high-speed stability |

**Hardware versions versus code versions:** `WRO26v5.py` and `WRO26v6.py` are code revisions. There is no physical robot V5 or V6.


## Mechanical design: dimensions, gearing and steering

[Open the separate source document](docs/mechanical-design.md)

### Measured final configuration

| Item | Final value / observation |
|---|---|
| Length including forward ultrasonic and rear stabilizer | 25.5 cm |
| Width without / with stabilizer | 12 cm / 20.1 cm |
| Height (two-camera robot, confirmed) | 27 cm |
| Mass (final, user-reported) | **1,400 g**, inclusive of cameras, batteries, stabilizer and coin ballast |
| Wheelbase | 12.2 cm |
| Front tires: diameter × width | 6.3 cm × 1.75 cm |
| Rear tires: diameter × width | 6.7 cm × 2 cm |
| Front outside tire span / rear outside span | 6.9 cm / 12.15 cm |
| Front steering | Rigid joined two-wheel assembly driven directly by Makeblock MS-1.5A servo |
| Tested cornering command | ±30° relative to 90° neutral servo position |
| Approximate usable mechanical steering travel | ±40°, with physical interference near ±50° |
| Servo shaft to front axle | 4.6 cm |
| Rear drivetrain | One Makeblock 180 Optical Encoder Motor, common 13 cm axle |
| External gearing | 66-tooth motor gear contacting 30-tooth axle gear, left side |
| Rear stabilizer | 20.1 cm wide, around 200 g, bottom ~12 cm above floor |
| Controller | 10.3 × 8.2 cm, bottom 8.8 cm above floor, physically ~30° tilted |
| Quad RGB | 7.8 × 2.1 cm, 7.2 cm behind front axle, approx. 1 mm clearance |
| Front ultrasonic | 6.7 cm high, 4.2 cm ahead of front axle |
| Side ultrasonics | 7 cm high, approx. 1 cm behind front axle |
| Cameras | Two Makeblock Smart Cameras, opposing left/right, equal height, each tilted 45° down |
| New rear ballast | ~125 g international coin stack, tight in U-joint screwed below rear motor |

**Note on mass history:** 1,100 g referred to an earlier V4 state before the final camera/power/ballast changes. Do not represent that figure as current final mass. 1,400 g is the latest reported measurement.

### Construction

[Download the proposed screw-by-screw photo build manual](docs/Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf). The proposed M4 screw/hole placements are a reproduction plan, not a verified hidden-fastener survey.

The metal structural elements are Makeblock components, including thick long irregularly shaped beams, L/V-brackets, M4 screws, nuts and locking nuts where needed. Exact beam model numbers and screw counts were not established. The front wheels turn as **one rigid assembly mounted directly to the servo**, not Ackermann geometry.

The rear common axle is retained by mechanical stoppers. The large motor gear meshes with the smaller axle/wheel-side gear. At the rear, two overlapping V-shaped brackets have two connecting screws, with the lower part tied into the top motor-mount region; this arrangement secures the rear stabilizer. Verify exact hole positions against the supplied photographs.

The 125 g coin stack was snug-fit into a U-joint under the motor; the U-joint is screwed to the frame. The team observed **no coin movement after ten laps**. The coins were exchanged by teammate Ziyad with WRO participants from other countries at the previous year's Singapore event. No separate controlled stability improvement is claimed for the coins.

### Wheel and gearing calculations
- Gear speed multiplier: 66 / 30 = **2.2 : 1** (external gear stage).
- Rear tire circumference: π × 6.7 cm ≈ **21.05 cm**.
- At a *hypothetical* motor output of 178 RPM, the external drive axle would rotate at 178 × 2.2 ≈ **392 RPM** and ideal ground speed would be 392 × 0.2105 × 60 / 1000 ≈ **4.95 km/h** (ignores losses and slippage; **not an actual measured speed**).
- Lateral acceleration for turning is proportional to squared driving speed: a=v²/r. This explains sensitivity to driving speed, but exact turn radius and traction coefficient are not measured.

![Annotated blueprint](hardware/diagrams/downforce-v4-annotated-blueprint.png)


## Electrical architecture: power and batteries

[Open the separate source document](docs/electrical-and-power.md)

The final V4 has **three separate rechargeable lithium batteries**, not the single-source architecture described in an older documentation revision.

![Three-battery electrical block diagram](hardware/diagrams/power-3-batteries.png)

| Supply | Rating | Nominal stored energy | Connected subsystem |
|---|---|---:|---|
| mBot2 integrated battery | 3.7 V, 2500 mAh | 9.25 Wh | CyberPi, rear motor, servo, ultrasonic sensors ×3, Quad RGB |
| Camera module battery A | 3.7 V, 950 mAh | 3.515 Wh | Smart Camera 1 (left-facing) |
| Camera module battery B | 3.7 V, 950 mAh | 3.515 Wh | Smart Camera 2 (right-facing) |
| **Total nominal energy** | | **16.28 Wh** | Three physically separate sources |

Each camera battery module is documented as offering a regulated 5 V output with a nominal 1.5 A capability and stated 2 A peak. These ratings are manufacturer/module descriptions, **not measured robot current draws**. The CyberPi remains the central programmable controller, and both camera units connect to its communications/data subsystem (exact wiring pinout not independently verified).

**Calculated energy:** 3.7 × 2.5 = 9.25 Wh; each 3.7 × 0.95 = 3.515 Wh; total 9.25 + 2(3.515) = **16.28 Wh**. Because energy sources feed different subsystems, simply dividing total watt-hours by one estimated load does **not** give a validated runtime. Actual endurance depends on motor load, camera current and battery condition and has not been measured.

The rear wheel motor's external gear pair is 66 teeth (motor) to 30 teeth (axle), with idealized axle rotational speed 66/30 = 2.2 times the motor gear's rotation; torque at the axle is correspondingly lower before losses. **This gear ratio is separate from the motor's internal gearbox.**

**Assembly check:** Route each Smart Camera to its own battery power output, keep steering and wheel motion unobstructed, and verify motor/servo/sensor wiring against the physical robot before energizing. The block diagram does not claim exact connector pin assignments.


## Sensors and perception

[Open the separate source document](docs/sensors-and-perception.md)

### Ports and placement

| Component | Number | Location / function |
|---|---:|---|
| Ultrasonic 2 left | 1 | Port 1; lateral wall distance, 7 cm high |
| Ultrasonic 2 front | 1 | Port 2; front-wall / turn detection, 6.7 cm high |
| Ultrasonic 2 right | 1 | Port 3; lateral wall distance, 7 cm high |
| Quad RGB line sensor | 1 | Near floor (~1 mm clearance), counts blue floor-line markings |
| Smart Camera left-facing | 1 | 45° down from horizontal, obstacle perception |
| Smart Camera right-facing | 1 | 45° down from horizontal, obstacle perception |
| CyberPi IMU | 1 | Controller installed at 30° tilt; heading/turn sensing |

Both cameras are mounted at **the same height and equal inclination** but exactly opposite directions. The team's selection concept is use the corresponding camera depending on track direction. Latest supplied V6 source uses camera identifiers 1 or 2 and `cam_side` right/left; exact actual sensor recognition and switching remain unvalidated.

The ultrasonic sensors were moved forward and their mounting angles were experimented with during V3 (not V2); the later V4 sensor arrangement provides front/left/right sensing. The RGB sensor's blue lines are read through a black-line state in the program; a five-second debounce appears in the current V6 paste.

The camera units have their **own separate 3.7 V, 950 mAh batteries**. See [power system](docs/electrical-and-power.md).

### Measured calibration discussion
The CyberPi chassis is physically tilted 30°. The team tested 90° turns with correction angles 25° through 35° in 1° increments, 10 repeats per angle except 13 at 30°: **113 total turns**. Best observed setting was 30°, with approximate ±1.75° heading deviation vs roughly ±15° without correction, an approximately **88.3% reduction in reported error magnitude**. The source now uses `TILT=math.radians(29)`; unlike the best-setting claim, that current 29° setting has not been separately reported as achieving ±1.75°.


## Challenge strategy and implementation status

[Open the separate source document](docs/challenge-strategies.md)

### Open Challenge
Intended software sequence: detect open direction from side ultrasonic sensors; turn with gyroscope feedback on front-wall approach; wall-follow with five-band steering; count floor lines through Quad RGB; stop after 12 markings and finish maneuver. The team has reported successful real Open Challenge operation, with a best remembered time of **1:33**, and supplied an anticlockwise video. The newest V6 development paste still contains software issues; see [code notes](code/README.md).

![Open navigation](hardware/diagrams/open-navigation.png)

### Obstacle Challenge — unfinished integration
Two opposing Smart Cameras point left/right and downward 45°, camera 1 and camera 2 intended for opposite travel directions. A color recognition trigger is intended to stop the robot, reverse ~14 cm, initiate a preset multi-turn gyroscope sequence, move ~13 cm, and resume wall-following at a closer target (~17.5–19.5 cm). The team reports color-triggered turning occurs, but wheel slide during braking produces heading errors and prevents reliable completion. **Obstacle challenge remains a development deadlock, not a completed run.**

![Obstacle sequence](hardware/diagrams/obstacle-navigation.png)

The planned start logic would distinguish a parking start via front-ultrasonic wall readings and choose obstacle mode automatically. **That classifier is not implemented in the latest pasted V6 code.** Autonomous parking is also not implemented.


## Testing and design decisions

[Open the separate source document](docs/testing-and-decisions.md)

### Open Challenge: actual reported results
- Official-sized track/arena according to team; trials over development included approximately **40–50 runs**.
- Best recalled three-lap time: **1 minute 33 seconds**, counterclockwise recording included in this repository.
- Team reports Open Challenge working successfully after addressing earlier toppling, wall drift and blue-line double counts. No exhaustive per-run raw data has been provided, so do not infer a precise measured final failure rate.
- The attached Open video is **counterclockwise only**; it is not evidence of a completed clockwise run.

### Gyro study: 113 physical test turns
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

### Steering and motor speed
- Steering commands tested: **10°, 20°, 30°, 40°**. Decreasing steering angle was observed to reduce risk of wobble and tipping; 30° was the selected balance between tight turning and stability; no tipping observed at selected setting in the tests described.
- Motor settings tested: **30, 35, 40, 45, 50, 55, 60, 65, 70 RPM**. The team described higher-speed wobble and falls beyond 50 RPM, roughly worsening by 10 percentage points per additional 5 RPM; there are **no retained per-speed attempt counts or trial-level logs** to calculate actual incidence.
- Chosen physical operating target: **50 RPM at 30°**. The new unvalidated V6 paste nevertheless sets `spd=40` during wall following, with `forward(50)` commands during turns. The discrepancy is recorded, not hidden.

![Qualitative steering-risk trend](hardware/diagrams/steering-risk-qualitative.png)

![Illustrative speed model](hardware/diagrams/speed-stability-illustrative.png)

*Figures are explanatory illustrations of reported qualitative/approximate trends, **not measured success-rate charts**. No fabricated run counts or instrument readings are claimed.*

### Other mechanical tests and iterations
- Front tire thicknesses were tried by trial and error; too-thick rubber increased traction and created jerky turning.
- Rear metal stabilizer (~200 g) was added after observed toppling in sharp turns, with an approximate improvement from unstable above ~2 km/h to reported stable maneuvering around ~4 km/h. These speed figures are approximate team reports, not controlled instrumented measurements.
- Coin-stack ballast (~125 g) was fitted into a screwed-in U-joint immediately under the motor. **After ten laps, the team observed no displacement** of the coins. Its independent stability contribution has not been isolated experimentally.
- The major V3 → V4 breakthrough cited by the team is **front steering capability**, not simply a new camera or controller.

### Obstacle Challenge: partial success / current deadlock
- **Reported individual success:** When camera logic detects red/green objects, the robot initiates a turn.
- **Reported failure:** Braking does not provide enough traction and the robot slides; this makes yaw/gyro-based completion of a precisely specified turn inaccurate by a few degrees.
- **Current blockers:** turning accuracy, braking slip, and mBot/CyberPi software/hardware integration limitations.
- **Intended next step:** characterize braking distance and yaw drift on the real arena, test 14 cm reverse / preset turn / 13 cm forward without obstacles, then combine with color identification.
- **No complete, reliably successful three-lap obstacle run has been established.** Autonomous parking is incomplete.

### Historical improvements
- Earlier YFROBOT gear-mesh separation was managed with a rubber-band temporary retention workaround.
- V1 → V2 changes were removal of the foam front bumper and repositioning the AI camera. Moving the ultrasonic sensors forward and experimenting with their mounting angles occurred in V3.
- National V3 steering limitations drove the custom Makeblock V4 frame and directly mounted rigid two-wheel servo steering.

### Evidence boundaries
Team statements and photographs are firsthand descriptions. Calculations are explicitly labeled theoretical. Interpolated trend figures are illustrative. No nonexistent lab notebook, per-run statistics, or completed obstacle tests are asserted.


## Build steps and component checklist

[Open the separate source document](docs/build-and-components.md)

Use the [photo-backed proposed assembly guide](docs/Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf) together with the final [dimensions](docs/mechanical-design.md) and [electrical block diagram](docs/electrical-and-power.md).

### Hardware inventory
| Component | Quantity | Comment |
|---|---:|---|
| Makeblock metal structural beams, V/L brackets and mast | Assorted | Beam part identifiers and exact lengths not recorded |
| M4 screws, nuts, lock nuts and metal stoppers | Assorted | Main fastening system; exact quantities not counted |
| MS-1.5A servo | 1 | Directly rotates rigid front wheel pair |
| Makeblock 180 Optical Encoder Motor | 1 | Rear drive |
| Shared axle, ~13 cm | 1 | Retained by stoppers |
| Gear wheels | 2 | 66T motor gear and 30T axle gear |
| Front rubber tires | 2 | 6.3 × 1.75 cm |
| Rear rubber tires | 2 | 6.7 × 2 cm |
| mBot2 controller and 3.7V 2500mAh main battery | 1 | Controller tilted 30° |
| Ultrasonic 2 sensors | 3 | Ports 1,2,3 |
| Quad RGB sensor | 1 | Near ground |
| Smart Cameras | **2** | Opposing left/right, both 45° down |
| Smart Camera rechargeable modules 3.7V 950mAh | **2** | Independent power |
| Rear metal stabilizer | 1 | ~200 g |
| Coin stack | 1 | ~125 g in screwed-in U-joint, beneath motor |

### Sequence from separate parts
1. Assemble the narrow Makeblock frame with M4 fasteners and fit the wheel-support stations at a **12.2 cm wheelbase**.
2. Build the **common rigid front-wheel assembly**, connecting it directly to the servo rotating output. Centre servo at 90° and test collision-free ±30° motion.
3. Install the rear 13 cm axle and stoppers. Mount both rear rubber wheels; engage the 66T motor gear with the 30T axle gear, ensuring free rotation and proper mesh.
4. Fit left/right ultrasonic sensors near the front axle, forward ultrasonic ahead of the front axle, and the low Quad RGB sensor. Maintain the measured sensor heights.
5. Mount CyberPi/mBot2 on its physically **30°-tilted** support, centered left-to-right, with suitable cable clearance.
6. Build the rear stabilizer support with **two overlapping V brackets joined at two screw positions**, attached to the top of the motor region. Fit stabilizer at approx. 12 cm floor clearance.
7. Screw the U-joint below the rear motor; press-fit the **125 g coin stack**, check that it cannot interfere with axle/wheels or separate in corners.
8. Build the sensor mast from Makeblock components; mount **two cameras at identical height and 45° downward tilt**, pointing in **exactly opposite directions**.
9. Wire the controller and sensors; connect each camera to **its separate 950mAh battery module**. Organize wires away from moving parts.
10. Compare finished size **25.5 × 20.1 × 27 cm** (maximum width includes stabilizer) and final measured mass **1.4 kg**.
11. Conduct servo-centering, gear-mesh and braking tests with the robot restrained or on a low-risk practice surface before full arena operation.

Exact hidden fastener hole positions and undisclosed beam models are **proposed** in the PDF, not measured component-by-component. Do not treat them as a verified factory assembly drawing.


## Software architecture and V6 audit

[Open the separate source document](code/README.md)

### Revision labels
- `history/WRO26v1.py` through `history/WRO26v5.py`: genuine archived team revisions, retained unchanged.
- [`latest-submitted/WRO26v6.py`](code/latest-submitted/WRO26v6.py): **newest team-supplied development source**, transcribed from the December 2026 message. Python syntax has been parsed, but no CyberPi hardware execution has been performed. **Do not describe this V6 file as a validated competition program.**

### Intended Open Challenge state machine
1. Initialise three ultrasonic sensors: left port 1, front port 2, right port 3.
2. `state_1()` detects which side opens and chooses direction `dir` and opposite wall sensor `oppsensor`.
3. `state_2_alt()` performs a gyroscope-guided cornering turn with a 30° steering command.
4. `state_3_khula()` wall-follows, adjusting steering between ±10°, ±5° and 0° around a 22.5–27.5 cm band.
5. The independent Quad RGB event counts 12 black/blue markings with a 5-second debounce.
6. The source's `khula()` function calls `mbot2.straight(50)` at the finish; this is **not** a verified 5-second forward command.

### Intended Obstacle Challenge
- The two Smart Cameras are physically mirrored, both aimed downward ~45°.
- `band()` chooses camera 1/right for `dir=-1`, or camera 2/left for `dir=1`.
- `state_3_band()` follows a closer 15–22.5 cm wall-distance band; on a camera detection, the plan is stop → reverse 14 cm → `manuever()` → forward 13 cm → resume following.
- Observed issue from team: initial pillar-triggered turns occur, but braking causes sliding, making yaw-derived turns inaccurate. **Reliable completed obstacle avoidance has not been demonstrated.**

### Unresolved implementation issues in supplied V6
1. `@event.is_press("a")` decorates **two** handlers, `on_button_a()` and `line()`; resulting event dispatch requires device testing.
2. The latest `on_button_a()` reads front ultrasonic port 2: readings ≥15 cm call `khula()` (Open); lower readings call `band()` (Obstacle). The team reports the selector worked in a physical test.
3. `band()` omits `state_1()` and starts with `oppsensor=0`, which is not one of the documented sensor ports. `dir` defaults to -1, bypassing automatic selection until `state_1()` runs.
4. Requested **Open vs Obstacle automatic selection from front ultrasonic** is not implemented in this paste.
5. User-reported best calibration is a 30° tilt; new source uses `TILT=math.radians(29)` and `diff / cos(TILT)`, which is **not identical** to the previous roll/yaw mixing formula. Its actual accuracy needs checking.
6. `spd=40` in this source, but active turning commands use `forward(50)`; reported experimentally preferred speed is 50 RPM. Units of `mbot2.forward(...)` are not independently verified here.
7. The gyro-controlled `while` loops have no timeout and can potentially block if signs or sensor readings are unexpected.
8. The detection call uses `detect_sign_location(...)` after `set_mode("color", cam)`; compatibility with the specific firmware/mode requires verification.
9. The line counter's `time.sleep(5)` blocks that handler for 5 seconds. A **five-second finishing drive** is a team statement, not verified in this code.
10. No completed autonomous parking procedure is present.

### Interpretation
The repository records actual progress, including unresolved bugs. The Open Challenge test observations are team-reported separately; they should **not** be attributed to successful execution of this untested V6 source.

![Open Challenge flowchart](hardware/diagrams/open-navigation.png)

![Obstacle Challenge development flowchart](hardware/diagrams/obstacle-navigation.png)


## Program flowcharts

[Open the separate source document](code/flowcharts.md)

These diagrams are stored as independent PNG files to prevent GitHub's Mermaid layout from clipping the edges. The `.dot` source files next to each image can be edited and re-rendered with Graphviz.

### Open Challenge intended control flow

![Open Challenge state machine](hardware/diagrams/open-navigation.png)

### Obstacle Challenge development flow

![Obstacle Challenge intended pipeline](hardware/diagrams/obstacle-navigation.png)

**Evidence status:** Open navigation has been tested in historical versions. The latest V6 paste remains unvalidated; full obstacle navigation and parking are incomplete.


## Verification and evidence policy

| Evidence type | Treatment in this repository |
|---|---|
| Final hardware dimensions and 1,400 g mass | Team-reported physical measurements |
| 113 gyroscope calibration turns | Team-reported testing; individual readings unavailable |
| 30–70 RPM / steering-angle trials | Tested configurations and observations reported by team |
| Speed-instability graph | Illustrative trend, not recorded per-run probabilities |
| 125 g coin-stack retention | Reported no movement after ten laps |
| Open Challenge | Team-tested; example video shows counterclockwise operation |
| Obstacle Challenge | Partially implemented; reliable completed run not established |
| V6 control values | Transcribed from latest supplied program (29° tilt, `spd=40`) |
| Screw-hole assignments | Proposed assembly guidance where exact holes cannot be confirmed |

### Before attempting a build or running software

The proposed assembly PDF is a reconstruction aid, not a verified kit-level CAD plan. Inspect actual Makeblock hole spacing, steering clearance, fastener lengths, and wiring before powering motors. Review the latest V6 file before operating: duplicate button handlers, obstacle-state initialization and unbounded waits still warrant review; the mode selector itself has been restored.


## December 2026 V6 source audit — read before using the code

The combined V6 program is in [`code/latest-submitted/WRO26v6.py`](code/latest-submitted/WRO26v6.py). See the detailed [function-by-function audit](code/latest-submitted/V6_SOURCE_AUDIT.md). This is the **current program as supplied**, not a certified working release.

- Source uses `spd = 40` for wall-following, 29° `TILT`, and ±30° corner steering commands.
- Although team testing selected 50 RPM and a 30° gyro compensation as preferred settings, these values **do not override the actual code**.
- **Current V6 startup:** button A dispatches to `khula()` at front ultrasonic readings ≥15 cm and `band()` below 15 cm. The team reports successful physical selection testing; two button-A decorators and uninitialized obstacle navigation state still need verification.
- Two event handlers share button A; obstacle operation remains unfinished. The newly restored selector was reportedly physically tested and works, but complete obstacle-course behavior has not been validated.
- The five-second sleep occurs **between floor-line counts**; it is not a coded five-second drive after the last line. The finish uses `mbot2.straight(50)`.

These issues are disclosed to keep the robot report reproducible and code-faithful.


## December 2026 — supplementary verified team responses

- **Main battery:** integrated mBot2 shield battery, USB-C charging, roughly **one hour** of operation (team estimate). No reported resets or serious power dropout.
- **Power modules:** two independent camera batteries, each **3.515 Wh nominal**. A **5 V / 1.5 A output rating** is a supply limit, not the camera current draw; no measured camera runtime is available.
- **Ultrasonic wiring:** three ultrasonic modules interconnected/daisy-chained through Makeblock I2C cables, with one upstream link to the controller, not three independent home-run cables. Older faulty sensors were replaced; the team did not perform ruler-based error calibration.
- **Cameras:** opposite-facing at matching height and **45° down** after camera-angle field-of-view trials; both were trained using real red and green WRO pillars.
- **Obstacle turn issue:** approximately **1 cm** extra braking travel and around **5°** extra rotation were observed; latest stop-and-turn outcomes reported **greater than 93° and less than 110°** for nominal 90° commands. This replaces any suggestion that ±1.75° is the present obstacle-turn accuracy. The earlier 113-turn calibration study is a separate experiment.
- **Coin ballast:** the under-motor **125 g** coin stack reportedly reduced erroneous turn angle by roughly **1°**, with no displacement after ten laps. This is a rough observation, not a controlled statistical effect.
- **Robot evidence:** successful individual camera recognition and at least one avoidance maneuver were team-reported; a full complete Obstacle Challenge run was not established.
- **Code-first caveat:** latest V6 contains a reachable front-ultrasonic automatic mode dispatcher and the team reports it tested successfully. Duplicate button-A handlers and obstacle-mode state dependencies remain; do not infer that the complete Obstacle Challenge is validated.
- **Team & development:** shared programming, largest code contribution from **Ziyad**; physical progression **June V1 → July V2 → August–September V3 → October–December V4**. The team reports a live GitHub repository with historical commits and successful full rebuilds; commit IDs were not supplied.

![Team KGS Downforce — original team photograph](media/team.jpeg)

See [December verification: batteries and sensors](docs/research/15-december-verification-batteries-sensors-and-camera-validation.md), [obstacle heading and braking](docs/research/16-december-verification-obstacle-braking-heading-and-working-demonstrations.md), and [reproducibility and team history](docs/research/17-reproducibility-team-roles-schedule-and-judging-evidence.md).
