# Challenge navigation: implemented and planned
[← README](../README.md)

## Open Challenge
Intended software sequence: detect open direction from side ultrasonic sensors; turn with gyroscope feedback on front-wall approach; wall-follow with five-band steering; count floor lines through Quad RGB; stop after 12 markings and finish maneuver. The team has reported successful real Open Challenge operation, with a best remembered time of **1:33**, and supplied an anticlockwise video. The newest V6 development paste still contains software issues; see [code notes](../code/README.md).

![Open navigation](../hardware/diagrams/open-navigation.png)

## Obstacle Challenge — unfinished integration
Two opposing Smart Cameras point left/right and downward 45°, camera 1 and camera 2 intended for opposite travel directions. A color recognition trigger is intended to stop the robot, reverse ~14 cm, initiate a preset multi-turn gyroscope sequence, move ~13 cm, and resume wall-following at a closer target (~17.5–19.5 cm). The team reports color-triggered turning occurs, but wheel slide during braking produces heading errors and prevents reliable completion. **Obstacle challenge remains a development deadlock, not a completed run.**

![Obstacle sequence](../hardware/diagrams/obstacle-navigation.png)

The planned start logic would distinguish a parking start via front-ultrasonic wall readings and choose obstacle mode automatically. **That classifier is not implemented in the latest pasted V6 code.** Autonomous parking is also not implemented.


## Extended technical explanation and sources

- [Open Challenge Implementation And Evidence](research/10-open-challenge-implementation-and-evidence.md)
- [Obstacle Challenge Implemented Pieces And Deadlock](research/11-obstacle-challenge-implemented-pieces-and-deadlock.md)
- [Code History State Machine And Source Audit](research/12-code-history-state-machine-and-source-audit.md)

See also the [Evidence matrix](EVIDENCE_MATRIX.md). The detailed studies are expanded from the original chapter without changing the team-provided measurements.
