# Evidence and source-of-truth matrix

| Claim | Support | Confidence/limit |
|---|---|---|
| Final mass 1,400 g | Most recent team report | Not independently weighed by this document |
| Final dimensions 25.5 × 20.1 × 27 cm | Team measurements | Width includes stabilizer |
| Two opposite Smart Cameras, 45° down | Team report and final robot photos | Role mapping in current code not fully operational |
| 125 g coins under motor, U-joint screwed | Team report and robot photos | Reported stationary after 10 laps |
| Gear pair 66T/30T | Team counted teeth | Ideal 2.2:1 external speed increase |
| 113 gyro turns 25°–35° | Team trial counts | Raw angle-by-angle readings not provided |
| ±1.75° gyro at 30° | Approximate team observation | Not a computed statistical confidence interval |
| V6 TILT = 29° | WRO26v6.py | Authoritative for latest code |
| V6 spd = 40 | WRO26v6.py | API motor command, not measured axle RPM |
| Preferred 50/30° | Team experiment recollection | V6 uses 40 for wall following |
| Open Challenge fastest ~1:33 | Team recalled timing | Video only shows counterclockwise sample |
| Obstacle recognition triggers turning | Team partial tests | No complete Obstacle Challenge event run validated |
| Automatic challenge selection | Team planned behavior | Missing from current V6 |
| Parking | Proposed future capability | Not implemented |
| Exact concealed Makeblock holes | Reconstructed in build guide | Proposed, not measured |

## Source policy

Current behavior follows the latest V6 code even when a remembered plan differs. Historical tests follow team reports and are tagged as such. Physical geometry follows the latest team measurements. Diagrams may be illustrative and are not substitutes for measured run logs.
