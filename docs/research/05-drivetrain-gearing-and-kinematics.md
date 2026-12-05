# Drivetrain, gearing and kinematics

> **Evidence convention:** Team-reported observation, measured dimension, current V6 source, calculation and proposed procedure are distinguished throughout.

## Single-motor rear-drive structure

A Makeblock 180 Optical Encoder Motor drives a 66-tooth gear mounted on the left side of the robot. That larger gear meshes with a smaller 30-tooth gear on the rear axle; a common approximately 13 cm metal axle connects the left and right rubber rear tires. The axle is held from moving laterally by stoppers. The gears are positioned to fit within the tire footprint, and their teeth must mesh without binding.

## What the 66:30 pair means

For a 66-tooth driver connected to a 30-tooth driven gear, the ideal output shaft speed ratio is 66/30 = 2.2. Thus omega_axle ≈ 2.2 × omega_motor_output. Correspondingly, ideal axle torque is approximately motor-output torque divided by 2.2, before efficiency and bearing losses. The external pair does not replace the motor’s internal gearbox; the quoted ratio is for the visible external gear stage only.

## Wheel revolution distance

Rear tire diameter 6.7 cm gives nominal circumference C = πD ≈ 21.05 cm per revolution, ignoring compression and sliding. If the gearbox output were actually 178 revolutions/minute as a manufacturer reference, the axle would ideally rotate near 391.6 rpm and surface motion would be near 82.4 m/min or 4.94 km/h. This is a theoretical example, not proof that the robot travelled at that speed on track.

## Motor setpoint is not observed RPM

The current Python source contains spd = 40 and separate forward commands of 15, 30 and 50. The team describes a preferred experimental setting as “50 RPM”, but no tachometer or encoder calibration trace was provided demonstrating what the API number represents in wheel or motor RPM. Documentation therefore calls 40/50 controller command values and reserves physical RPM for independently established rotations/minute.

## Drivetrain integration failure modes

Gear tooth binding can create surges in current or steering disturbance; excess backlash can produce dead travel before axle acceleration; axle shift can reduce engagement; tire slip can erase expected motion; and the motor’s elevated rear placement affects mass distribution. A reproducible check involves slowly spinning the rear wheels by hand with power off, verifying both wheels rotate together, checking lateral stoppers, then checking power-driven travel at a safe speed.
