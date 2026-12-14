# dw-delivery-sandbox

Small ROS 2 (Humble) workspace used to try the delivery pipeline: a Dev worker fixes an issue, a security gate and
a build/test gate check the change before a person reviews it.

- `src/dw_motion_limits`: speed and acceleration limits for a mobile base (`ament_python`).
- Build and test: `colcon build && colcon test && colcon test-result --verbose`.
