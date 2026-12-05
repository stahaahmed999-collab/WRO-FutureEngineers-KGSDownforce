# TEAM DOWNFORCE
### WRO Future Engineers 2026 — Engineering Documentation
**Karachi Grammar School · Karachi, Pakistan**

<p align="center"><img src="media/robot_v4/view_01.jpg" alt="Final V4 Makeblock robot" width="550"></p>

Team Downforce documents four physical autonomous-vehicle versions, the final V4 hardware, the actual development journey, code history and current engineering limits. The final V4 is a **custom Makeblock vehicle**, with a front rigid two-wheel steering assembly, single-motor geared rear drive, two mirrored Smart Cameras, three battery sources and rear stabilizing structures. The greatest improvement over V3, as identified by the team, was **turning and steering capability**.

**Evidence status:** Open Challenge was physically tested. Obstacle navigation is **incomplete**: color-triggered turns have been observed, but braking slip and heading errors remain unresolved. Autonomous parking is not implemented. The newest V6 source is an **unverified development revision**, not proof of a completed obstacle run.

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

[`WRO26v6.py`](code/latest-submitted/WRO26v6.py) is the **latest supplied December 2026 code transcription**. It parses as Python but has not been run on mBot hardware. In particular, **duplicate button A handlers**, an unreachable call to `band()`, default `oppsensor=0`, no automatic mode selection, the 29° correction, and `spd=40` despite the 50 RPM optimization need attention. The code is preserved as given to record genuine progress. Details: [Software audit](code/README.md).

## Build from scratch

The [11-page proposed screw-by-screw assembly guide](docs/Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf) includes photographic views and a sequence covering beams, wheels, axle, servo, sensors, mast, motor, stabilizer and wiring. The [updated component/assembly checklist](docs/build-and-components.md) adds the confirmed dual cameras, three batteries and coin ballast. Unverified screw-hole and beam-part identifiers are marked as proposed instead of presented as measured.

## Media and limitations

All real photos are team-provided. The third V4 view was cropped to remove an unrelated foot in the background, without changing the robot. Full-size image flowcharts are included rather than relying on narrow Mermaid diagrams that may clip on mobile GitHub. Video is re-encoded at GitHub-friendly dimensions, with a short GIF preview for inline viewing. Diagrams and analytical plots are labeled as measured, team-reported or illustrative as appropriate.

**Competition outcome claims:** We do not claim obstacle runs, autonomous parking, exact per-trial counts for speed and stability, or calibration error values not recorded by the team.
