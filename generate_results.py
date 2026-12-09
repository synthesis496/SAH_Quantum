import os
import json
import matplotlib.pyplot as plt
from sahq_product import SAHQ
from sahq_correct import Corrector
from sahq_core import fib_time

os.makedirs("results", exist_ok=True)

sahq = SAHQ()
report = sahq.report(x0=15, n_ticks=12, n_iter=100)

with open("results/sahq_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2, default=str)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

for x_init in (15, 29, -12):
    traj = Corrector().decay_trajectory(x_init)
    ax1.plot(traj, marker="o", markersize=4, label=f"x0 = {x_init}")
ax1.axhline(0, color="gray", linestyle="--", linewidth=0.8)
ax1.set_title("State Decay Trajectory to Zero")
ax1.set_xlabel("Correction Step")
ax1.set_ylabel("State Value")
ax1.legend()
ax1.grid(True, alpha=0.3)

ticks = fib_time(10, tau=1.0)
ax2.plot(range(1, len(ticks) + 1), ticks, color="purple", marker="s")
ax2.set_title("Fibonacci-Time Progression (tau=1.0)")
ax2.set_xlabel("Tick Index")
ax2.set_ylabel("Scaled Time")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("results/simulation_plots.png", dpi=150)
print("Generated results/sahq_report.json and results/simulation_plots.png")
