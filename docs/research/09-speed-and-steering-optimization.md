# Speed and steering optimization

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Control variables and search space

The team reports testing nine motor controller settings: 30, 35, 40, 45, 50, 55, 60, 65 and 70, and four steering offsets: 10°, 20°, 30° and 40°. These lists define tested settings, but do not establish that all 9×4 = 36 combinations were run or that a fixed number of trials was performed per combination.

## Observed trade-off

At smaller steering angles the car was less likely to tip, but a turn took more space. At larger settings turning became sharper while wobbling and side tipping were more likely. The team reported no tipping at 30° steering during the relevant selected trials. At motor commands above 50 the team observed increasing instability, describing an approximate ten-percentage-point worsening per 5-setting step; this was an informal estimate rather than a surviving failure-count table.

## Choice of preferred operating point

The team’s reported tested compromise is 50 and 30° because it preserves usable cornering while limiting instability. The newest code, however, sets spd = 40 for wall following and uses 50 on some other segments. These facts must be kept separate. The preferred operating point describes development selection, while the current source describes the exact values in the latest file.

## Theoretical turning-risk relationship

For constant radius r, centrifugal-like inertial loading in the vehicle frame is tied to a=v²/r. Doubling speed quadruples the lateral acceleration in this idealized relation. A crude toppling threshold would depend on gravity, center-of-mass height and available lateral support width; V4’s center of gravity has not been directly measured, so an exact roll threshold cannot be computed from the available dimensions.

## Graphs that do not overclaim

The current repository includes a qualitative steering-risk curve and an illustrative speed-instability plot. Their axes and captions identify them as diagrams based on team observations rather than measured percentages per setting. A future measured plot should use observed number of failures divided by documented trials at each setting, including sample counts and whether trials were independent.

## Selection without fake precision

An engineering journal can make a convincing argument with observed differences, test setting ranges, physical mechanisms, and honest limitations. It does not need falsely exact failure counts. Judge reproducibility is improved when the test procedure and missing measurements are visible, because another team can repeat the study and test the hypothesis.
