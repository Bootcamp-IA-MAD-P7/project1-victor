# F5 Taximeter

## Description

F5 Taximeter is a Python CLI (Command Line Interface) application that simulates the basic behavior of a taxi meter.

The program allows users to:

* Start a taxi trip
* Calculate the fare while the taxi is moving
* Calculate the fare while the taxi is stopped
* Finish the trip and display the total price
* Start new trips without closing the application

The fare system works in real time using a timer:

* Moving rate: **0.05 € per second**
* Stopped rate: **0.02 € per second**

---

# Requirements

Before running the project, make sure you have installed:

* Python 3.10 or higher


# Project Structure

```text
project-folder/
│
├── main.py
└── README.md
```

---

# How to Run the Program

## 1. Clone the repository

```bash
git clone <repository-url>
```

## 2. Open the project folder

```bash
cd project-folder
```

## 3. Run the application

```bash
python main.py
```

Or, depending on your system:

```bash
python3 main.py
```

---

# Program Instructions

When the program starts, a menu will appear:

```text
1. Start trip
2. Exit
```

## During a trip

If the taxi is moving:

```text
1. Stop
2. Finish trip
```

If the taxi is stopped:

```text
1. Move
2. Finish trip
```

The program continuously calculates:

* Total cost
* Moving time
* Stopped time
* Current taxi state

When the trip finishes, the total fare is displayed.

---

# Technologies Used

* Python 3

# Demo

![CLI Demo](assets/demo.gif)
