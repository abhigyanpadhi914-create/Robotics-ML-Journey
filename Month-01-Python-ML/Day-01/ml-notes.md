# CampusX — 100 Days of Machine Learning

## Notes: Lectures 1–3

**Playlist:** CampusX — 100 Days of Machine Learning  
**Coverage:**  
1. What is Machine Learning?  
2. AI vs Machine Learning vs Deep Learning  
3. Types of Machine Learning

These notes explain the ideas in simple language, with examples connected to robotics and electronics. They are original study notes, not a transcript.

---

# Lecture 1 — What is Machine Learning?

## 1. What is Machine Learning?

**Machine Learning (ML)** is a field of Artificial Intelligence in which a computer system learns patterns from data and uses those patterns to make predictions or decisions, instead of being explicitly programmed with every rule.

### Simple example

Suppose we want a robot to identify whether an object in front of its camera is a bottle or a cup.

- **Traditional programming:** A programmer tries to write rules such as "if the object has this shape and this colour, call it a bottle." Real-world objects vary, so writing every rule is difficult.
- **Machine Learning:** We provide many labelled images of bottles and cups. The algorithm learns patterns from these examples and predicts the class of a new image.

The machine does not learn exactly like a human. It adjusts a mathematical model to capture useful patterns in the training data.

## 2. Traditional Programming vs Machine Learning

| Traditional programming | Machine learning |
| --- | --- |
| The programmer writes the rules. | The algorithm learns patterns from examples. |
| Input + rules → output | Input + correct examples → learned model |
| Suitable when rules are clear and stable. | Useful when patterns are complex or difficult to describe manually. |

**Important:** ML is not always better than traditional programming. If a task has simple, fixed rules, ordinary programming is often easier, faster and more reliable.

## 3. How does Machine Learning work?

A basic ML workflow is:

1. **Collect data:** Gather examples relevant to the problem.
2. **Prepare data:** Correct errors, handle missing values and convert data into a usable form.
3. **Choose a model/algorithm:** Select a method suitable for the task.
4. **Train the model:** Allow the algorithm to learn patterns from training data.
5. **Evaluate the model:** Test how well it works on data it has not seen during training.
6. **Use the model:** Make predictions on new inputs and monitor its performance.

### Example: Predicting motor temperature

Imagine collecting readings from an electric motor:

- Input features: current, voltage, speed and ambient temperature.
- Target: motor temperature.

An ML model can learn the relationship between the input readings and motor temperature. After training, it can estimate the temperature from new sensor readings.

## 4. Important ML terms

| Term | Meaning | Example |
| --- | --- | --- |
| Data | Information used by the system | Motor sensor readings |
| Dataset | A collection of data examples | 5,000 motor records |
| Sample / instance | One example or record | One motor reading at a particular time |
| Feature | An input variable used for prediction | Current, speed, voltage |
| Label / target | The value the model must predict in supervised learning | Motor temperature |
| Algorithm | The learning procedure | Linear regression, decision tree |
| Model | The learned result produced after training | A trained temperature-prediction model |
| Training | The process of learning patterns from data | Fitting the model using past readings |
| Prediction / inference | Using a trained model on new input | Estimating the next temperature |

### Algorithm vs Model

- **Algorithm:** The method used to learn.
- **Model:** The result after the algorithm has learned from data.

For example, linear regression is an algorithm/model family. After fitting it to a dataset, we obtain a trained regression model with learned parameters.

## 5. Why do we use Machine Learning?

ML is useful when:

- The rules are too complex to write manually.
- Large amounts of data are available.
- The system needs to identify patterns in images, sound or sensor readings.
- We need predictions based on historical data.
- The environment or data patterns may change over time.

### Applications

- **Robotics:** Object detection, visual navigation, grasp recognition and predictive maintenance.
- **Healthcare:** Assistance in analysing medical images.
- **Finance:** Fraud detection and risk estimation.
- **Transport:** Traffic prediction and driver-assistance systems.
- **Electronics/industry:** Fault detection and equipment condition monitoring.

## 6. Limitations of Machine Learning

1. **Data dependency:** Poor-quality or insufficient data can produce poor predictions.
2. **Bias:** If training data is unbalanced or biased, the model may learn biased patterns.
3. **Overfitting:** A model may memorise training examples and perform poorly on new data.
4. **Computational cost:** Some models require substantial processing power and memory.
5. **Limited reliability:** A model can make incorrect predictions, especially in situations unlike its training data.
6. **Interpretability:** Complex models can be difficult to explain.

### Key takeaway

Machine Learning learns patterns from data to make predictions or decisions. Its performance depends heavily on the quality and suitability of the data, the model and its evaluation.

---

# Lecture 2 — AI vs Machine Learning vs Deep Learning

## 1. Artificial Intelligence (AI)

**Artificial Intelligence** is the broad field of creating machines or computer systems that perform tasks that normally require aspects of human intelligence, such as reasoning, planning, perception, language understanding or decision-making.

AI systems do not all need to learn from data. Some use manually written rules, logic or search algorithms.

**Example:** A robot that follows a fixed set of programmed rules to avoid obstacles is an AI-based system in a broad sense, even if it does not use ML.

## 2. Machine Learning (ML)

**Machine Learning is a subset of AI.** It enables a system to learn patterns from data rather than relying only on manually written rules.

**Example:** A robot learns from labelled camera images to distinguish between a person, a chair and a box.

## 3. Deep Learning (DL)

**Deep Learning is a subset of Machine Learning** that uses neural networks with multiple layers to learn complex patterns from data.

Deep learning is especially useful for complex data such as images, audio, video and natural language. It often benefits from large datasets and powerful computing resources.

**Example:** A deep neural network detects pedestrians in images captured by an autonomous robot.

## 4. Relationship between AI, ML and DL

The relationship is:

**Artificial Intelligence ⊃ Machine Learning ⊃ Deep Learning**

- AI is the broadest field.
- ML is one approach within AI.
- DL is one approach within ML.

Think of three nested circles: Deep Learning is inside Machine Learning, and Machine Learning is inside Artificial Intelligence.

## 5. Comparison

| Artificial Intelligence | Machine Learning | Deep Learning |
| --- | --- | --- |
| Broad field of intelligent systems. | A subset of AI. | A subset of ML. |
| Can use rules, logic, search or learning. | Learns patterns from data. | Learns patterns using multi-layer neural networks. |
| May work with manually designed rules. | Usually needs relevant training data. | Often needs large datasets and more computing power. |
| Example: rule-based robot planning. | Example: classifying sensor data. | Example: detecting objects in camera images using a CNN. |

## 6. Traditional ML vs Deep Learning

### Traditional Machine Learning

In many traditional ML workflows, a person selects or constructs useful features before training.

Example for classifying an object:

- Measure its width and height.
- Calculate its colour statistics.
- Use these features to train a classifier.

### Deep Learning

A deep neural network can learn useful features directly from raw or minimally processed data.

Example:

- Give a neural network many labelled images.
- The network learns visual patterns such as edges, textures and object parts through its layers.
- It uses the learned representation to classify the image.

This does **not** mean deep learning never needs preprocessing or human choices. Data quality, labels, architecture and training setup still matter.

## 7. Robotics example: identifying an obstacle

| Approach | How it could work |
| --- | --- |
| Rule-based AI | Use a distance sensor: if distance is below a threshold, stop the robot. |
| ML | Train a classifier to identify obstacle types from sensor measurements. |
| DL | Use a deep neural network to detect and classify objects in camera images. |

All three approaches can be useful. A practical robot may combine them: deep learning for visual perception, conventional algorithms for navigation, and safety rules for emergency stopping.

### Key takeaway

AI is the broad concept of making machines perform intelligent tasks. ML is AI that learns from data. DL is ML that uses multi-layer neural networks to learn complex representations.

---

# Lecture 3 — Types of Machine Learning

Machine Learning can be classified according to the type of feedback or information available during learning.

The main learning categories are:

1. Supervised Learning
2. Unsupervised Learning
3. Semi-Supervised Learning
4. Reinforcement Learning

---

## 1. Supervised Learning

**Supervised Learning** is a type of ML in which a model is trained using labelled data. Each training example contains input features and the correct output (label or target).

The model learns a mapping from input to output.

### Structure

**Input features + Correct label → Training algorithm → Trained model**

After training, the model predicts the output for new inputs.

### Example

Suppose we want to predict whether a motor is healthy or faulty.

| Current | Vibration | Label |
| --- | --- | --- |
| 2.1 A | Low | Healthy |
| 4.8 A | High | Faulty |
| 2.4 A | Low | Healthy |
| 5.2 A | High | Faulty |

The model learns from examples where the correct condition is already known.

### Two major types of supervised learning

#### A. Regression

Regression is used when the output is a **continuous numerical value**.

Examples:

- Predicting motor temperature.
- Estimating battery voltage.
- Predicting the remaining operating time of a machine.

Example: Given current, speed and ambient temperature, predict motor temperature = 68.5 °C.

#### B. Classification

Classification is used when the output is a **category or class**.

Examples:

- Healthy or faulty motor.
- Person, chair or table.
- Obstacle or free path.
- Spam or not spam.

A classification model may output a class label or probabilities for different classes.

### Regression vs Classification

| Regression | Classification |
| --- | --- |
| Predicts a numerical value. | Predicts a class/category. |
| Output is usually continuous. | Output is categorical. |
| Example: motor temperature = 68.5 °C. | Example: motor status = faulty. |

**Memory trick:** Regression → number; Classification → category.

---

## 2. Unsupervised Learning

**Unsupervised Learning** is a type of ML in which the model is trained using data that has no provided target labels. The algorithm tries to discover hidden patterns, structures or groups in the data.

### Example

Suppose a robot collects thousands of sensor readings but the readings are not labelled as "wall," "person" or "open space."

An unsupervised algorithm may group similar sensor patterns together. A human may then inspect the groups and determine what they represent.

### Main tasks in unsupervised learning

#### A. Clustering

Clustering groups similar data points together.

Examples:

- Grouping similar machine operating conditions.
- Grouping customers based on behaviour.
- Grouping similar sensor patterns.

Common algorithm: **K-Means Clustering**.

#### B. Dimensionality Reduction

Dimensionality reduction reduces the number of input features while trying to preserve important information.

Why is it useful?

- Simplifies complex datasets.
- Can reduce computation.
- Can help visualise high-dimensional data.
- May remove redundant information.

Common method: **Principal Component Analysis (PCA)**.

#### C. Association

Association learning discovers relationships or items that frequently occur together.

Example: In a shopping dataset, people who buy one product may frequently buy another product.

### Key point

Unsupervised learning does not receive the correct answer for each training example. It discovers structure from the input data.

---

## 3. Semi-Supervised Learning

**Semi-Supervised Learning** uses a combination of:

- A small amount of labelled data.
- A much larger amount of unlabelled data.

### Why is it useful?

Labelling data can be expensive and time-consuming. For example, a person may need to label thousands of robot-camera images to identify pedestrians, doors and obstacles.

Semi-supervised learning can use a smaller labelled set along with many unlabelled images to improve learning.

### Example

A dataset contains:

- 500 labelled images of obstacles.
- 10,000 unlabelled images captured by a robot.

A semi-supervised approach uses both sets during training.

**Remember:** Semi-supervised learning is not simply a model making predictions on unlabelled data. It is a training approach that uses both labelled and unlabelled data.

---

## 4. Reinforcement Learning

**Reinforcement Learning (RL)** is a type of ML in which an agent learns by interacting with an environment and receiving rewards or penalties based on its actions.

Instead of being given the correct answer for every situation, the agent learns which actions lead to better long-term outcomes.

### Main components

| Component | Meaning | Robotics example |
| --- | --- | --- |
| Agent | The learner or decision-maker | A mobile robot |
| Environment | The world in which the agent acts | A simulated room |
| State | Information describing the current situation | Robot position and sensor readings |
| Action | A choice made by the agent | Move forward, turn left or turn right |
| Reward | Feedback after an action | Positive reward for reaching the goal |
| Policy | The agent's strategy for choosing actions | The rule learned for selecting movements |

### How reinforcement learning works

1. The agent observes the current state.
2. It selects an action.
3. The environment responds.
4. The agent receives a reward or penalty.
5. The agent updates its learning.
6. It repeats this process to improve its behaviour.

### Robotics example

Imagine training a simulated robot to reach a target while avoiding obstacles.

- Reaching the target: positive reward.
- Hitting an obstacle: negative reward.
- Taking unnecessarily long routes: small penalty.
- The robot tries different actions and gradually learns a useful movement strategy.

### Important terms

- **Exploration:** Trying different actions to discover their outcomes.
- **Exploitation:** Choosing actions that are already known to give good results.
- **Episode:** One complete attempt or run, such as starting at a point and ending when the robot reaches the target or fails.
- **Cumulative reward:** The total reward collected over time.

### Supervised vs Reinforcement Learning

| Supervised Learning | Reinforcement Learning |
| --- | --- |
| Learns from labelled examples. | Learns through interaction with an environment. |
| Correct target is provided for each training example. | Feedback is given as rewards or penalties. |
| Example: classify an image as a person or chair. | Example: teach a robot to navigate to a goal. |

---

## 5. Comparison of the Four Types

| Type | Training information | Main goal | Example |
| --- | --- | --- | --- |
| Supervised | Labelled data | Predict an output | Predict motor temperature |
| Unsupervised | Unlabelled data | Discover patterns or groups | Cluster sensor readings |
| Semi-supervised | Small labelled + large unlabelled dataset | Learn using both kinds of data | Classify robot images with limited labels |
| Reinforcement | Rewards/penalties from interaction | Learn actions that maximise long-term reward | Train a robot to navigate |

## 6. How to identify the type from a problem statement

- If the dataset contains input and correct output labels → **Supervised Learning**.
- If there are no target labels and the task is to find groups/patterns → **Unsupervised Learning**.
- If only some examples are labelled → **Semi-Supervised Learning**.
- If an agent takes actions and receives rewards/penalties → **Reinforcement Learning**.

### Robotics examples to remember

| Robotics task | Suitable learning type |
| --- | --- |
| Predicting motor temperature from labelled sensor records | Supervised — Regression |
| Classifying an object as a person or chair | Supervised — Classification |
| Grouping unknown robot sensor patterns | Unsupervised — Clustering |
| Learning from a few labelled images and many unlabelled images | Semi-supervised |
| Learning to balance a robot through trial and error with rewards | Reinforcement Learning |

### Key takeaway

The type of ML depends mainly on the information available during learning:

- Supervised → labelled examples.
- Unsupervised → unlabelled examples.
- Semi-supervised → both labelled and unlabelled examples.
- Reinforcement → actions and reward-based feedback.

---

# Quick Revision — Lectures 1 to 3

1. **Machine Learning:** Learning patterns from data to make predictions or decisions.
2. **AI:** The broad field of building systems that perform intelligent tasks.
3. **ML:** A subset of AI that learns from data.
4. **DL:** A subset of ML based on multi-layer neural networks.
5. **Feature:** An input variable used by a model.
6. **Label/Target:** The correct output in supervised learning.
7. **Regression:** Predicts a numerical value.
8. **Classification:** Predicts a category.
9. **Clustering:** Groups similar data points.
10. **Dimensionality reduction:** Reduces the number of features while preserving useful information.
11. **Semi-supervised learning:** Uses labelled and unlabelled data.
12. **Reinforcement learning:** Learns through actions and reward-based feedback.
13. **Agent:** The learner/decision-maker in reinforcement learning.
14. **Environment:** The world with which the agent interacts.
15. **Policy:** The strategy used by an RL agent to select actions.

---

# Practice Questions

## Short-answer questions

1. Define Machine Learning.
2. Differentiate traditional programming and Machine Learning.
3. What is the difference between an algorithm and a model?
4. Define feature and label with an example.
5. What is Artificial Intelligence?
6. Define Deep Learning.
7. Explain the relationship between AI, ML and DL.
8. What is supervised learning?
9. Differentiate regression and classification.
10. What is unsupervised learning?
11. Define clustering.
12. What is dimensionality reduction?
13. What is semi-supervised learning?
14. Define reinforcement learning.
15. What are an agent, environment, state, action and reward?

## Application-based questions

1. A model predicts the temperature of a motor from current and speed readings. Identify the learning type and task.
2. A model groups machines according to similar vibration patterns without knowing their condition labels. Identify the learning type and task.
3. A robot learns to reach a target by receiving rewards for reaching it and penalties for collisions. Identify the learning type.
4. A training dataset contains 300 labelled images and 8,000 unlabelled images. Which learning approach may be suitable?
5. A model predicts whether a motor is healthy or faulty. Is this regression or classification?

## Answers for self-check

1. Supervised Learning — Regression.
2. Unsupervised Learning — Clustering.
3. Reinforcement Learning.
4. Semi-Supervised Learning.
5. Supervised Learning — Classification.

---

# What to learn next

The next CampusX lectures (**Lectures 4–6**) move into additional learning approaches, covered in [Day 03 ML Notes](../Day-03/ml-notes.md) (building on the [Day 02 overview](../Day-02/ml-notes.md)):

- Batch (offline) learning (Lecture 4).
- Online learning (Lecture 5).
- Instance-based vs model-based learning (Lecture 6).

For the robotics ML roadmap, understand the concepts first. You do not need to memorise every algorithm at this stage. Be able to identify the learning type from a real problem and explain why it fits.
