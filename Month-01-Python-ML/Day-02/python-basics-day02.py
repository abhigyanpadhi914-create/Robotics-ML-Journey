"""Day 02: Python typecasting, string slicing, and telemetry string parsing."""


def parse_telemetry_packet(packet: str) -> tuple[str, int, float]:
    """Parse a colon-delimited robot telemetry packet into typed values.

    Expected format: '<robot_name>:<battery_percent>:<distance_cm>'
    """
    parts = packet.strip().split(":")
    if len(parts) != 3:
        raise ValueError(f"Expected 3 fields in telemetry packet, got {len(parts)}: {packet!r}")

    robot_name = parts[0].strip().upper()
    battery_percent = int(parts[1])
    distance_cm = float(parts[2])
    return robot_name, battery_percent, distance_cm


def main() -> None:
    """Demonstrate typecasting and string operations on robot telemetry."""
    # Explicit typecasting between str, int, and float
    raw_voltage = "12.45"
    raw_motor_pwm = "180"
    voltage = float(raw_voltage)
    motor_pwm = int(raw_motor_pwm)

    print("=== Day 02: Typecasting & String Operations ===")
    print("Parsed voltage  :", voltage, f"({type(voltage).__name__})")
    print("Parsed motor PWM:", motor_pwm, f"({type(motor_pwm).__name__})")

    # String slicing and formatting on sensor identifier
    sensor_id = "LIDAR_FRONT_01"
    sensor_type = sensor_id[:5]
    sensor_mount = sensor_id[6:11]
    print("Sensor Type     :", sensor_type)
    print("Sensor Mount    :", sensor_mount.lower())

    # Parse simulated incoming serial packet
    sample_packet = "tars:82:24.75"
    name, battery, distance = parse_telemetry_packet(sample_packet)
    print("Robot           :", name)
    print("Battery         :", f"{battery}%")
    print("Clearance       :", f"{distance:.2f} cm")


if __name__ == "__main__":
    main()
