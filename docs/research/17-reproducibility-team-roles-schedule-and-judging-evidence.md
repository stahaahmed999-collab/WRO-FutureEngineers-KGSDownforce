# Reproducibility, team roles, schedule and judging evidence

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Documented development timeline

The team reports that V1 was built around June 2026, V2 around July, V3 through August and September and used at Nationals, and V4 was assembled and refined during October, November and December. These are approximate team-reported development months, not commit timestamps. V1-to-V2 changes were foam bumper removal and AI camera relocation. V3 introduced forward and angled ultrasonic sensor placement trials. V4 transitioned to custom Makeblock structural components and a stronger rigid front steering assembly.

## Team roles and shared ownership

The navigation system was developed collaboratively by the team, with Ziyad contributing the largest share of programming. The project includes shared mechanical assembly, sensor replacement, calibration, testing, and debugging work. The exchange coins Ziyad collected at WRO Singapore were later repurposed as rear motor ballast, connecting team experience with a real engineering iteration. The photo file media/team.jpeg preserves team photographic evidence and is embedded in the updated README and journal atlas.

## Physical reconstruction status

The builders confirm having successfully disassembled and reassembled the finished V4 robot. This is stronger evidence for practical assembly reproducibility than a hypothetical reconstruction alone. The coach maintains a large inventory of Makeblock structural pieces, which the team selected as needed, so the exact commercial beam stock-keeping units were not recorded. Most joints use M4 screws, nuts and locknuts where necessary; the front steering unit is directly servo-coupled, rear axle is restrained with stoppers, and the rear stabilizer uses two overlapped V-shaped brackets with two main screws.

## Repository and revision history

The team reports that a live GitHub repository exists, is being updated frequently and already contains meaningful historical commits. This assertion is based on team reporting: no GitHub URL or actual commit log was supplied for independent checking. The repository also preserves numbered source files WRO26v1.py through WRO26v6.py and mBlock project files. These are useful version evidence but do not, alone, establish the published commit chronology.

## Testing chronology and experimental reasoning

Speed and turning were optimized together: 10° and 20° steering took too wide a turning radius while 40° was less stable. Controller speed settings 30–45 offered no practical gain over faster successful settings; higher-than-50 settings increasingly wobbled or slipped. Fifty and thirty degrees were selected historically as a preferred trade-off. Gyroscope angles were read on the CyberPi screen from a diagnostic display, not measured using a separate protractor. No raw per-trial tables survive, so exact per-setting success rates remain unavailable.

## Judge-ready reproducibility evidence index

A reviewer can follow the README to the version timeline and V1/V2/V3 photos; to V4 six-view photographs and the team photo; to the full mechanical blueprint and proposed screw-by-screw build guide; to code revisions, latest V6 source and specific audit; to diagrams of three power domains and sensing/control states; to the original Open Challenge footage; and to the engineering journal evidence matrix. Each claim should cite whether it is source-code-derived, based on team observation, a direct measurement, a calculation or future work.

## Final evidence limitations and priority

The most valuable remaining validation would be video evidence of the team-reported successful button-A selector test, a real GitHub history link, raw current measurements from cameras, camera detection trial logs, paired before/after braking measurements and a full obstacle event video. Their absence does not erase the existing engineering work. It does, however, prevent treating recalled results as precision statistics or asserting that the pasted V6 is a completely reproducible final competition release.
