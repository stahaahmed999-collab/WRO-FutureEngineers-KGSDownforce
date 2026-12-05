> **Final revision correction (December 2026):** The current V4 robot is 1,400 g, 27 cm tall with two opposing cameras, and three battery sources. Earlier interim values in historical comparisons describe earlier build states, not the final robot.

# 2. Robot Evolution — From V1 to V4

[← Main README](../README.md)

## Why our robot changed

Physical versions V1–V3 used a YFROBOT car-type steering chassis. These experiments gave the team a foundation in control and sensor positioning. **V3 was the robot used at Nationals.** Following Nationals, the team concluded that the platform's width and turning radius were limiting obstacle navigation, even as software developed. Physical **V4** was therefore designed from Makeblock metal structural components.

## V1 — First YFROBOT-based prototype

The initial vehicle combined a rear-driven axle, servo-based Ackermann steering, mBot2 processing and wall-distance sensing. The main objective was to achieve basic autonomous navigation and understand how the steering system responded to ultrasonic measurements.

<p align="center"><img src="../media/robot_v1/top.jpeg" alt="V1 top" width="320"></p>

*Early mechanical arrangement on the prebuilt chassis.*


*Early drivetrain and underside arrangement.*

## V2 — Foam bumper removal and AI camera relocation

The changes from V1 to V2 were limited to removing the foam front bumper and changing the AI camera position. Removing the foam improved front clearance, while repositioning the camera changed its field of view. The ultrasonic sensor positions and mounting angles were not the main V1-to-V2 modifications.

<p align="center"><img src="../media/robot_v2/top.jpeg" alt="V2 sensor layout" width="320"></p>

*V2: foam bumper removed and AI camera repositioned.*

## V3 — Nationals robot

In V3, the principal sensor-layout modification was moving the ultrasonic sensors forward and experimenting with their mounting angles to improve detection before turns. These sensor-position and angle experiments belong to V3, not V2. V3 retained the prebuilt chassis and was used at Nationals.

<p align="center"><img src="../media/robot_v3/top.jpeg" alt="V3 top view" width="320"></p>


One practical drivetrain problem was separation between a motor gear and an axle gear on the older chassis. Rubber bands were used as a retention workaround to keep them engaged.

<p align="center"><img src="../media/rubberband.jpeg" alt="Rubber-band gear workaround" width="320"></p>

**Our key Nationals lesson:** The YFROBOT platform was too bulky and its turning behavior limited clearance around traffic-sign pillars. The previous AI camera was also reported to update too slowly for obstacle response. These problems were better addressed by mechanical redesign and camera replacement than by tuning steering code alone.

## V4 — Final custom Makeblock vehicle

V4 replaced the prebuilt platform with an adjustable Makeblock beam, bracket and plate construction. This changed the front-wheel steering geometry and gave us more freedom to place the servo, rear drive, controller and sensors. The controller remained close to the center, the Smart Camera was mounted high at the front, and a rigid rear stabilizer was added following sideways tipping at speed.

<table><tr><td width="50%"><img src="../media/robot_v4/view_01.jpg" width="320"><br><em>V4 final robot</em></td><td width="50%"><img src="../media/robot_v4/view_06.jpg" width="320"><br><em>Second view of V4</em></td></tr></table>

### Key differences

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


## Extended technical explanation and sources

- [Design Evolution V1 V2 V3 And V4](research/02-design-evolution-v1-v2-v3-and-v4.md)
- [Project Framing And Evidence Integrity](research/01-project-framing-and-evidence-integrity.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
