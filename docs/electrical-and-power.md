# Power system — three independent battery sources
[← README](../README.md)

The final V4 has **three separate rechargeable lithium batteries**, not the single-source architecture described in an older documentation revision.

![Three-battery electrical block diagram](../hardware/diagrams/power-3-batteries.png)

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


## Extended technical explanation and sources

- [Power Architecture And Electrical Integration](research/07-power-architecture-and-electrical-integration.md)
- [Sensors Placement And Measurement Limitations](research/06-sensors-placement-and-measurement-limitations.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
