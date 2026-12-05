# Disk Scheduling Simulator

A Python-based web application that demonstrates three disk scheduling algorithms: **First-Come, First-Served (FCFS)**, **Shortest Seek Time First (SSTF)**, and **SCAN (Elevator Algorithm)**. The simulator lets users enter disk requests and compare how each algorithm services them and how much total head movement is required.

## Project Overview

This project was developed as an educational demonstration of disk scheduling in operating systems. It provides an interactive interface for entering an initial disk-head position, a queue of cylinder requests, the disk's cylinder range, and the initial direction for the SCAN algorithm.

After submitting the inputs, the application calculates the service sequence and total head movement for all three algorithms.

## Features

- Simulates FCFS, SSTF, and SCAN disk scheduling.
- Accepts a starting head position and a comma-separated request queue.
- Allows the user to define the minimum and maximum cylinder numbers.
- Lets the user choose the initial SCAN direction (left or right).
- Displays each algorithm's service sequence and head-movement results.
- Validates inputs, including cylinder-range limits and required values.
- Uses a browser-based interface powered by a Python Flask backend.

## Disk Scheduling Algorithms

### 1. First-Come, First-Served (FCFS)

FCFS processes disk requests in the exact order they are received. It is straightforward and fair in terms of request arrival order, but it may result in substantial head movement.

### 2. Shortest Seek Time First (SSTF)

SSTF selects the pending request closest to the current head position. It can reduce total head movement compared with FCFS, although requests farther away may wait longer. When two requests are equally distant, this implementation uses the lower cylinder number as the tie-breaker.

### 3. SCAN (Elevator Algorithm)

SCAN moves the disk head in the selected direction, servicing requests along the way. It continues to the corresponding disk boundary before reversing direction to service requests on the other side. This behavior is similar to an elevator moving in one direction before changing direction.

## Requirements

- Python 3.9 or newer
- pip (Python package installer)
- A modern web browser

## Installation and Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/jcvalencia13/disk-scheduling-system.git
   ```

2. **Open the project folder**
   ```bash
   cd disk-scheduling-system
   ```

3. **Install the required dependency**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open the simulator**

   In your browser, visit:

   ```
   http://127.0.0.1:5000
   ```

## How to Use

1. Enter the initial disk-head position.
2. Enter the disk cylinder requests as comma-separated numbers (for example: `98, 183, 37, 122, 14, 124, 65, 67`).
3. Set the minimum and maximum cylinder values for the disk.
4. Select the initial SCAN direction: **left** or **right**.
5. Submit the inputs to run the simulation.
6. Compare the service sequences and total head movement shown for FCFS, SSTF, and SCAN.

All head positions and requests must be within the specified cylinder range. At least one request is required.

## Project Structure

```text
disk-scheduling-system/
├── app.py                  # Flask application and API route
├── disk_algorithms.py      # FCFS, SSTF, and SCAN implementations
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html          # Web interface
├── static/
│   ├── app.js              # Frontend behavior and API requests
│   └── style.css           # Interface styling
└── tests/
    └── test_algorithms.py  # Algorithm tests
```

## API Endpoint

The application provides a backend endpoint for running the simulations:

- **Method:** `POST`
- **Endpoint:** `/api/simulate`
- **Content type:** `application/json`

Example request body:

```json
{
  "head": 53,
  "requests": "98, 183, 37, 122, 14, 124, 65, 67",
  "min_cylinder": 0,
  "max_cylinder": 199,
  "direction": "right"
}
```

A successful response contains the results for all three algorithms, including each service sequence, movement steps, and total movement. Invalid inputs return an error response with HTTP status code `400`.

## Running the Tests

To run the algorithm tests, execute:

```bash
python -m unittest discover -s tests
```

## Technologies Used

- **Python** — algorithm implementation and backend logic
- **Flask** — web application framework
- **HTML** — page structure
- **CSS** — interface styling
- **JavaScript** — frontend interactions and communication with the backend

## Educational Purpose

This simulator is intended for learning and demonstrating how disk scheduling algorithms handle the same set of disk requests. It can be used to observe differences in request order and total head movement. The results depend on the supplied inputs and, for SCAN, the selected initial direction.
