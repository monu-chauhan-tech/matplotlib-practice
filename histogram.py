import matplotlib.pyplot as plt

# Data
marks = [45, 56, 67, 78, 89, 90, 45, 56, 67, 78,
         88, 92, 34, 45, 67, 78, 89, 90, 100]

# Create histogram
plt.figure(figsize=(8, 5))
plt.hist(
    marks,              # Data
    bins=10,            # Number of intervals
    density=False,      # Frequency count
    cumulative=False,   # Cumulative histogram
    histtype='bar',     # bar, barstacked, step, stepfilled
    align='mid',        # left, mid, right
    rwidth=0.9,         # Bar width
    orientation='vertical',
    alpha=0.7,          # Transparency
    edgecolor='black',
    linewidth=1.5,
    label='Marks'
)

# Formatting functions
plt.title("Student Marks Histogram", fontsize=16)
plt.xlabel("Marks", fontsize=12)
plt.ylabel("Frequency", fontsize=12)
plt.xlim(30, 100)
plt.ylim(0, 5)
plt.xticks(range(30, 101, 10))
plt.yticks(range(0, 6))
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()