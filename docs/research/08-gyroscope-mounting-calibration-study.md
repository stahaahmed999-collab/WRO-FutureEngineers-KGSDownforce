# Gyroscope: mounting calibration study

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Why compensation was needed

The CyberPi unit is not level: the team physically measured approximately 30° of mounting tilt. Raw yaw therefore did not correspond sufficiently accurately to horizontal vehicle heading in earlier tests. The team reported approximately ±15° discrepancy on 90° turns without correction. These are approximate observations, not an export of every raw sensor sample.

## Experiment design and sample counts

The team states it tested correction settings at every integer degree from 25° to 35° inclusive. For every alternative angle, it performed ten commanded 90° turns; for 30°, thirteen turns. Therefore N = 10×10 + 13 = 113 reported turns across eleven settings. The user confirmed that the 29° and 31° settings performed better than farther settings such as 25° and 35°.

## Results and interpretation

The best reported setting was 30°, giving approximate heading error within ±1.75° and similar behavior left and right. Comparing representative magnitudes 15° and 1.75° gives (15 − 1.75) / 15 × 100 = 88.33% lower reported error magnitude. This percentage is derived from approximate bounds, not a statistical reduction in RMSE or a confidence interval. The ten non-optimal setting error datasets were not supplied; they must not be reconstructed as if measured.

## Current code uses 29°, not 30°

The newest V6 declares TILT = math.radians(29). Its corr_yaw() subtracts a stored yaw reference, wraps a value beyond ±180°, and returns diff / cos(TILT). It does not implement the prior roll-and-yaw mixture yaw*cos(TILT) + roll*sin(TILT). This matters: the experimental preference and the currently compiled formula are different artifacts. The script is authoritative about the installed formula, while team testimony is authoritative about the historical experiment.

## What remains to validate

A future reproducibility test would log commanded turn direction, correction angle, start heading, end heading, measured target discrepancy and whether slip occurred. To compute mean absolute error, compare |observed−90°| across actual runs. To compute precision, retain individual observations and calculate spread, rather than reporting an ungrounded ± value as a confidence interval.

## Slip versus sensor correction

A gyroscope correction can compensate orientation interpretation but cannot prevent actual physical slide after braking. When tires skid, the heading physically changes, and the next turn begins from a state different from the intended one. This is why the Obstacle Challenge remains blocked even though the gyro correction experiment was encouraging.
