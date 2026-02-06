import matplotlib.pyplot as plt

# Data extraction
genres = ['Classical', 'Jazz', 'Rock', 'Pop']
popularity = [30.0, 26.7, 23.3, 20.0]
colors = ['#FF1493', '#DEB887', '#00FFFF', '#1E90FF']  # Colors approximated from image

# Create figure and axis
fig, ax = plt.subplots(figsize=(10, 6))

# Create bar chart
bars = ax.bar(genres, popularity, color=colors, edgecolor='grey')

# Customize chart
ax.set_title('Music Genres Popularity', fontsize=16, pad=20)
ax.set_xlabel('Music Genres', fontsize=12)
ax.set_ylabel('Percentage (%)', fontsize=12)
ax.set_ylim(0, 35)  # Set y-limit slightly higher for label space

# Add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{height}%',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

# Add grid for readability
ax.grid(axis='y', linestyle='--', alpha=0.7)

# Layout adjustment
plt.tight_layout()

# Save output
OUTPUT_PATH = "output_bar.png"
plt.savefig(OUTPUT_PATH)
plt.close()