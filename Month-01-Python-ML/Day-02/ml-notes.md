# CampusX — 100 Days of Machine Learning

## Notes: Batch vs Online & Instance-Based vs Model-Based Learning

These notes continue directly from Day 01, classifying ML systems by **how they learn over time** and **how they generalize to new data**, with robotics examples.

---

## 1. Batch (Offline) Learning vs Online Learning

### A. Batch (Offline) Learning

In **batch learning**, the model is trained on the **entire available dataset at once**. Once training finishes, the model is deployed and does not keep learning from new live data unless it is retrained from scratch on an updated dataset.

- **Advantages:** Simple training pipeline, reproducible evaluation, stable behaviour in production.
- **Limitations:** Retraining on large datasets takes time and compute; cannot adapt immediately to sudden changes in the environment.
- **Robotics example:** Training an object-detection model offline on 50,000 labelled warehouse images before deploying it onto a mobile robot.

### B. Online Learning

In **online learning**, the model learns **incrementally** from data arriving sequentially—one sample or a small mini-batch at a time.

- **Advantages:** Adapts quickly to changing environments (concept drift), uses less memory when datasets do not fit in RAM, ideal for streaming sensor data.
- **Limitations:** Sensitive to noisy or corrupted incoming data (bad samples can degrade performance if not monitored); requires tuning the learning rate carefully.
- **Robotics example:** Continuously adapting terrain-friction estimates as a rover drives from concrete onto loose gravel or mud.

### Comparison

| Aspect | Batch Learning | Online Learning |
| --- | --- | --- |
| Training schedule | Trains on all data at once | Trains incrementally as data arrives |
| Adaptation speed | Slow (requires full retraining) | Fast (updates continuously) |
| Compute per update | High during periodic retraining | Low per incremental step |
| Main risk | Stale model if environment shifts | Bad/noisy samples corrupting the model |

---

## 2. Instance-Based Learning vs Model-Based Learning

### A. Instance-Based Learning

**Instance-based learning** memorizes the training examples and makes predictions for a new input by comparing it directly with stored examples using a similarity or distance metric.

- **Example algorithm:** k-Nearest Neighbors (k-NN).
- **Advantages:** No explicit training equation required; naturally adapts to complex local boundaries.
- **Limitations:** Slow prediction time and high memory usage as the dataset grows, because stored examples must be searched at inference time.
- **Robotics example:** Matching a robot's current LiDAR scan or visual descriptor against a stored database of known room locations to estimate where it is.

### B. Model-Based Learning

**Model-based learning** uses the training data to fit a **compact mathematical model** (learning parameters such as weights and biases). Once trained, predictions depend only on the learned parameters—the raw training dataset does not need to be scanned during inference.

- **Example algorithms:** Linear Regression, Logistic Regression, Support Vector Machines, Neural Networks.
- **Advantages:** Fast inference and low memory footprint after training; generalizes cleanly when the model family fits the underlying pattern.
- **Limitations:** Choosing an unsuitable model family leads to underfitting; training can take longer upfront.
- **Robotics example:** Fitting a regression model to predict motor temperature from current and RPM so the microcontroller can run fast real-time checks.

### Comparison

| Aspect | Instance-Based | Model-Based |
| --- | --- | --- |
| What is stored | Training examples themselves | Learned model parameters |
| Training cost | Very low | Moderate to high |
| Prediction cost | Higher (searches similar examples) | Fast (evaluates learned formula) |
| Classic example | k-NN | Linear Regression, Neural Networks |

---

## Quick Self-Check

1. A robot's battery health model is retrained every Sunday night on all historical logs. Is this batch or online learning? **Batch learning.**
2. A delivery robot updates its travel-time estimator after every trip based on live traffic delays. Is this batch or online learning? **Online learning.**
3. A classifier predicts a new sensor reading's label by checking the 5 closest past readings in memory. Is this instance-based or model-based? **Instance-based (k-NN).**
