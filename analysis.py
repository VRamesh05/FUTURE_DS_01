import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# Category Sales
category_sales = df.groupby("Category")["Sales"].sum()

# Pie Chart
plt.figure(figsize=(7,7))

category_sales.plot(
    kind="pie",
    autopct='%1.1f%%'
)

plt.title("Category Performance")

plt.ylabel("")

plt.show()