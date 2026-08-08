import matplotlib.pyplot as plt

# Dataset 1
x1 = [1, 2, 3, 4, 5]
y1 = [10, 20, 25, 30, 40]

# Dataset 2
x2 = [1, 2, 3, 4, 5]
y2 = [15, 18, 22, 35, 45]

# Dataset 3
x3 = [1, 2, 3, 4, 5]
y3 = [8, 16, 24, 32, 50]

plt.figure(figsize=(8, 5))

# Multiple scatter plots
plt.scatter(x1, y1, s=100, marker='o', label='Class A')
plt.scatter(x2, y2, s=100, marker='s', label='Class B')
plt.scatter(x3, y3, s=100, marker='^', label='Class C')

plt.title("Multiple Data Scatter Plot")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.grid(True)
plt.legend()

plt.show()