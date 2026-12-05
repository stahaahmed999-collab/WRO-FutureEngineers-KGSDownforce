# V4 Mechanical engineering and repeatable assembly
[← README](../README.md)

## Measured final configuration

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

## Construction

[Download the proposed screw-by-screw photo build manual](Downforce_V4_Complete_Proposed_Screw_by_Screw_Build.pdf). The proposed M4 screw/hole placements are a reproduction plan, not a verified hidden-fastener survey.

The metal structural elements are Makeblock components, including thick long irregularly shaped beams, L/V-brackets, M4 screws, nuts and locking nuts where needed. Exact beam model numbers and screw counts were not established. The front wheels turn as **one rigid assembly mounted directly to the servo**, not Ackermann geometry.

The rear common axle is retained by mechanical stoppers. The large motor gear meshes with the smaller axle/wheel-side gear. At the rear, two overlapping V-shaped brackets have two connecting screws, with the lower part tied into the top motor-mount region; this arrangement secures the rear stabilizer. Verify exact hole positions against the supplied photographs.

The 125 g coin stack was snug-fit into a U-joint under the motor; the U-joint is screwed to the frame. The team observed **no coin movement after ten laps**. The coins were exchanged by teammate Ziyad with WRO participants from other countries at the previous year's Singapore event. No separate controlled stability improvement is claimed for the coins.

## Wheel and gearing calculations
- Gear speed multiplier: 66 / 30 = **2.2 : 1** (external gear stage).
- Rear tire circumference: π × 6.7 cm ≈ **21.05 cm**.
- At a *hypothetical* motor output of 178 RPM, the external drive axle would rotate at 178 × 2.2 ≈ **392 RPM** and ideal ground speed would be 392 × 0.2105 × 60 / 1000 ≈ **4.95 km/h** (ignores losses and slippage; **not an actual measured speed**).
- Lateral acceleration for turning is proportional to squared driving speed: a=v²/r. This explains sensitivity to driving speed, but exact turn radius and traction coefficient are not measured.

![Annotated blueprint](../hardware/diagrams/downforce-v4-annotated-blueprint.png)


## Extended technical explanation and sources

- [Dimensional Model And Mechanical Packaging](research/03-dimensional-model-and-mechanical-packaging.md)
- [Steering Geometry And Tire Floor Interaction](research/04-steering-geometry-and-tire-floor-interaction.md)
- [Drivetrain Gearing And Kinematics](research/05-drivetrain-gearing-and-kinematics.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
