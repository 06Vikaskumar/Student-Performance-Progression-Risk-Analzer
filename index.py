import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("student_data.csv")

# 🔥 FIX: remove extra spaces from column names
df.columns = df.columns.str.strip()

print("Columns:", df.columns.tolist())
print(df.head())

# ---------- 1. Trend-based Performance Progression ----------
trend = df.groupby(['Student_ID', 'Semester'])['Marks'].mean().reset_index()

plt.figure()
for sid in trend['Student_ID'].unique():
    data = trend[trend['Student_ID'] == sid]
    plt.plot(data['Semester'], data['Marks'], marker='o', label=f'Student {sid}')

plt.xlabel("Semester")
plt.ylabel("Average Marks")
plt.title("Student Performance Progression")
plt.legend()
plt.show()

# ---------- 2. Subject-wise Difficulty Index ----------
subject_difficulty = df.groupby('Subject')['Marks'].mean().sort_values()
print("\nSubject-wise Difficulty Index:")
print(subject_difficulty)

# ---------- 3. Consistency Score ----------
consistency_score = df.groupby('Student_ID')['Marks'].std()
print("\nConsistency Score:")
print(consistency_score)

# ---------- 4. Dropout Risk ----------
avg_marks = df.groupby('Student_ID')['Marks'].mean()
avg_attendance = df.groupby('Student_ID')['Attendance_Percentage'].mean()

at_risk_students = avg_marks[(avg_marks < 50) | (avg_attendance < 75)]
print("\nAt-Risk Students:")
print(at_risk_students)

# ---------- 5. Correlation ----------
correlation = df['Marks'].corr(df['Attendance_Percentage'])
print("\nAttendance–Marks Correlation:", correlation)

# ---------- 6. Visualization ----------
plt.figure()
plt.scatter(df['Attendance_Percentage'], df['Marks'])
plt.xlabel("Attendance Percentage")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()
