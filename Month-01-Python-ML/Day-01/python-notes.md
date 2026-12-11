# Python Programming — Study Notes (Lectures 1–6)

**Course:** CodeWithHarry — Python for Beginners / #100DaysOfCode  
**Playlist:** https://youtube.com/playlist?list=PLu0W_9lII9agwh1XjRt242xIpHhPT2llg

> These are beginner-friendly supplementary notes based on the first six lesson topics. They are independently written explanations and examples, not a verbatim transcript.

## How to use these notes

Read one section at a time. Type each code example yourself, run it, change a value, and explain the output in your own words.

---

# Lecture 1 — Introduction to Programming & Python

## What is programming?

Programming is writing a set of clear instructions that a computer can execute to perform a task. Instructions must be precise and follow the rules of the programming language.

## What is a programming language?

A programming language is a formal way to write instructions for a computer. Examples include Python, C, C++, Java and JavaScript.

## What is Python?

Python is a high-level, general-purpose programming language. Its readable syntax and large library ecosystem make it useful for beginners and professionals.

- **High-level:** Its syntax is relatively easy for people to read compared with low-level machine instructions.
- **General-purpose:** It can be used for many different types of tasks.
- **Interpreted:** Python programs are commonly executed by the Python interpreter.

## Why Python is popular

- Readable syntax makes it beginner-friendly.
- A large collection of libraries provides ready-made tools.
- It is used in automation, data analysis, AI/ML, scientific computing and web development.
- It supports robotics applications such as sensor-data processing, simulation and computer vision.

## Basic programming workflow

Write code → run it using Python → observe the output or error → correct and test the program.

**Robotics connection:** Python often handles high-level logic, data processing and vision. A microcontroller may use C/C++ for precise low-level motor control, depending on the hardware and timing requirements.

---

# Lecture 2 — Python Applications

Python is not limited to simple calculations. Its libraries and ecosystem allow it to be used in many fields.

## Common application areas

- **Automation:** Repetitive file operations, report generation and routine computer tasks.
- **Data analysis:** Reading datasets, calculating statistics and plotting results.
- **Machine learning and AI:** Training models, making predictions and building intelligent applications.
- **Web development:** Websites and web APIs.
- **Scientific computing:** Numerical calculations, simulations and research.
- **Computer vision:** Processing images and video using tools such as OpenCV.
- **Robotics:** Sensor-data processing, simulation, robot communication and high-level decision logic.

## Choosing a suitable language

Python is versatile, but it is not always the best choice for every task. Hardware limits, speed, memory, timing and available libraries affect the decision.

**Robotics example:** A robot may use embedded C/C++ for motor control and Python on a companion computer for camera processing or machine-learning inference.

---

# Lecture 3 — Modules and pip

## What is a module?

A module is a Python file containing reusable code, such as functions, variables or classes. Importing a module lets your program use that code.

## Importing a module

```python
import math

print(math.sqrt(25))
print(math.pi)
```

`import math` makes the module available. The dot operator accesses an item inside it. The square-root result is `5.0`.

## Common import styles

```python
import math
print(math.ceil(4.2))

from math import sqrt
print(sqrt(36))

import math as m
print(m.floor(4.8))
```

- `import module` keeps the module name as a prefix.
- `from module import name` imports a specific item.
- `as` creates an alias.

## Standard library and external packages

Python includes standard modules such as `math`, `random` and `datetime`. Other packages can be installed separately.

## What is pip?

pip is a package installer commonly used to install and manage Python packages from the Python Package Index (PyPI).

```bash
python -m pip --version
python -m pip install numpy
python -m pip show numpy
python -m pip uninstall numpy
```

On Windows, `py -m pip ...` may also work if the Python launcher is installed. Using `python -m pip` helps run pip for the selected Python interpreter.

> **Important:** `import` is written inside Python code. `pip install` is a terminal command; do not type it as a normal Python statement.

## Robotics / ML connection

You will later use packages such as:

- **NumPy:** numerical arrays and calculations.
- **Pandas:** tabular data.
- **Matplotlib:** plots and visualisations.
- **scikit-learn:** traditional machine learning.
- **PyTorch:** deep learning.
- **OpenCV:** image processing and computer vision.

---

# Lecture 4 — Your First Python Program

## Your first program

```python
print("Hello, World!")
```

The `print()` function displays information in the output. Text is written inside quotation marks.

## Running a Python file

1. Create a file and save it with the `.py` extension, for example `first_program.py`.
2. Write Python statements and save the file.
3. Run it using your editor's Run option or a terminal command such as:

```bash
python first_program.py
```

## Python is case-sensitive

Names with different capitalisation are different. The built-in function is written as `print()`, not `Print()`.

## Syntax errors

A syntax error occurs when code does not follow Python grammar. Common causes include missing quotation marks, unmatched brackets, misspelled keywords and incorrect indentation.

```python
# Correct
print("Robot online")

# Example of an error: missing closing quote
# print("Robot online)
```

**Practice:** Change the message, print multiple lines and run the file again.

---

# Lecture 5 — Comments, Escape Sequences & `print()`

## Comments

Comments are notes for people reading the code. Python ignores comments during execution.

```python
# This is a single-line comment
print("Sensor ready")  # Inline comment
```

Use comments to explain why a non-obvious step exists. Avoid comments that merely repeat what an obvious line already says.

## Escape sequences

An escape sequence starts with a backslash (`\`) and represents a special character inside a string.

| Sequence | Meaning | Example output |
| --- | --- | --- |
| `\n` | New line | First line / Second line |
| `\t` | Horizontal tab | Name Value |
| `\'` | Single quote | It's ready |
| `\"` | Double quote | He said "Go" |
| `\\` | Backslash | `C:\Users\Student` |

## `print()` function

The `print()` function displays text, numbers, variables and multiple values.

```python
print("TARS is online")
print(12)
print("Battery:", 85, "%")
print("A", "B", "C", sep="-")
print("Starting", end=" ")
print("robot")
```

- **`sep`:** Sets the separator between multiple values. The default is a space.
- **`end`:** Sets what is printed at the end. The default is a new line.

## Raw strings

Prefixing a string with `r` treats backslashes as ordinary characters. This is useful for Windows-style paths.

```python
path = r"C:\Users\Student\Projects"
print(path)
```

---

# Lecture 6 — Variables and Data Types

## What is a variable?

A variable is a name that refers to a value. It lets a program store information and use or update it later.

```python
robot_name = "TARS"
battery_percent = 85
battery_voltage = 12.4

print(robot_name)
print(battery_percent)
print(battery_voltage)
```

## Basic data types

| Type | Stores | Examples |
| --- | --- | --- |
| `str` | Text | `"TARS"`, `"robot"` |
| `int` | Whole numbers | `85`, `-2`, `0` |
| `float` | Numbers with a decimal part | `12.4`, `0.5` |
| `bool` | `True` or `False` | `True`, `False` |

## Checking a value's type

```python
distance_cm = 18.5
count = 4
robot_name = "TARS"
is_moving = True

print(type(distance_cm))
print(type(count))
print(type(robot_name))
print(type(is_moving))
```

The `type()` function reports a value's type. These examples produce `float`, `int`, `str` and `bool` respectively.

## Variable naming rules

- A name can contain letters, digits and underscores.
- It cannot start with a digit and cannot contain spaces.
- Names are case-sensitive: `speed` and `Speed` are different.
- Do not use Python keywords such as `if`, `for` or `class` as variable names.
- Choose meaningful names, such as `motor_speed` instead of `ms`.

## Updating a variable

```python
battery = 85
print(battery)

battery = 72
print(battery)
```

The second assignment updates the value associated with `battery`. The output is `85` followed by `72`.

## Multiple assignment

```python
x, y, z = 10, 20, 30
print(x, y, z)

left = right = 0
print(left, right)
```

## Robotics example

```python
robot_name = "TARS"
battery_voltage = 11.8
distance_cm = 24
obstacle_detected = False

print("Robot:", robot_name)
print("Battery voltage:", battery_voltage, "V")
print("Distance:", distance_cm, "cm")
print("Obstacle:", obstacle_detected)
```

A robot name is text (`str`), a voltage measurement may be a `float`, a whole-number count can be an `int`, and a yes/no state can be a `bool`. The appropriate type depends on how the data is represented.

---

# Revision and Practice

## Key terms

- **Programming:** Writing instructions for a computer.
- **Python:** A high-level, general-purpose programming language.
- **Module:** Reusable code stored in a Python file.
- **pip:** A tool for installing and managing Python packages.
- **Comment:** A note ignored during execution.
- **Escape sequence:** A backslash-based special character representation.
- **Variable:** A name that refers to a value.
- **Data type:** Describes the kind of value, such as `str`, `int`, `float` or `bool`.

## Practice questions

1. What is a programming language? Give three examples.
2. Give three reasons Python is popular.
3. What is a module?
4. Write a command to install NumPy using pip.
5. What does `print()` do?
6. What is the purpose of a comment? Write one.
7. What do the escape sequences `\n` and `\t` represent?
8. Identify the types of: `42`, `3.14`, `"robot"`, `True`.
9. Why is `battery_voltage` a clearer variable name than `bv`?
10. Predict the output of the code below.

```python
battery = 90
print(battery)
battery = 65
print(battery)
```

## Mini assignment — Robot status display

Write a program that stores and displays the following:

- Robot name: `TARS`
- Battery percentage: `80`
- Battery voltage: `12.2`
- Number of sensors: `4`
- Obstacle detected: `False`

Requirements:

- Use meaningful variable names and suitable data types.
- Add at least two useful comments.
- Display each value with a clear label.

## Self-check answers

1. A formal language for computer instructions; examples include Python, C and Java.
2. Readable syntax, wide range of uses and a large library ecosystem.
3. A Python file containing reusable code.
4. `python -m pip install numpy` (or `py -m pip install numpy` on Windows).
5. Displays values in the output.
6. Documents code; for example: `# Read battery level`.
7. New line and horizontal tab.
8. `int`, `float`, `str`, `bool`.
9. It is easier to understand and maintain.
10. It prints `90` and then `65` on separate lines.

---

## Recommended next step

Complete the mini assignment without copying a solution. Then upload your code and these notes to your GitHub learning repository under:

`Month-01-Python-ML/Day-01/`

**Source:** CodeWithHarry, Python for Beginners / #100DaysOfCode, first six lesson topics.

