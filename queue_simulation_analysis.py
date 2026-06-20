import random
import matplotlib.pyplot as plt

# -----------------------------
# CONFIGURATION
# -----------------------------
simulation_time = 1000
service_rate = 0.8   # mu
buffer_size = 10

# Traffic scenarios
scenarios = {
    "Low": 0.3,
    "Medium": 0.6,
    "High": 0.9
}

# -----------------------------
# SIMULATION FUNCTION
# -----------------------------
def run_sim(arrival_rate):
    queue = []
    arrived = processed = dropped = 0
    total_delay = 0
    queue_lengths = []
    delays = []

    for time in range(simulation_time):

        # Packet Arrival
        if random.random() < arrival_rate:
            arrived += 1
            if len(queue) < buffer_size:
                queue.append(time)  # store arrival time
            else:
                dropped += 1

        # Packet Processing
        if queue and random.random() < service_rate:
            arrival_time = queue.pop(0)
            delay = time - arrival_time
            total_delay += delay
            delays.append(delay)
            processed += 1

        queue_lengths.append(len(queue))

    # Metrics
    loss_rate = dropped / arrived if arrived > 0 else 0
    throughput = processed / simulation_time
    avg_queue = sum(queue_lengths) / len(queue_lengths)
    avg_delay = total_delay / processed if processed > 0 else 0

    return {
        "arrived": arrived,
        "processed": processed,
        "dropped": dropped,
        "loss_rate": loss_rate,
        "throughput": throughput,
        "avg_queue": avg_queue,
        "avg_delay": avg_delay,
        "queue_lengths": queue_lengths,
        "delays": delays
    }

# -----------------------------
# RUN ALL SCENARIOS
# -----------------------------
results = {}

for label, rate in scenarios.items():
    results[label] = run_sim(rate)

# -----------------------------
# PRINT RESULTS
# -----------------------------
print("\n===== SIMULATION RESULTS =====\n")

for label, res in results.items():
    print(f"--- {label} Traffic ---")
    print(f"Arrived Packets   : {res['arrived']}")
    print(f"Processed Packets : {res['processed']}")
    print(f"Dropped Packets   : {res['dropped']}")
    print(f"Loss Rate         : {res['loss_rate']:.3f}")
    print(f"Throughput        : {res['throughput']:.3f}")
    print(f"Avg Queue Length  : {res['avg_queue']:.3f}")
    print(f"Avg Delay         : {res['avg_delay']:.3f}")
    print()

# -----------------------------
# GRAPH 1: Queue Length vs Time (Medium Traffic)
# -----------------------------
plt.figure()
plt.plot(results["Medium"]["queue_lengths"])
plt.title("Queue Length vs Time (Medium Traffic)")
plt.xlabel("Time")
plt.ylabel("Queue Length")
plt.show()

# -----------------------------
# GRAPH 2: Traffic vs Packet Loss
# -----------------------------
labels = list(results.keys())
losses = [results[k]["loss_rate"] for k in labels]

plt.figure()
plt.plot(labels, losses)
plt.title("Packet Loss vs Traffic Load")
plt.xlabel("Traffic Level")
plt.ylabel("Loss Rate")
plt.show()

# -----------------------------
# GRAPH 3: Traffic vs Average Delay
# -----------------------------
delays_avg = [results[k]["avg_delay"] for k in labels]

plt.figure()
plt.plot(labels, delays_avg)
plt.title("Average Delay vs Traffic Load")
plt.xlabel("Traffic Level")
plt.ylabel("Delay")
plt.show()

# -----------------------------
# GRAPH 4: Delay Distribution (Medium Traffic)
# -----------------------------
plt.figure()
plt.hist(results["Medium"]["delays"], bins=20)
plt.title("Delay Distribution (Medium Traffic)")
plt.xlabel("Delay")
plt.ylabel("Frequency")
plt.show()
