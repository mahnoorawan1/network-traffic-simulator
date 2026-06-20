# Router Packet Queue Simulator

A discrete-event simulation of a network router's packet queueing system, modeling packet arrivals, buffer constraints, and processing behavior under varying traffic loads.

## Overview

This project simulates how a router handles incoming network packets when its buffer has limited capacity. It models packet arrivals as a probabilistic process, queues packets in a buffer of fixed size, processes them based on a service rate, and drops packets when the buffer is full, mirroring real-world router congestion behavior.

The simulation evaluates network performance across three traffic load scenarios (Low, Medium, High) and reports key networking metrics.

## Features

- Discrete-event simulation of packet arrival and processing
- Configurable arrival rate, service rate, and buffer size
- Performance evaluation under Low, Medium, and High traffic loads
- Live animated visualization of queue length over time
- Statistical analysis with multiple result plots

## Metrics Calculated

- **Throughput** — rate of successfully processed packets
- **Packet Loss Rate** — proportion of packets dropped due to buffer overflow
- **Average Queue Length** — mean number of packets waiting in the buffer
- **Average Delay** — mean time a packet spends in the queue before processing

## Files

| File | Description |
|---|---|
| `queue_simulation_analysis.py` | Runs the simulation across Low/Medium/High traffic scenarios and generates statistical plots (queue length over time, packet loss vs. traffic load, average delay vs. traffic load, delay distribution histogram) |
| `live_queue_simulation.py` | Runs a single live, animated simulation showing real-time queue length and metrics as the simulation executes |

## Technologies Used

- Python 3
- Matplotlib (including `FuncAnimation` for live visualization)

## How to Run

1. Install the required dependency:
   ```
   pip install matplotlib
   ```
2. Run the statistical analysis simulation:
   ```
   python queue_simulation_analysis.py
   ```
3. Run the live animated simulation:
   ```
   python live_queue_simulation.py
   ```

## How It Works

Each simulation step represents one unit of time. At every step:
1. A packet may arrive based on a configured arrival probability (arrival rate)
2. If the buffer has space, the packet is queued; otherwise it is dropped
3. A queued packet may be processed based on a configured service probability (service rate)
4. Queue length, delay, and loss statistics are recorded for analysis

This models the same congestion dynamics found in real routers: when arrival rate exceeds service rate for sustained periods, queue length grows and packet loss increases, exactly the throughput/delay/loss tradeoffs studied in network performance analysis.

## Possible Future Improvements

- Add multiple router nodes to simulate a multi-hop network path
- Support priority-based queueing (QoS simulation)
- Export results to CSV for further analysis
