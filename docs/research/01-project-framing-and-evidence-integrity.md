# Project overview and engineering objectives

## Mission and competition context

Team KGS Downforce developed an autonomous vehicle for WRO Future Engineers 2026 through four hardware versions. The team refined steering, gearing, sensor positioning and control logic to achieve repeated three-lap Open Challenge navigation. The custom V4 chassis uses a rigid front-wheel steering assembly, centrally mounted rear drivetrain, ultrasonic wall sensing, a floor-line sensor and two opposite-facing Smart Cameras. Obstacle Challenge development has focused on color detection, controlled reversing, turning accuracy and recovery following braking.

## Engineering objectives and constraints

The vehicle must fit within a competition environment, traverse repeated corners, maintain clearance from walls, detect floor markers, avoid unwanted wall contact, and ultimately negotiate colored obstacles. These demands create competing mechanical and control requirements: tight turns versus tipping resistance, speed versus reliable braking, greater sensing coverage versus mass and power requirements, and code sophistication versus dependable startup and execution paths.

## Engineering calculation method

The project combines physical dimensions, observed driving behavior and calculations to explain design decisions. For example, the 66-tooth motor gear and 30-tooth axle gear produce a 2.2:1 external speed ratio. Tire diameter, wheelbase and steering geometry are then used to analyze speed and turning trade-offs. Gyroscope experiments compare correction angles against repeatable 90-degree targets, while motor-speed and steering experiments inform the selected driving configuration.
