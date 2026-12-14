"""Assignment 1 — Robot Battery Safety System."""


def evaluate_battery(battery_percent: int) -> tuple[str, str]:
    """Return battery status label and an appropriate safety warning/message."""
    if battery_percent < 0 or battery_percent > 100:
        raise ValueError("Battery percentage must be between 0 and 100.")

    if battery_percent > 70:
        status = "Excellent"
        warning = "System check passed: Battery level is optimal for full operation."
    elif battery_percent >= 40:
        status = "Good"
        warning = "Notice: Battery is adequate. Monitor power consumption during heavy tasks."
    elif battery_percent >= 20:
        status = "Low"
        warning = "WARNING: Battery is low! Navigate back to the charging station soon."
    else:
        status = "Critical"
        warning = "CRITICAL WARNING: Battery critically low! Stopping motors and entering safe mode."

    return status, warning


def main() -> None:
    """Take battery percentage input, typecast to int, and display status and warning."""
    robot_name = "TARS"
    raw_battery = input("Enter robot battery percentage (0-100): ").strip()

    try:
        battery_percent = int(raw_battery)
        status, warning = evaluate_battery(battery_percent)
    except ValueError as exc:
        print(f"Invalid input ({raw_battery!r}): {exc}")
        return

    print("\n=== Robot Battery Safety System ===")
    print(f"Robot          : {robot_name}")
    print(f"Battery Level  : {battery_percent}%")
    print(f"Battery Status : {status}")
    print(f"Safety Alert   : {warning}")


if __name__ == "__main__":
    main()
