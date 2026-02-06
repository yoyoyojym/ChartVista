import matplotlib.pyplot as plt

# Data from the image
labels = ['Classical', 'Jazz', 'Pop', 'Rock']
sizes = [30.0, 26.7, 20.0, 23.3]
colors = ['#ff1493', '#dbb082', '#1e90ff', '#00ffff']  # Approximate colors: Hot Pink, Tan, Dodger Blue, Cyan

# Create the plot
fig, ax = plt.subplots(figsize=(10, 8))
wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', 
                                  startangle=140, colors=colors, textprops=dict(color="black"))

# Set aspect ratio to be equal so that pie is drawn as a circle.
ax.axis('equal')  

# Title
plt.title("Music Genres Popularity", fontsize=16)

# Legend
ax.legend(wedges, labels,
          title="Genres",
          loc="center left",
          bbox_to_anchor=(0.9, 0, 0.5, 1))

# Output path
OUTPUT_PATH = "output_pie.png"
plt.tight_layout()
plt.savefig(OUTPUT_PATH)
plt.close()