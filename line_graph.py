import matplotlib.pyplot as plt

# X axis 
month = ['Jan','Feb','Mar','Apr','May','Jun']

# Y axis
sales_2024 = [1000,1200,1400,1300,1600,1800]
sales_2025 = [1100,1350,1500,1700,1900,2100]
sales_2026 = [1200,1450,1650,1850,2200,2500]

# figure

plt.figure(figsize=(10,6))

plt.plot(
    month,
    sales_2024,
    marker='o',
    linestyle='-',
    linewidth=2,
    label='2024'
)

plt.plot(
    month,
    sales_2025,
    marker='s',
    linestyle='--',
    linewidth=2,
    label='2025'
)

plt.plot(
    month,
    sales_2026,
    marker='^',
    linestyle=':',
    linewidth=2,
    label='2026'
)

#labels
plt.title('Monthly Sales Comparison')
plt.xlabel('Months')
plt.ylabel('sales')

plt.grid(True)
plt.legend()
plt.show()
