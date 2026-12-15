# CampusX — 100 Days of Machine Learning

## Notes: Lectures 4–6

**Playlist:** CampusX — 100 Days of Machine Learning  
**Coverage:**  
4. Batch Machine Learning (Offline Learning)  
5. Online Machine Learning  
6. Instance-Based vs Model-Based Learning

These notes expand on the [Day 01 ML Notes (Lectures 1–3)](../Day-01/ml-notes.md) and the [Day 02 overview](../Day-02/ml-notes.md). They explain how ML systems are classified by **how they learn over time** (Batch vs Online) and **how they generalise to unseen data** (Instance-Based vs Model-Based), with examples connected to robotics and electronics. They are original study notes, not a transcript.

---

# Lecture 4 — Batch Machine Learning (Offline Learning)

## 1. What is Batch Machine Learning?

**Batch Machine Learning** (also called **Offline Learning**) is a learning approach in which the model is trained on the **entire available dataset all at once**.

The system **cannot learn incrementally** from individual new observations while running in production. Once training finishes, the model's parameters are frozen and the trained model is deployed.

### Typical workflow

1. **Collect and store data:** Gather historical data into a dataset.
2. **Train offline:** Run the training algorithm on the full dataset (often on a workstation, server or GPU cluster).
3. **Evaluate and freeze:** Check performance on validation/test data and save the trained model.
4. **Deploy to production:** Use the static model to make predictions on new inputs.
5. **Retrain periodically:** When enough new data is collected later, combine old + new data and train a **brand-new model from scratch**, then replace the old one.

**Important:** In deep learning and iterative training, the word "batch" or "mini-batch" is also used for subsets of data passed during gradient descent. In *Batch vs Online Learning*, however, **batch learning** specifically refers to training offline on the complete dataset before deployment rather than updating live.

---

## 2. Examples of Batch Learning

### General example: Spam filter or product recommendation
A company collects millions of labelled emails over several months, trains a spam classifier offline overnight, tests it, and deploys the frozen model. If spammers invent new tricks next week, the deployed model does not adapt on its own until engineers retrain a new version on updated data.

### Robotics & electronics example: Warehouse vision model
Suppose we want a mobile warehouse robot to detect pallets, forklifts and people from camera frames:

- Collect 50,000 labelled images from warehouse runs.
- Train an object-detection model offline on a GPU machine.
- Export the frozen model to the robot's onboard computer (e.g. Jetson) for fast, predictable inference.
- Every month, upload newly logged edge-case images, retrain offline, validate safety metrics, and push a new model release.

---

## 3. Advantages of Batch Learning

1. **Reproducible and easy to validate:** Because the dataset and model weights are fixed at release time, you can run thorough safety and accuracy tests before deploying.
2. **Stable behaviour in production:** The model's predictions do not shift unpredictably from minute to minute—critical for safety-sensitive robotics tasks.
3. **Full-dataset optimisation:** The training algorithm can examine global patterns across the entire dataset multiple times (epochs).
4. **Simpler infrastructure:** You do not need live streaming training pipelines, online anomaly guards or automated rollback systems.

---

## 4. Disadvantages / Limitations of Batch Learning

1. **High compute and memory demands:** Loading and processing an entire massive dataset at once requires significant RAM, storage and CPU/GPU power.
2. **Slow and costly retraining:** Even if only 1% new data arrives, you typically have to retrain from scratch on the combined dataset.
3. **Data transfer / storage overhead:** Moving huge datasets from edge devices or robots to central servers (or across servers) consumes bandwidth and time.
4. **Cannot adapt immediately (Concept Drift):** If the environment changes suddenly—new sensor noise, seasonal lighting changes, new user habits—the static model becomes stale until the next retraining cycle.
5. **Requires all data upfront:** Not practical when you do not have historical data yet or when data only exists as a continuous stream.

---

## 5. When to use Batch Learning

Batch learning is usually the best choice when:

- The underlying patterns in the data are relatively **stable** over time.
- You need **strict testing and verification** before a model touches live hardware or users.
- Training is **heavy** (e.g. deep neural networks) and is better done offline on GPUs.
- Periodic retraining (daily, weekly or monthly) is fast enough for the problem.

### Key takeaway

Batch (offline) learning trains on the full dataset at once, produces a stable static model, and updates only through periodic full retraining.

---

# Lecture 5 — Online Machine Learning

## 1. What is Online Machine Learning?

**Online Machine Learning** is an approach in which the model learns **incrementally** as data arrives sequentially—**one sample at a time** or in **small mini-batches**.

Unlike batch learning, the model does not need all data upfront and does not have to be retrained from scratch whenever new data appears. Each incoming observation updates the model's parameters slightly, and the processed data can then be discarded if storage is limited.

### Typical workflow

1. **Initialise / pre-train:** Start with an initial model (either freshly initialised or pre-trained on a small starter dataset).
2. **Receive live data:** New observations arrive sequentially from a stream.
3. **Predict & observe feedback:** The model makes predictions; when the true outcome becomes available, an error/loss is computed.
4. **Incremental update:** The model updates its weights on the fly using that single example or mini-batch (for example, via `partial_fit()` in scikit-learn or streaming ML libraries such as `river`).
5. **Repeat continuously:** The model keeps adapting over time.

---

## 2. Out-of-Core Learning (Solving the Memory Problem)

A closely related use case taught alongside online learning is **out-of-core learning**.

- **Problem:** Suppose you have a 500 GB dataset on disk, but your computer only has 16 GB of RAM. Standard batch learning crashes because the full dataset cannot fit into memory.
- **Solution:** Use an online learning algorithm offline! Read the huge file in small chunks (mini-batches) from disk, call incremental updates on each chunk, discard the chunk from RAM, and move to the next chunk.

**Remember:** Out-of-core learning uses an *online* learning algorithm as a practical engineering trick to train on datasets larger than RAM.

---

## 3. Crucial Hyperparameter: Learning Rate

In online learning, the **learning rate** controls how strongly each new sample or mini-batch shifts the model's learned parameters:

- **Learning rate too high:** The model adapts instantly to new patterns, **but** it forgets old useful knowledge too quickly (**catastrophic forgetting**) and jumps wildly whenever noisy samples arrive.
- **Learning rate too low:** The model stays stable against noise, **but** it adapts too slowly when the real environment changes.

Tuning the learning rate is a balancing act between **adaptability** and **stability**.

---

## 4. Examples of Online Learning

### General examples
- **Stock market / financial feeds:** Price trends and volatility shift continuously.
- **Live ad click-through rate (CTR) and recommendations:** User interests and trending content change by the hour.
- **Real-time spam or fraud filtering:** Attackers constantly invent new patterns.

### Robotics & electronics examples
- **Adaptive terrain friction estimation:** As an outdoor rover drives from dry asphalt onto wet grass, gravel or mud, its wheel-slip vs torque relationship changes immediately. An online model updates friction estimates incrementally from live wheel-encoder and IMU readings.
- **Battery ageing / State-of-Health tracking:** A battery's internal resistance slowly rises over hundreds of charge cycles. Online updates adjust remaining-range predictions without storing every millisecond of lifetime telemetry.

---

## 5. Advantages of Online Learning

1. **Adapts quickly to changing environments (Concept Drift):** Stays accurate when real-world distributions shift over time.
2. **Low memory footprint:** Only the current sample/mini-batch and model parameters need to stay in RAM (enables out-of-core learning).
3. **Fast incremental updates:** Each update step uses little compute compared to retraining from scratch.
4. **Works when data arrives as a continuous stream:** Useful on edge devices with limited storage.

---

## 6. Disadvantages and Risks of Online Learning

1. **Vulnerable to bad or noisy data:** If a sensor glitches, sends corrupted readings, or an adversary feeds poisoned inputs, the live model's performance can degrade rapidly.
2. **Harder to monitor and debug:** Because the model is constantly changing, it is more difficult to guarantee consistent behaviour.
3. **Requires safeguards in production:** Real systems need automated **performance monitoring**, **anomaly/outlier filtering** before updates, **model checkpoints** and **automatic rollback** to a safe version if accuracy drops.

---

## 7. Batch Learning vs Online Learning

| Aspect | Batch (Offline) Learning | Online Learning |
| --- | --- | --- |
| **How data is fed** | Entire dataset at once | Sequentially (1 sample or mini-batch at a time) |
| **Updating mechanism** | Retrain from scratch periodically | Incremental parameter updates on the fly |
| **Adaptation to drift** | Slow (stale between retraining runs) | Fast (adapts continuously) |
| **Memory requirement** | High (often needs full dataset in RAM) | Low (only current mini-batch needed) |
| **Compute pattern** | Heavy spikes during retraining | Small, steady updates per step |
| **Safety & stability** | High (tested & frozen before deployment) | Riskier (sensitive to bad live data; needs monitoring) |
| **Best suited for** | Static patterns, heavy models, safety-critical releases | Streaming data, concept drift, out-of-core datasets |

**Memory trick:** **Batch** = study the whole textbook before the exam and freeze your notes; **Online** = keep updating your notes after every single lecture.

### Key takeaway

Online learning updates incrementally from streaming data, handles concept drift and out-of-core datasets efficiently, but requires careful learning-rate tuning and live monitoring to guard against bad data.

---

# Lecture 6 — Instance-Based vs Model-Based Learning

ML systems can also be classified by **how they generalise** from training data to make predictions on new, unseen inputs. The two major families are **Instance-Based Learning** and **Model-Based Learning**.

---

## 1. Instance-Based Learning (Lazy Learning)

**Instance-Based Learning** (also called **Memory-Based** or **Lazy Learning**) works by **memorising the training examples**. Instead of fitting a general mathematical equation during training, the system simply stores the dataset and waits until a new query arrives.

When asked to predict for a new input, it compares the new input against the stored training instances using a **similarity or distance metric** (such as Euclidean distance) and predicts based on the closest matches.

### Why is it called "Lazy Learning"?

- **During training:** It does almost no computation—it just stores the training data in memory.
- **During prediction (inference):** It does all the hard work at query time by searching and measuring distances to stored examples.

### Classic algorithm: k-Nearest Neighbors (k-NN)

Suppose we want to classify a new point:

1. Measure the distance from the new point to stored training points.
2. Pick the **$k$ closest neighbours**.
3. For classification, take a majority vote of their labels (for regression, average their values).

### Robotics & electronics example: Visual or LiDAR place recognition

A mobile robot drives around a building and saves labelled LiDAR scan descriptors for each room ("Kitchen", "Hallway", "Lab"). Later, to recognise where it is, it compares its current LiDAR scan against the stored scans and picks the label of the nearest match.

### Advantages and limitations of Instance-Based Learning

| Advantages | Limitations |
| --- | --- |
| Virtually zero training time; easy to add new data points. | **Slow inference** as the dataset grows (must search stored instances). |
| Naturally captures complex, irregular local boundaries without assuming a fixed formula. | **High memory usage** because raw training examples must be kept in storage/RAM. |
| Simple and intuitive to understand. | Sensitive to irrelevant features, unscaled features and noisy points. |

---

## 2. Model-Based Learning (Eager Learning)

**Model-Based Learning** (also called **Eager Learning**) uses the training data to **extract a compact mathematical model** (such as an equation, decision boundary or set of rules) by optimising **model parameters** (like weights and biases).

Once training is complete and the optimal parameters are found, **the raw training dataset is no longer needed for predictions**. New predictions are made simply by plugging the input features into the learned mathematical model.

### Why is it called "Eager Learning"?

- **During training:** It works hard upfront—iteratively adjusting parameters to minimise a loss/cost function and generalise the pattern.
- **During prediction (inference):** Prediction is almost instantaneous because it only evaluates the learned formula.

### How Model-Based Learning works (step by step)

1. **Select a model family:** Assume a mathematical form (e.g. a linear equation $y = m x + b$).
2. **Define a performance measure (cost/loss function):** Measure how wrong the model's predictions are on training data (or a utility function to maximise).
3. **Train / optimise parameters:** Adjust parameters (e.g. $m$ and $b$ via Gradient Descent) until error is minimised.
4. **Inference:** Plug new input $x$ into the learned equation to output $\hat{y}$ immediately.

### Classic algorithms

- Linear Regression
- Logistic Regression
- Support Vector Machines (SVM)
- Decision Trees
- Artificial Neural Networks

### Robotics & electronics example: Real-time motor temperature estimator

An engineer fits a linear or polynomial regression model relating motor temperature to current, speed and ambient temperature. On a tiny microcontroller with only a few kilobytes of RAM, storing thousands of historical records is impossible—but evaluating a learned equation takes microseconds!

### Advantages and limitations of Model-Based Learning

| Advantages | Limitations |
| --- | --- |
| **Very fast inference** (evaluates a compact formula). | **Longer training time** upfront to optimise parameters. |
| **Low memory footprint** in production (raw training data not required at runtime). | Choosing the wrong model family causes **underfitting** (e.g. fitting a straight line to curved data). |
| Generalises cleanly when the chosen model fits the true underlying pattern. | Adding significant new data typically requires updating or retraining parameters. |

---

## 3. Instance-Based vs Model-Based Learning

| Aspect | Instance-Based (Lazy) | Model-Based (Eager) |
| --- | --- | --- |
| **How it learns** | Memorises training examples | Learns parameters of a mathematical model |
| **What is stored for inference** | The training dataset itself | Learned parameters (weights, biases, rules) |
| **How it generalises** | Compares new input via similarity/distance | Evaluates the learned function / decision boundary |
| **Training cost** | Very low (nearly instant) | Moderate to high (optimisation required) |
| **Prediction cost** | High (grows with dataset size) | Very low (constant and fast) |
| **Memory at runtime** | High | Low |
| **Classic examples** | k-NN, Locally Weighted Learning | Linear/Logistic Regression, SVM, Decision Trees, Neural Networks |

**Memory trick:** **Instance-based** = keep all past exam papers in your bag and flip through them during the test (lazy prep, slow test); **Model-based** = study hard before the exam to distil key formulas into your head (eager prep, fast test).

---

## 4. Putting Lectures 4, 5 & 6 Together

Notice that **Batch vs Online** and **Instance-Based vs Model-Based** describe **two independent dimensions** of an ML system:

1. **Learning schedule (Lectures 4–5):** Does the system train on all data offline at once (**Batch**), or update incrementally as data arrives (**Online**)?
2. **Generalisation method (Lecture 6):** Does the system memorise examples and compare distances at query time (**Instance-Based**), or fit a parameterised mathematical model upfront (**Model-Based**)?

| Robotics task | Learning schedule | Generalisation method | Why |
| --- | --- | --- | --- |
| Warehouse camera object detector trained monthly on GPU | Batch | Model-Based (CNN) | Needs thorough safety validation before release and fast onboard inference. |
| Rover updating terrain-friction equation live while driving | Online | Model-Based | Must adapt continuously to changing ground with minimal memory and fast control-loop inference. |
| Room recognition by matching current scan against saved map snapshots | Batch (or incremental store) | Instance-Based (k-NN) | Directly compares current sensor signature to stored examples without fitting a global equation. |

### Key takeaway

Instance-based learning memorises training points and defers computation to prediction time (lazy), whereas model-based learning invests compute upfront to fit compact parameters for fast, memory-efficient predictions (eager).

---

# Quick Revision — Lectures 4 to 6

1. **Batch (Offline) Learning:** Trains on the entire dataset at once; deployed model is static until retrained from scratch.
2. **Concept Drift:** When real-world data patterns change over time, making a static batch model stale.
3. **Online Learning:** Trains incrementally from sequential single samples or mini-batches.
4. **Out-of-Core Learning:** Using online/incremental updates to train on datasets too large to fit in RAM by loading chunks from disk.
5. **Learning Rate (in Online Learning):** Controls how strongly new data shifts parameters; too high causes catastrophic forgetting/instability, too low causes slow adaptation.
6. **Online Learning Risk:** Bad or noisy live inputs can rapidly corrupt the deployed model, so monitoring and rollback are essential.
7. **Instance-Based (Lazy) Learning:** Memorises training examples and predicts using similarity/distance measures at query time (e.g. k-NN).
8. **Model-Based (Eager) Learning:** Fits a mathematical model with learned parameters during training and discards raw training data at inference (e.g. Linear Regression, Neural Networks).
9. **Training vs Inference Trade-off:** Instance-based has near-zero training cost and higher prediction cost; model-based has higher training cost and very fast prediction cost.

---

# Practice Questions

## Short-answer questions

1. What is Batch (Offline) Learning, and why does it struggle when data patterns change rapidly?
2. List three disadvantages of Batch Machine Learning.
3. What is Online Learning, and how does it handle new incoming data differently from Batch Learning?
4. Explain Out-of-Core Learning with a practical scenario.
5. Why is the learning rate critical in Online Machine Learning?
6. What happens if corrupted or noisy data is fed into an Online Learning system in production, and how can engineers protect against it?
7. Why is Instance-Based Learning called "Lazy Learning"?
8. Why is Model-Based Learning called "Eager Learning"?
9. Compare Instance-Based and Model-Based Learning in terms of training time, prediction time and runtime memory.

## Application-based questions

1. A robot's battery health model is retrained every Sunday night on all historical logs on a cloud server before pushing an update. Is this batch or online learning?
2. A delivery robot updates its travel-time estimator after every completed trip based on live traffic delays. Is this batch or online learning?
3. You have a 200 GB sensor log CSV on disk and only 8 GB of RAM. Which technique lets you train a model on all of it?
4. A classifier predicts a new sensor reading's label by finding the 5 closest past readings stored in memory. Is this instance-based or model-based?
5. An embedded microcontroller on a drone predicts motor temperature in microseconds using a learned equation $T = w_1 I + w_2 \omega + b$ without storing past records. Is this instance-based or model-based?

## Answers for self-check

1. **Batch (Offline) Learning.**
2. **Online Learning.**
3. **Out-of-Core Learning** (streaming mini-batches from disk using an online/incremental learning algorithm).
4. **Instance-Based Learning** (specifically k-Nearest Neighbors, with $k = 5$).
5. **Model-Based Learning.**

---

# What to learn next

The next CampusX lectures move into real-world ML engineering hurdles and workflows, including:

- **Lecture 7 — Challenges in Machine Learning:** Insufficient data, non-representative data, poor quality data, irrelevant features, overfitting, underfitting, software integration and cost.
- **ML Development Life Cycle (MLDLC):** How an ML project moves from problem framing and data collection through EDA, feature engineering, modelling, deployment and monitoring.
