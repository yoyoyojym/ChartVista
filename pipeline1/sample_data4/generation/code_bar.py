import matplotlib.pyplot as plt
import numpy as np

# Data extraction from the image
# Left Chart: QC Model Performance
labels_model = ['QCM1', 'QCM2', 'QCM3', 'QCM4']
metric_a_model = [24, 35, 30, 27]  # Approximate values based on bar heights
metric_b_model = [86, 79, 85, 88]
metric_c_model = [59, 62, 60, 65]

# Right Chart: QCAlgorithm Performance
labels_algo = ['QCA1', 'QCA2', 'QCA3', 'QCA4']
metric_a_algo = [14, 19, 22, 18]
metric_b_algo = [72, 68, 70, 66]
metric_c_algo = [81, 85, 89, 78]

# Setup for plotting
x = np.arange(len(labels_model))  # label locations
width = 0.25  # width of the bars

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Colors matching the image
color_a = '#FFF8DC'  # Light cream/yellow
color_b = '#E9967A'  # Salmon/orange
color_c = '#E0FFFF'  # Light cyan

# --- Plotting Left Chart (QC Model Performance) ---
rects1 = ax1.bar(x - width, metric_a_model, width, label='Metric A', color=color_a)
rects2 = ax1.bar(x, metric_b_model, width, label='Metric B', color=color_b)
rects3 = ax1.bar(x + width, metric_c_model, width, label='Metric C', color=color_c)

ax1.set_ylabel('Values', fontsize=12)
ax1.set_title('QC Model Performance', fontsize=14)
ax1.set_xticks(x)
ax1.set_xticklabels(labels_model)
# Add legend only to the first plot but position it to look shared or just inside
ax1.legend(loc='upper left', bbox_to_anchor=(0.05, 1.1))

# --- Plotting Right Chart (QCAlgorithm Performance) ---
rects4 = ax2.bar(x - width, metric_a_algo, width, label='Metric A', color=color_a)
rects5 = ax2.bar(x, metric_b_algo, width, label='Metric B', color=color_b)
rects6 = ax2.bar(x + width, metric_c_algo, width, label='Metric C', color=color_c)

ax2.set_ylabel('Values', fontsize=12)
ax2.set_title('QCAlgorithm Performance', fontsize=14)
ax2.set_xticks(x)
ax2.set_xticklabels(labels_algo)

# --- Helper function to attach labels ---
def autolabel(rects, ax):
    """Attach a text label above each bar in *rects*, displaying its height."""
    for rect in rects:
        height = rect.get_height()
        # Optional: Add text labels on bars. Commented out to match clean look of original image,
        # but can be enabled if desired.
        # ax.annotate('{}'.format(height),
        #             xy=(rect.get_x() + rect.get_width() / 2, height),
        #             xytext=(0, 3),  # 3 points vertical offset
        #             textcoords="offset points",
        #             ha='center', va='bottom', fontsize=8)

# Apply labels if needed (not strictly visible in source image, so omitted for visual fidelity)
# autolabel(rects1, ax1)
# autolabel(rects2, ax1)
# ... etc

plt.tight_layout()

OUTPUT_PATH = "output_bar.png"
plt.savefig(OUTPUT_PATH)
print(f"Chart saved to {OUTPUT_PATH}")