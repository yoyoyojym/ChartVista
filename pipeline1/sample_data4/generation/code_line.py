import matplotlib.pyplot as plt
import numpy as np

# Data extraction
# QC Model Performance
qc_model_labels = ['QCM1', 'QCM2', 'QCM3', 'QCM4']
# Estimated values based on visual inspection
model_metric_a = [24, 35, 30, 27]  # Beige/Yellow
model_metric_b = [86, 79, 85, 88]  # Orange/Salmon
model_metric_c = [59, 62, 60, 65]  # Light Blue

# QCAlgorithm Performance
qc_algo_labels = ['QCA1', 'QCA2', 'QCA3', 'QCA4']
algo_metric_a = [14, 19, 22, 18]   # Beige/Yellow
algo_metric_b = [72, 68, 70, 66]   # Orange/Salmon
algo_metric_c = [81, 85, 89, 78]   # Light Blue

OUTPUT_PATH = "output_line.png"

# Create subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Plot 1: QC Model Performance
ax1.plot(qc_model_labels, model_metric_a, marker='o', label='Metric A', color='#FFF8DC', linewidth=2, markeredgecolor='black', markersize=6)
ax1.plot(qc_model_labels, model_metric_b, marker='s', label='Metric B', color='#E9967A', linewidth=2, markeredgecolor='black', markersize=6)
ax1.plot(qc_model_labels, model_metric_c, marker='^', label='Metric C', color='#E0FFFF', linewidth=2, markeredgecolor='black', markersize=6)

ax1.set_title("QC Model Performance", fontsize=14)
ax1.set_ylabel("Values", fontsize=12)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend()
ax1.set_ylim(0, 100)

# Plot 2: QCAlgorithm Performance
ax2.plot(qc_algo_labels, algo_metric_a, marker='o', label='Metric A', color='#FFF8DC', linewidth=2, markeredgecolor='black', markersize=6)
ax2.plot(qc_algo_labels, algo_metric_b, marker='s', label='Metric B', color='#E9967A', linewidth=2, markeredgecolor='black', markersize=6)
ax2.plot(qc_algo_labels, algo_metric_c, marker='^', label='Metric C', color='#E0FFFF', linewidth=2, markeredgecolor='black', markersize=6)

ax2.set_title("QCAlgorithm Performance", fontsize=14)
ax2.set_ylabel("Values", fontsize=12)
ax2.grid(True, linestyle='--', alpha=0.6)
# Legend is generally redundant if identical, but including for completeness or just on first plot
# ax2.legend()
ax2.set_ylim(0, 100)

plt.tight_layout()
plt.savefig(OUTPUT_PATH)
plt.close()