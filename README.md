
# Virtual Memory Simulator – Page Replacement Module

## Project Overview

This module is part of the Virtual Memory Simulator developed for the Operating Systems course.

It demonstrates how an operating system manages memory by replacing pages when available memory frames are full.

## Implemented Algorithms

The module implements four page replacement algorithms:

1. FIFO (First In, First Out)
2. LRU (Least Recently Used)
3. Optimal Page Replacement
4. Clock (Second Chance)

## Features

- Simulates page replacement.
- Displays page hits and page faults.
- Shows the frames at each step.
- Identifies replaced pages.
- Calculates page fault rates.
- Validates user inputs.
- Compares the performance of four algorithms.
- Displays a graphical performance chart.

## Project Structure

```text
OS_Virtual_Memory_Simulator/
│
├── modules/
│   └── page_replacement.py
│
├── tests/
│   └── test_page_replacement.py
│
├── main.py
├── comparison_chart.py
└── README.md
```

## Requirements

- Python 3
- Matplotlib

## Installation

Install Matplotlib using:

```bash
python -m pip install matplotlib
```

## Running the Simulator

Run the main program:

```bash
python main.py
```

## Running the Comparison Chart

```bash
python comparison_chart.py
```

## Running Unit Tests

```bash
python -m unittest discover -s tests -v
```

## Shared Interface

The module provides a shared function:

```python
simulate_page_replacement(reference_string, frame_count, algorithm)
```

Example:

```python
result = simulate_page_replacement(
    [1, 2, 3, 1, 2, 4],
    3,
    "FIFO"
)
```

Supported algorithm names:

- FIFO
- LRU
- OPTIMAL
- CLOCK

## Testing

Unit tests are provided in the tests folder to check the algorithms, input validation and empty reference strings.

## Conclusion

This module demonstrates how different page replacement algorithms work and how their performance can be compared using page hits, page faults and fault rates.
