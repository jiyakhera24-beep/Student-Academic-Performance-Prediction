
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

st.set_page_config(
    page_title="Student Performance System",
    page_icon="📚",
    layout="wide"
)

st.title("Student Academic Performance Analysis")
st.write("Analysis and Prediction Using Machine Learning")

# Load dataset
df = pd.read_csv("dataset/student_data.csv")

# Summary
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(df))
col2.metric("Average Final Marks", round(df["final_marks"].mean(), 2))
col3.metric("Average Attendance", str(round(df["attendance"].mean(), 2)) + "%")

# Show dataset
st.subheader("Student Dataset")
st.dataframe(df)

# Graph
st.subheader("Study Hours vs Final Marks")

fig, ax = plt.subplots()
ax.scatter(df["study_hours"], df["final_marks"])
ax.set_xlabel("Study Hours")
ax.set_ylabel("Final Marks")
st.pyplot(fig)

# Correlation heatmap
st.subheader("Correlation Analysis")

fig2, ax2 = plt.subplots()
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", ax=ax2)
st.pyplot(fig2)

# Prediction section
st.subheader("Predict Student Performance")

model = joblib.load("student_model.pkl")

attendance = st.number_input("Attendance (%)", 0.0, 100.0, 80.0)
study_hours = st.number_input("Daily Study Hours", 0.0, 24.0, 4.0)
previous_marks = st.number_input("Previous Marks", 0.0, 100.0, 70.0)
assignment_score = st.number_input("Assignment Score", 0.0, 100.0, 75.0)

if st.button("Predict Final Marks"):
    input_data = pd.DataFrame([{
        "attendance": attendance,
        "study_hours": study_hours,
        "previous_marks": previous_marks,
        "assignment_score": assignment_score
    }])

    result = model.predict(input_data)[0]
    st.success(f"Predicted Final Marks: {result:.2f}/100")
    st.caption("This is an estimate from the trained sample model, not a guaranteed result.")
