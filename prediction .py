
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_model.pkl")

print("STUDENT PERFORMANCE PREDICTION SYSTEM")
print("-------------------------------------")

# Take input from user
attendance = float(input("Enter attendance (0-100): "))
study_hours = float(input("Enter daily study hours: "))
previous_marks = float(input("Enter previous marks (0-100): "))
assignment_score = float(input("Enter assignment score (0-100): "))

# Validate input
if not (0 <= attendance <= 100):
    print("Attendance must be between 0 and 100.")

elif study_hours < 0:
    print("Study hours cannot be negative.")

elif not (0 <= previous_marks <= 100):
    print("Previous marks must be between 0 and 100.")

elif not (0 <= assignment_score <= 100):
    print("Assignment score must be between 0 and 100.")

else:
    # Prepare input data
    student_data = pd.DataFrame([{
        "attendance": attendance,
        "study_hours": study_hours,
        "previous_marks": previous_marks,
        "assignment_score": assignment_score
    }])

    # Predict final marks
    prediction = model.predict(student_data)

    print("\nPredicted Final Marks:",
          round(prediction[0], 2), "/ 100")
