# Evidence matrix and future test plans

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Evidence matrix design

A strong repository allows every important claim to be traced to at least one source class: code excerpt, team photograph, trial recollection, video, calculated equation or explicit design proposal. A concrete example is the 66:30 gear ratio, derived from a team-reported tooth count and independently calculable, whereas the 95% Open success estimate is based on a rough recollection with no run-by-run archive.

## Suggested raw gyro test log

For each run, record correction setting, rotation direction, start heading, target 90°, observed end heading, overshoot or undershoot, physical slip, timestamp, and firmware version. Retain exact readings if obtained; do not reconstruct past samples. Use a separate pre- and post-adjustment calibration table to compare measurement quality.

## Suggested speed and steering matrix

Use nine motor commands by four steering commands only if physically feasible, recording each actually performed combination. For each run log success/fail, wobbles, wheel lift, wall contact, lap time and battery condition. Compute failure rate from actual failures divided by actual trials and report trial counts alongside rates. Record stopping distance following braking because slide is relevant to both Open and Obstacle tasks.

## Suggested obstacle unit tests

Make a one-pillar course with measured start-to-obstacle distance. Test the camera’s left/right field independently, color identity, latency to first detection, motor stopping displacement, yaw drift after brake, steering detour clearance, and wall-tracking recovery. Count success only when the complete maneuver is finished without contact; partial detection is useful progress but not completion.

## Evidence gaps to preserve

The strongest remaining evidence gaps are original statistical logs, verified executable entry point for the working Open runs, on-robot validation of the latest V6 script, camera color-ID calibration, exact M4 fastener counts, isolated ballast performance, and a full obstacle demonstration. These gaps do not invalidate the documented work; transparency makes clear what should be tested next.

## Summary and engineering learning

The project illustrates iterative optimization of a real robot where mechanical and software subsystems are tightly coupled. A more powerful steering mechanism created new tire-friction constraints; a faster drivetrain created tipping and slip concerns; a tilted controller required calibration; multiple cameras increased power-domain complexity; and a functional obstacle plan exposed braking and control-path limitations. The important deliverable is traceable reasoning and reproducible next steps.
