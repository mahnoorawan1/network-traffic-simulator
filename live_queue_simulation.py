import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -----------------------------
# CONFIGURATION
# -----------------------------
simulation_time = 300
service_rate = 0.8
buffer_size = 10
arrival_rate = 0.6

# -----------------------------
# STATE VARIABLES
# -----------------------------
queue = []
time_data = []
queue_lengths = []

arrived = 0
processed = 0
dropped = 0

total_delay = 0

# -----------------------------
# FIGURE SETUP
# -----------------------------
fig, ax = plt.subplots()
line, = ax.plot([], [])

# Live metrics text
txt_metrics = ax.text(0.02, 0.95, "", transform=ax.transAxes, verticalalignment='top')

ax.set_xlim(0, simulation_time)
ax.set_ylim(0, buffer_size + 5)
ax.set_title("Live Queue Simulation with Metrics")
ax.set_xlabel("Time")
ax.set_ylabel("Queue Length")

# -----------------------------
# INIT FUNCTION
# -----------------------------
def init():
    line.set_data([], [])
    txt_metrics.set_text("")
    return line, txt_metrics

# -----------------------------
# UPDATE FUNCTION (CORE ANIMATION)
# -----------------------------
def update(frame):
    global queue, arrived, processed, dropped, total_delay

    time = frame

    # Packet Arrival
    if random.random() < arrival_rate:
        arrived += 1
        if len(queue) < buffer_size:
            queue.append(time)
        else:
            dropped += 1

    # Packet Processing
    if queue and random.random() < service_rate:
        arrival_time = queue.pop(0)
        delay = time - arrival_time
        total_delay += delay
        processed += 1

    # Store data
    time_data.append(time)
    queue_lengths.append(len(queue))

    # Update plot line
    line.set_data(time_data, queue_lengths)

    # Calculate live metrics
    loss_rate = dropped / arrived if arrived > 0 else 0
    throughput = processed / (time + 1)
    avg_delay = total_delay / processed if processed > 0 else 0

    # Update metrics text
    txt_metrics.set_text(
        f"Arrived: {arrived}\n"
        f"Processed: {processed}\n"
        f"Dropped: {dropped}\n"
        f"Loss: {loss_rate:.2f}\n"
        f"Throughput: {throughput:.2f}\n"
        f"Avg Delay: {avg_delay:.2f}"
    )

    return line, txt_metrics

# -----------------------------
# RUN ANIMATION
# -----------------------------
ani = FuncAnimation(
    fig,
    update,
    frames=simulation_time,
    init_func=init,
    interval=50,
    repeat=False
)

plt.show()

# -----------------------------
# FINAL METRICS AFTER ANIMATION
# -----------------------------
loss_rate = dropped / arrived if arrived > 0 else 0
throughput = processed / simulation_time
avg_queue = sum(queue_lengths) / len(queue_lengths) if queue_lengths else 0
avg_delay = total_delay / processed if processed > 0 else 0

print("\n===== FINAL RESULTS (LIVE SIMULATION) =====\n")
print(f"Arrived Packets   : {arrived}")
print(f"Processed Packets : {processed}")
print(f"Dropped Packets   : {dropped}")
print(f"Loss Rate         : {loss_rate:.3f}")
print(f"Throughput        : {throughput:.3f}")
print(f"Avg Queue Length  : {avg_queue:.3f}")
print(f"Avg Delay         : {avg_delay:.3f}")
