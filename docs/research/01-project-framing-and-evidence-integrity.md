# Project framing and evidence integrity

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Mission and competition context

Team KGS Downforce developed an autonomous vehicle for WRO Future Engineers 2026. The project documents progressive design work, not simply a finished robot. The Open Challenge has a reported history of completed physical runs, including automatic stopping after correction of double-counted floor markers. The team describes the on-robot current combined software as functional, although the pasted V6 source does not itself expose the expected startup dispatcher. The Obstacle Challenge combines working pieces of perception and turning with unresolved stopping slip and integrated control. A reader should be able to distinguish what the team built, what it observed, what the currently supplied program can execute, and what remains a proposal.

## Engineering objectives and constraints

The vehicle must fit within a competition environment, traverse repeated corners, maintain clearance from walls, detect floor markers, avoid unwanted wall contact, and ultimately negotiate colored obstacles. These demands create competing mechanical and control requirements: tight turns versus tipping resistance, speed versus reliable braking, greater sensing coverage versus mass and power requirements, and code sophistication versus dependable startup and execution paths.

## How to read the evidence

Every quantitative assertion is tagged conceptually as measured or team-reported, calculated from supplied measurements, source-code-derived, illustrative, or proposed. A team-reported figure is an honest account supplied by the builders rather than a surviving raw data log. Calculations are reproducible but do not establish actual track performance. For example, 66/30 defines a gear-speed ratio, whereas the robot’s actual ground speed depends on motors, tire deformation, battery state, friction, control signals, and slip.

## Current evidence inventory

Evidence preserved in this repository includes images of V1, V2, V3 and the finished two-camera V4; an Open Challenge demonstration video and small inline preview; numbered Python revisions V1–V6 and earlier mBlock files; full-size state-flow diagrams and a three-battery architecture diagram; a proposed illustrated assembly manual; measured geometry provided by the team; qualitative test reports; and a detailed audit of the supplied current code. The footage shows counterclockwise Open Challenge travel, and is not evidence for both travel directions.

## Current limitations

There are no exported run-by-run gyro logs, complete failure-count tables, encoder traces, scope measurements, reliable full Obstacle Challenge runs, or working autonomous parking. The exact screw-hole pattern of obscured components was not measured. Unsupported numerical outcomes must not be inserted to make these gaps appear resolved; instead this documentation supplies reproduction protocols for future measurements.
