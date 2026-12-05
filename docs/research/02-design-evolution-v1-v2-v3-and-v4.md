# Design evolution: V1, V2, V3 and V4

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## V1 original YFROBOT platform

The first vehicle used a YFROBOT-based car platform with early steering and obstacle-sensing experiments. It established a working framework for packaging the processor, sensors, drivetrain, and camera. The initial foam bumper occupied valuable front clearance. Keeping this early stage in the history matters because it shows how the team learned the physical limitations of an off-the-shelf chassis before constructing a new one.

## V2: bumper and camera, not angled ultrasonic mounts

The V1-to-V2 modification removed the foam front bumper and relocated the AI camera. The removal increased usable front clearance, while the camera repositioning altered its viewing region and line of sight. The team has explicitly corrected the chronology: moving ultrasonic sensors forward and experimenting with their mounting angles did NOT occur as the principal V1-to-V2 change. A credible engineering log should identify that correction clearly wherever the versions are compared.

## V3: forward/angled ultrasonic experiments at Nationals

In V3, the team moved ultrasonic sensors forward and tested angled orientations to obtain earlier perception of boundaries and turns. V3 remained based on the prebuilt YFROBOT chassis and competed at Nationals. Earlier Ackermann-like steering geometry limited steering authority; sensor field-of-view experiments were an attempt to make detection and corner timing more reliable within the existing mechanics. The team subsequently returned the side ultrasonics to perpendicular orientation for V4.

## V4: custom Makeblock architecture

V4 replaced the previous chassis with a Makeblock-based frame assembled from available beams, brackets, a central rigid steering front assembly, one motor driving a shared rear axle, a pair of external gears, three ultrasonic sensors, a near-floor Quad RGB line sensor, a tilted CyberPi/mBot2 controller, and two independently powered Smart Cameras. The most important improvement identified by the team was turning: higher steering authority enabled the car to negotiate tight corners more confidently.

## Iteration beyond steering

The team also adjusted rubber tire width, added a rear stabilizer, and finally installed a tightly fitted stack of exchange coins beneath the motor as additional ballast. The cameras were expanded from one to two, mounted at the same height and the same 45-degree downward angle, facing left and right. These choices address distinct system needs: grip versus cornering resistance, lateral stability versus acceleration, and wider obstacle-camera coverage versus energy and mass requirements.

## Revision control practice

Version labels refer to physical designs, while Python v1–v6 labels refer to software revisions; they are not one-to-one mappings. The final photographs establish what the current V4 physically looks like. The latest submitted Python script establishes the current code statements. Historical test outcomes are separately reported by the team and must not be treated as proof that every path in today’s V6 code is reachable.
