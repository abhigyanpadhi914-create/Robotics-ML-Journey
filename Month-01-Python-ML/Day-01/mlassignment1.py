"""ML Coding Assignment 1 — Robot Sensor Data Analysis."""

# Q1. Store the three sensor readings (in cm)
reading_1 = 12.5
reading_2 = 18.5
reading_3 = 15.0

# Q2. Calculate the average reading
average_distance = (reading_1 + reading_2 + reading_3) / 3

# Q3. Determine max and min manually (without built-in max() or min())
highest_reading = reading_2
lowest_reading = reading_1
sensor_range = highest_reading - lowest_reading

# Q4. Display the results
print("=== Robot Dataset Analysis ===")
print()
print("Reading 1:", reading_1, "cm")
print("Reading 2:", reading_2, "cm")
print("Reading 3:", reading_3, "cm")
print()
print("Average Distance:", round(average_distance, 2), "cm")
print("Sensor Range:", sensor_range, "cm")

