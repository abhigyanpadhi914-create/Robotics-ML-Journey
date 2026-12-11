"""ML Coding Assignment 2 — Variance & Standard Deviation."""

# Sensor readings (in cm)
reading_1 = 12.5
reading_2 = 18.5
reading_3 = 15.0

# Q1. Calculate the average of the three readings
average = (reading_1 + reading_2 + reading_3) / 3

# Q2. Calculate the difference between each reading and the average
diff_1 = reading_1 - average
diff_2 = reading_2 - average
diff_3 = reading_3 - average

# Q3. Square each difference
sq_diff_1 = diff_1 ** 2
sq_diff_2 = diff_2 ** 2
sq_diff_3 = diff_3 ** 2

# Q4. Calculate variance (population variance: sum of squared differences / N)
variance = (sq_diff_1 + sq_diff_2 + sq_diff_3) / 3

# Q5. Calculate standard deviation
std_deviation = variance ** 0.5

# Q6. Display all results
print("=== Robot Sensor Statistical Analysis ===")
print()
print("Average:", round(average, 2), "cm")
print("Variance:", round(variance, 2), "cm²")
print("Standard Deviation:", round(std_deviation, 2), "cm")

