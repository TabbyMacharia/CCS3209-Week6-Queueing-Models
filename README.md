# CCS3209 Week 6 Laboratory: Queueing Models – Analytical and Simulation

## Overview

This project contains the practical work completed for the CCS3209 Week 6 laboratory on Queueing Models. It explores analytical queueing theory and Python-based simulation techniques to study customer arrivals, waiting times, queue lengths, server utilization, and staffing decisions.

The laboratory applies queueing models to a banking service scenario and compares different service configurations to understand how staffing levels and service-time variability affect system performance.

## Objectives

- Understand the fundamentals of queueing theory.
- Calculate queueing performance measures using analytical methods.
- Implement a manual queue simulation.
- Develop a discrete-event simulation using Python.
- Compare analytical results with simulation results.
- Evaluate staffing alternatives using waiting-time targets and operating costs.

## Project Structure

```text
CCS3209_Week6_Lab/
│
├── analytical.py       # Analytical queueing calculations
├── hand_queue.py      # Manual queue simulation
├── queue_des.py       # Discrete-event queue simulation
├── experiments.py     # Multiple simulation replications and cost analysis
│
├── README.md          # Project documentation
```

## Technologies Used

- **Python 3**
- Python standard libraries, including `math`, `random`, `statistics`, `heapq`, and `collections`
- Visual Studio Code / PyCharm / terminal for development and execution

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/TabbyMacharia/CCS3209-Week6-Queueing-Models.git
```

### 2. Navigate into the project directory

```bash
cd CCS3209-Week6-Queueing-Models
```

### 3. Run the Python programs

Execute each file using Python:

```bash
python analytical.py
python hand_queue.py
python queue_des.py
python experiments.py
```

On Windows, you can also use:

```powershell
py analytical.py
py hand_queue.py
py queue_des.py
py experiments.py
```

## Queueing Models and Experiments

The laboratory investigates the following configurations:

- **M/M/1:** One server with Poisson arrivals and exponential service times.
- **M/M/2:** Two servers with Poisson arrivals and exponential service times.
- **M/D/1:** One server with Poisson arrivals and deterministic service times.

The experiments compare baseline and high-demand conditions using multiple independent simulation replications. Performance measures include server utilization, average queue length, average waiting time, confidence intervals, and estimated hourly operating costs.

## Key Findings

The experiments demonstrate that:

- Increasing customer demand can significantly increase queue lengths and waiting times.
- Adding a second server can reduce waiting times and improve service capacity.
- Deterministic service times can reduce waiting compared with exponential service times under similar baseline conditions.
- Staffing decisions should consider both customer waiting times and operating costs.

## Author

**Student:** Tabitha Macharia  
**Course:** CCS3209 – Simulation  
**Laboratory:** Week 6 – Queueing Models: Analytical and Simulation

---

*This repository contains academic laboratory work completed for learning and practical demonstration of queueing theory and simulation using Python.*
