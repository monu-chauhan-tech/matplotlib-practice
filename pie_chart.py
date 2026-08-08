import matplotlib.pyplot as plt

labels = [
    "Society", "Games", "Science", "Computers",
    "Recreation", "Shopping", "Sports",
    "Business", "Health", "Home"
]

sizes = [21.3, 1.2, 20.7, 6.2, 9.5, 3.9, 4.6, 14.8, 8.8, 8.9]

plt.figure(figsize=(12, 7))

plt.pie(
    sizes,
    labels=[f"{l}\n{s}%" for l, s in zip(labels, sizes)],
    startangle=90,
    labeldistance=1.2
)

plt.title("Linguistic", fontsize=22)
plt.axis("equal")
plt.show()