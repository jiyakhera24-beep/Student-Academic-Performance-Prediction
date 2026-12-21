
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/student_data.csv")

# Display first five records
print("STUDENT DATA")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Statistical analysis
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Average marks
print("\nAVERAGE FINAL MARKS:")
print(np.mean(df["final_marks"]))

# Create graphs folder
os.makedirs("graphs", exist_ok=True)

# Graph 1: Study Hours vs Final Marks
plt.figure(figsize=(7, 5))
plt.scatter(df["study_hours"], df["final_marks"])
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.title("Study Hours vs Final Marks")
plt.savefig("graphs/study_hours.png")
plt.show()

# Graph 2: Attendance vs Final Marks
plt.figure(figsize=(7, 5))
plt.scatter(df["attendance"], df["final_marks"])
plt.xlabel("Attendance (%)")
plt.ylabel("Final Marks")
plt.title("Attendance vs Final Marks")
plt.savefig("graphs/attendance.png")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Student Performance Correlation")
plt.savefig("graphs/correlation.png")
plt.show()

print("\nData Analysis Completed Successfully!")
