# Reproducing Downforce V4
[← README](../README.md)

Use the [photo-backed proposed assembly guide](Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf) together with the final [dimensions](mechanical-design.md) and [electrical block diagram](electrical-and-power.md).

## Hardware inventory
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

## Sequence from separate parts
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


## Extended technical explanation and sources

- [Assembly Sequence And Reproduction Verification](research/13-assembly-sequence-and-reproduction-verification.md)
- [Dimensional Model And Mechanical Packaging](research/03-dimensional-model-and-mechanical-packaging.md)
- [Power Architecture And Electrical Integration](research/07-power-architecture-and-electrical-integration.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
