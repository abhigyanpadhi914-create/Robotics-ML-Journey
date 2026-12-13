"""Day 01: Python basics for Machine Learning and Robotics."""


def main() -> None:
    """Display robot status details using basic Python data types."""
    # Store robot telemetry values using suitable primitive types
    robot_name = "TARS"
    battery_percent = 80
    battery_voltage = 12.2
    sensor_count = 4
    obstacle_detected = False

    # Print formatted robot telemetry and verify data types
    print("=== Robot Status Display ===")
    print("Robot Name        :", robot_name, f"({type(robot_name).__name__})")
    print("Battery Percentage:", battery_percent, "%", f"({type(battery_percent).__name__})")
    print("Battery Voltage   :", battery_voltage, "V", f"({type(battery_voltage).__name__})")
    print("Number of Sensors :", sensor_count, f"({type(sensor_count).__name__})")
    print("Obstacle Detected :", obstacle_detected, f"({type(obstacle_detected).__name__})")


if __name__ == "__main__":
    main()
