import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

if not os.path.exists("charts"):
    os.makedirs("charts")

df = pd.read_csv("student_data.csv")

print("\n===== First 5 Rows =====")
print(df.head())

print("\n===== Dataset Info =====")
print(df.info())

print("\n===== Statistical Summary =====")
print(df.describe())

print("\n===== Missing Values =====")
print(df.isnull().sum())

print("\n===== Correlation =====")
print(df.corr(numeric_only=True))

plt.figure(figsize=(8,5))
sns.scatterplot(x="Age", y="GPA", data=df)
plt.title("Age vs GPA")
plt.savefig("charts/age_vs_gpa.png")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(x="Attendance_Rate", y="GPA", data=df)
plt.title("Attendance vs GPA")
plt.savefig("charts/attendance_vs_gpa.png")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)
plt.title("Gender Distribution")
plt.savefig("charts/gender_distribution.png")
plt.show()

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("charts/correlation_heatmap.png")
plt.show()

plt.figure(figsize=(8,5))
sns.countplot(x="Major", data=df)
plt.title("Students by Major")
plt.savefig("charts/major_distribution.png")
plt.show()

print("\nAnalysis Complete!")