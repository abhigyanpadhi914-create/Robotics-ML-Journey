"""Assignment 5 — Robot Battery Runtime Estimator."""

# Store battery capacity (mAh) and motor current consumption (mA)
battery_capacity = 5000
current_consumption = 1200

# Calculate estimated runtime in hours and convert to minutes
runtime_hours = battery_capacity / current_consumption
runtime_minutes = runtime_hours * 60

# Display results
print("=== Robot Battery Runtime Estimator ===")
print("Battery Capacity:", battery_capacity, "mAh")
print("Current Consumption:", current_consumption, "mA")
print("Estimated Runtime:", round(runtime_hours, 2), "hours")
print("Estimated Runtime:", round(runtime_minutes, 1), "minutes")

