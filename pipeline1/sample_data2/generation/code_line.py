import matplotlib.pyplot as plt
import numpy as np

# Data
applications = ['FCU', 'BCU']
set1 = [0, 0]
set2 = [10, 10]
set3 = [100, 120]

# Create the plot
fig, ax = plt.subplots(figsize=(8, 6))

# Plot lines
x = np.arange(len(applications))
ax.plot(x, set1, marker='o', linestyle='-', label='Set 1', color='#1f77b4', linewidth=2)
ax.plot(x, set2, marker='o', linestyle='-', label='Set 2', color='#ff7f0e', linewidth=2)
ax.plot(x, set3, marker='o', linestyle='-', label='Set 3', color='#2ca02c', linewidth=2)

# Add data labels
for i, val in enumerate(set1):
    ax.annotate(str(val), xy=(x[i], val), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=10)
for i, val in enumerate(set2):
    ax.annotate(str(val), xy=(x[i], val), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=10)
for i, val in enumerate(set3):
    ax.annotate(str(val), xy=(x[i], val), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=10)

# Formatting
ax.set_xticks(x)
ax.set_xticklabels(applications)
ax.set_xlabel('Applications', fontsize=12)
ax.set_ylabel('Power Efficiency (Tops/sec/W)', fontsize=12)
ax.set_ylim(0, 130)  # Adjust ylim to accommodate the highest label
ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.15), ncol=3)
ax.grid(True, linestyle='--', alpha=0.5)

# Save output
plt.tight_layout()
OUTPUT_PATH = "output_line.png"
plt.savefig(OUTPUT_PATH)
plt.close()