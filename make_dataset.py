
import pandas as pd
import os

# Create dataset folder
os.makedirs("dataset", exist_ok=True)

# Sample student data
data = {
    "attendance": [
        90, 85, 70, 95, 60,
        80, 75, 92, 65, 88,
        78, 96, 55, 82, 72,
        89, 68, 94, 76, 84
    ],

    "study_hours": [
        5, 4, 2, 6, 1,
        3, 2, 5, 1, 4,
        3, 6, 1, 4, 2,
        5, 2, 6, 3, 4
    ],

    "previous_marks": [
        85, 78, 55, 92, 45,
        70, 60, 88, 50, 82,
        68, 95, 40, 75, 58,
        86, 52, 90, 65, 80
    ],

    "assignment_score": [
        90, 85, 60, 95, 50,
        75, 65, 92, 55, 88,
        72, 96, 45, 80, 62,
        90, 58, 94, 70, 84
    ],

    "final_marks": [
        88, 80, 58, 94, 48,
        74, 63, 90, 52, 85,
        70, 96, 43, 78, 60,
        89, 55, 93, 68, 82
    ]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

# Save dataset as CSV
df.to_csv("dataset/student_data.csv", index=False)

print("Student dataset created successfully!")
print(df.head())

print("\nTotal students:", len(df))
