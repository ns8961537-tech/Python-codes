import matplotlib
matplotlib.use("Agg")  # save files without needing a display
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

n = int(input())

labels, sales = [], []
for _ in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

df = pd.DataFrame({"Label": labels, "Sales": sales})

plt.figure(figsize=(8, 5))
plt.plot(range(n), df["Sales"], marker="o", color="tab:blue")
plt.xticks(range(n), df["Label"])
plt.title("Sales by Label (Line Chart)")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("sales_line.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
order = list(dict.fromkeys(df["Label"]))
sns.barplot(data=df, x="Label", y="Sales", order=order,
            estimator="sum", errorbar=None, color="tab:blue")
plt.title("Sales by Label (Bar Chart)")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png", dpi=150)
plt.close()

total = df["Sales"].sum()
top = df.loc[df["Sales"].idxmax()]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {top['Label']} ({top['Sales']:.2f})")