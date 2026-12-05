# Experimental methods and further development

## Engineering test organization

The team combined physical measurements with repeated practical tests. The 66:30 gearing, 12.2 cm wheelbase, 30-degree steering setting and gyro mounting offset underpin the mechanical and control comparisons. Video footage, robot photographs, code revisions and flowcharts accompany the development narrative.

## Suggested raw gyro test log

For each run, record correction setting, rotation direction, start heading, target 90°, observed end heading, overshoot or undershoot, physical slip, timestamp, and firmware version. Retain exact readings if obtained; keep direct readings for comparisons. Use a separate pre- and post-adjustment calibration table to compare measurement quality.

## Suggested speed and steering matrix

Use nine motor commands by four steering commands only if physically feasible, recording each actually performed combination. For each run log success/fail, wobbles, wheel lift, wall contact, lap time and battery condition. Compute failure rate from actual failures divided by actual trials and report trial counts alongside rates. Record stopping distance following braking because slide is relevant to both Open and Obstacle tasks.

## Suggested obstacle unit tests

Make a one-pillar course with measured start-to-obstacle distance. Test the camera’s left/right field independently, color identity, latency to first detection, motor stopping displacement, yaw drift after brake, steering detour clearance, and wall-tracking recovery. Count success only when the complete maneuver is finished without contact; partial detection is useful progress but not completion.

## Next stage of testing

Further testing can focus on camera-trigger reliability, braking distance, residual yaw after a stop, obstacle clearance and return to wall following. Logging these quantities alongside program revisions will support subsequent control refinements.

## Summary and engineering learning

The project illustrates iterative optimization of a real robot where mechanical and software subsystems are tightly coupled. A more powerful steering mechanism created new tire-friction constraints; a faster drivetrain created tipping and slip concerns; a tilted controller required calibration; multiple cameras increased power-domain complexity; and a functional obstacle plan exposed braking and control-path limitations. These findings guide the next mechanical and control refinements.
