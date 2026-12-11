"""ML Coding Assignment 3 — Robot Sensor Data Normalization."""

# 1. Store the three sensor readings
reading_1 = 10
reading_2 = 20
reading_3 = 30

# 2. Identify the minimum and maximum manually (without min() or max())
min_reading = reading_1
max_reading = reading_3
value_range = max_reading - min_reading

# 3-5. Normalize each reading using Min-Max Normalization
norm_1 = (reading_1 - min_reading) / value_range
norm_2 = (reading_2 - min_reading) / value_range
norm_3 = (reading_3 - min_reading) / value_range

# 6. Display all original and normalized readings
print("=== Robot Sensor Normalization ===")
print("\n")
print("Original Readings:")
print(reading_1)
print(reading_2)
print(reading_3)
print("\n")
print("Normalized Readings:")
print(norm_1)
print(norm_2)
print(norm_3)

