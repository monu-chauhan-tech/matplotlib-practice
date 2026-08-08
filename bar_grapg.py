import matplotlib.pyplot as plt
import numpy as np

subjects = ['Math', 'Science', 'English', 'Computer']
marks_2024 = [85, 78, 90, 95]
marks_2025 = [88, 82, 92, 97]

x = np.arange(len(subjects))
width = 0.35

plt.figure(figsize=(8, 5))

plt.bar(x - width/2, marks_2024, width, label='2024')
plt.bar(x + width/2, marks_2025, width, label='2025')

plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.title('Marks Comparison')
plt.xticks(x, subjects)
plt.legend()

plt.show()