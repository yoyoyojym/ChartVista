import matplotlib.pyplot as plt
import numpy as np

# Data extraction
# Left Chart: Box plot data (Approximating median values for bar chart representation)
# Categories: Speech Recognition, Eye-Tracking, Gesture Control, Brain-Computer Interface, Wearable Devices
# Box plot medians estimated visually:
hmi_categories = ['Speech Recognition', 'Eye-Tracking', 'Gesture Control', 'Brain-Computer Interface', 'Wearable Devices']
hmi_values = [70, 200, 300, 250, 180]  # Estimated medians from the box plots

# Right Chart: Bar chart with error bars
# Categories: Movement Efficiency, Cognitive Load, Satisfaction Level, Error Rate
ux_categories = ['Movement Efficiency', 'Cognitive Load', 'Satisfaction Level', 'Error Rate']
ux_values = [120, 90, 180, 240]
ux_errors = [30, 20, 50, 60]  # Estimated error bar lengths (half length)

# Create subplots
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

# Plot 1: Human-Machine Interaction Overview (Converted from Box Plot to Bar Chart)
bars1 = axes[0].bar(hmi_categories, hmi_values, color='skyblue', edgecolor='black', alpha=0.7)
axes[0].set_title('Human-Machine Interaction Overview (Median Estimates)', fontsize=14)
axes[0].set_ylabel('Values', fontsize=12)
axes[0].grid(axis='y', linestyle='--', alpha=0.7)

# Add value labels for Plot 1
for bar in bars1:
    height = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2., height,
                 f'{int(height)}',
                 ha='center', va='bottom')

# Rotate x-labels for better readability if needed, though originals are flat
axes[0].tick_params(axis='x', labelsize=9)

# Plot 2: User Experience Metrics (Recreation of Bar Chart with Error Bars)
bars2 = axes[1].bar(ux_categories, ux_values, yerr=ux_errors, capsize=10, 
                    color='#5D9BC9', ecolor='black')
axes[1].set_title('User Experience Metrics', fontsize=14)
axes[1].set_ylabel('Values', fontsize=12)
axes[1].grid(axis='y', linestyle='-', alpha=0.5)

# Rotate x-labels for Plot 2 as seen in original
plt.setp(axes[1].get_xticklabels(), rotation=45, ha="right")

# Add value labels for Plot 2
for bar in bars2:
    height = bar.get_height()
    # Positioning text slightly above the error bar might be too high, so placing it near the top of the bar
    # Or we can skip labels to match the cleaner look of the right chart, but instructions ask for labels.
    axes[1].text(bar.get_x() + bar.get_width()/2., height + 5,
                 f'{int(height)}',
                 ha='center', va='bottom', color='white', fontweight='bold')

# Final Layout Adjustment
plt.tight_layout()

# Save output
OUTPUT_PATH = 'output_bar.png'
plt.savefig(OUTPUT_PATH)
plt.close()