import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load CSV file
df = pd.read_csv("employees.csv")

# Display first few rows
print("🔹 First 5 rows of data:")
print(df.head())

# 2. Basic data info
print("\n🔹 Dataset Info:")
print(df.info())

print("\n🔹 Summary Statistics:")
print(df.describe())

# 3. Calculate average of a column (e.g., Salary)
average_salary = df["Salary"].mean()
print(f"\n💰 Average Salary: {average_salary:.2f}")

# 4. Bar Chart: Average salary by department
avg_salary_by_dept = df.groupby("Department")["Salary"].mean()
avg_salary_by_dept.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Salary by Department")
plt.ylabel("Average Salary")
plt.xlabel("Department")
plt.xticks(rotation=45)
plt.show()

# 5. Scatter Plot: Age vs Salary
plt.scatter(df["Age"], df["Salary"], alpha=0.6, color="green")
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

# 6. Heatmap: Correlation matrix
plt.figure(figsize=(8,5))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
