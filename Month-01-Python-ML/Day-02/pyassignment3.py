"""Assignment 3 — Robot Sensor Monitoring Loop."""

import math


def evaluate_sensor_reading(distance_cm: float) -> str:
    """Return safety status message for a positive sensor distance reading in cm."""
    if not math.isfinite(distance_cm) or distance_cm < 0:
        raise ValueError("Distance must be a finite non-negative number.")

    if distance_cm < 15:
        return f"WARNING: Obstacle detected at {distance_cm:.2f} cm (< 15 cm)!"
    return f"Safe ({distance_cm:.2f} cm)"


def main() -> None:
    """Continuously monitor sensor distance readings until 0 is entered."""
    robot_name = "TARS"
    readings_count = 0

    print("=== Robot Sensor Monitoring Loop ===")
    print(f"Robot: {robot_name} | Enter sensor distance in cm (0 to stop).")

    while True:
        try:
            raw_reading = input("Sensor distance (cm): ").strip()
        except EOFError:
            print("\nInput stream closed. Stopping monitoring.")
            break

        try:
            distance_cm = float(raw_reading)
        except ValueError:
            print(f"Invalid input ({raw_reading!r}): please enter a numeric distance.")
            continue

        if not math.isfinite(distance_cm) or distance_cm < 0:
            print("Invalid distance: please enter 0 or a positive finite number.")
            continue

        if distance_cm == 0:
            print("Stop signal (0) received. Ending sensor monitoring.")
            break

        readings_count += 1
        status = evaluate_sensor_reading(distance_cm)
        print(f"Reading #{readings_count}: {status}")

    print("\n=== Monitoring Summary ===")
    print(f"Total Readings Received: {readings_count}")


if __name__ == "__main__":
    main()
