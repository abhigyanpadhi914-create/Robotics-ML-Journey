"""Assignment 2 — Robot Sensor Decision System."""

import math


def decide_robot_action(distance_cm: float) -> tuple[str, str]:
    """Return navigation decision and status message from obstacle distance in cm."""
    if not math.isfinite(distance_cm) or distance_cm < 0:
        raise ValueError("Distance must be a finite non-negative number.")

    if distance_cm < 10:
        decision = "Emergency Stop"
        message = "Obstacle dangerously close (< 10 cm). Halting all motors immediately."
    elif distance_cm <= 30:
        decision = "Slow Down"
        message = "Obstacle detected ahead (10-30 cm). Reducing speed and preparing to steer."
    else:
        decision = "Move Forward"
        message = "Path clear (> 30 cm). Proceeding forward at nominal speed."

    return decision, message


def main() -> None:
    """Take obstacle distance input, typecast to float, and print navigation decision."""
    robot_name = "TARS"
    raw_distance = input("Enter obstacle distance in centimetres (cm): ").strip()

    try:
        distance_cm = float(raw_distance)
        decision, message = decide_robot_action(distance_cm)
    except ValueError as exc:
        print(f"Invalid input ({raw_distance!r}): {exc}")
        return

    print("\n=== Robot Sensor Decision System ===")
    print(f"Robot             : {robot_name}")
    print(f"Obstacle Distance : {distance_cm:.2f} cm")
    print(f"Decision          : {decision}")
    print(f"Action Note       : {message}")


if __name__ == "__main__":
    main()
