import matplotlib.pyplot as plt
import numpy as np

# Data from the chart
categories = ['FCU', 'BCU']
set1_values = [0, 0]
set2_values = [10, 10]
set3_values = [100, 120]

# Setup for grouped bar chart
x = np.arange(len(categories))
width = 0.2  # Width of the bars

fig, ax = plt.subplots(figsize=(8, 6))

# Plotting the bars
rects1 = ax.bar(x - width, set1_values, width, label='Set 1', color='#1f77b4')
rects2 = ax.bar(x, set2_values, width, label='Set 2', color='#ff7f0e')
rects3 = ax.bar(x + width, set3_values, width, label='Set 3', color='#2ca02c')

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_ylabel('Power Efficiency (Tops/sec/W)', fontsize=12)
ax.set_xlabel('Applications', fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.15), ncol=2, frameon=True, borderpad=1)

# Add labels on top of bars
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate('{}'.format(height),
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=11)

autolabel(rects1)
autolabel(rects2)
autolabel(rects3)

# Adjust layout and save
plt.tight_layout()
OUTPUT_PATH = "output_bar.png"
plt.savefig(OUTPUT_PATH)
plt.close()