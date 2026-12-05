# Open Challenge implementation and evidence

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Reported outcome and video scope

The team reports approximately 40–50 Open Challenge test runs during development, an estimated success rate around 95%, and a remembered fastest three-lap time of 1 minute 33 seconds. Earlier performance was reported near 70% before software refinement. These are approximate recollections, not a preserved per-run dataset. The demonstration video shows counterclockwise travel, so the repository makes no claim to contain filmed clockwise proof.

## Intended high-level Open control

The code defines state_1() to establish a direction and choose side sensors; state_2_alt() for gyro-gated corners; and state_3_khula() to maintain wall distance using discrete steering bands. khula() would call state_1() and then alternate cornering and straight wall-following until 12 line markings have been counted. This architecture is consistent with the team’s description of a three-lap Open Challenge.

## Wall-following thresholds from code

In the Open tracking function, side range below 22.5 commands 10° correction toward one side; 22.5–25 commands 5°; 25–27.5 commands neutral; 27.5–30 commands 5° the other direction; larger measurements command 10° the other direction. Steering updates occur every 0.05 s in the loop. The chosen side sensor is oppsensor, assigned inside state_1() once the side opening is detected.

## Line counting logic

A second button-A event handler continuously monitors the Quad RGB sensor’s get_line_sta value, waiting for departure from and return to a zero state before incrementing sublevel. It sleeps five seconds after each count, functioning as a cooldown. It does not store timestamps or support error correction for missed markings, and the count variable is not a retained measurement log.

## Source-specific launch-path caveat

The current V6 file defines khula() but never invokes it from @event.start or a button. on_button_a() calls state_2_alt(), then return, leaving band() unreachable. A second @event.is_press("a") handler is defined for line counting. Thus the full Open algorithm exists in source, but the current pasted file does not itself demonstrate a launch path for complete Open travel. The historic physical success report and the present source’s call graph remain separate forms of evidence.

## What a finish command means

At sublevel >= 12, the Open loop issues mbot2.straight(50) and returns. The same function is used in obstacle mode. This is not an explicit 5-second finishing timer, so describing it as exactly five seconds would be incorrect without checking the vendor method’s API semantics.

## Failure-to-improvement narrative

The team reported earlier instances of false ultrasonic triggering, gradual side drift, double-counted blue line markings, and vehicle toppling. Development addressed these issues through sensor orientation, steering command limitation, speed tuning and line-event cooldown. The detailed tests were mostly observed rather than logged, so the improvement is reported qualitatively and with approximate aggregate outcomes only.
