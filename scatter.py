import matplotlib.pyplot as plt

# Data
hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 40, 50, 55, 65, 70, 85, 95]

# Create figure
plt.figure(figsize=(8, 5))

# Scatter plot
plt.scatter(
    hours,
    marks,
    s=100,           # Marker size
    c='blue',        # Color
    marker='o',      # Marker style
    alpha=0.7,       # Transparency
    edgecolors='black',
    linewidths=1.5,
    label='Students'
)

# Title and labels
plt.title("Study Hours vs Marks", fontsize=16)
plt.xlabel("Study Hours", fontsize=12)
plt.ylabel("Marks", fontsize=12)

# Axis limits
plt.xlim(0, 9)
plt.ylim(30, 100)

# Custom ticks
plt.xticks(range(0, 10))
plt.yticks(range(30, 101, 10))

# Grid
plt.grid(True)

# Legend
plt.legend()

# Text annotation
plt.annotate(
    "Top Score",
    xy=(8, 95),
    xytext=(6, 90),
    arrowprops=dict(arrowstyle="->")
)

# Layout adjustment
plt.tight_layout()

# Save figure
# plt.savefig("scatter_plot.png")

# Show plot
plt.show()