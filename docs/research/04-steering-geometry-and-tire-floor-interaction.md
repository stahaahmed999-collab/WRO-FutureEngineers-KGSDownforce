# Steering geometry and tire–floor interaction

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Rigid front steering assembly

Both front wheels form one rigid steerable unit driven directly by a central Makeblock MS-1.5A servo. This is not an Ackermann linkage and should never be illustrated as independently articulated front knuckles. The servo neutral command is 90°, and the current code uses ±30° commands for corners, plus smaller ±5° and ±10° corrections in wall-following. The hardware can operate near ±40° but interference with the Quad RGB sensor occurs around ±50°.

## Servo-to-axle spacing

The team measured approximately 4.6 cm from the servo shaft to the front-wheel axle with wheels straight. Servo center height was reported near 4 cm. The combination of direct steering and forward sensor placement increases maneuverability, but aggressive commands may cause front tire scrub because the two rubber front wheels are rigidly coupled in angle.

## Turning geometry is not steering angle

A steering command of 30° is a servo offset, not a measured turning radius. An idealized single-track bicycle model gives turn radius R ≈ wheelbase / tan(delta) = 12.2/tan(30°) ≈ 21.1 cm, but the assumptions fail for a rigidly rotating front axle, finite tire width, slip, and actual servo geometry. This value is an explanatory geometric estimate only, not a measured path radius.

## Reason for tire experimentation

The team tried rubber tire widths and observed that thick tires could increase steering resistance, jerkiness, and wobbling, particularly at the front. The selected tires balance available traction with manageable friction while rotating the rigid front steering unit. Tires were therefore chosen experimentally rather than by the simplistic rule that thicker is always better.

## Steering trials and selection

The team reports testing nominal steering commands of 10°, 20°, 30°, and 40°, observing a generally lower tendency to wobble or topple as commands became less aggressive. At the selected 30° setting, no tipping was observed during the reported trials. Exact number of steering trials at each setting was not supplied. The journal must not claim a numerical failure percentage at each angle.

## How speed compounds steering risk

For motion around a path of radius r, lateral acceleration is a = v²/r. At unchanged r, a 20% speed increase implies a factor of 1.2² = 1.44 in lateral acceleration. The equation explains why modest speed increases can noticeably stress stability, but without measured speeds and radii it cannot quantify V4’s actual peak lateral acceleration.
