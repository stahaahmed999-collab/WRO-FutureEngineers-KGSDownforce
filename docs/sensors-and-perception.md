# Sensors and perception — final dual-camera V4
[← README](../README.md)

## Ports and placement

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

The camera units have their **own separate 3.7 V, 950 mAh batteries**. See [power system](electrical-and-power.md).

## Measured calibration discussion
The CyberPi chassis is physically tilted 30°. The team tested 90° turns with correction angles 25° through 35° in 1° increments, 10 repeats per angle except 13 at 30°: **113 total turns**. Best observed setting was 30°, with approximate ±1.75° heading deviation vs roughly ±15° without correction, an approximately **88.3% reduction in reported error magnitude**. The source now uses `TILT=math.radians(29)`; unlike the best-setting claim, that current 29° setting has not been separately reported as achieving ±1.75°.


## Extended technical explanation and sources

- [Sensors Placement And Measurement Limitations](research/06-sensors-placement-and-measurement-limitations.md)
- [Gyroscope Mounting Calibration Study](research/08-gyroscope-mounting-calibration-study.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
