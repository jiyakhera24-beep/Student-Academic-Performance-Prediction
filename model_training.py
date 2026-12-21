
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Step 1: Load dataset
df = pd.read_csv("dataset/student_data.csv")

print("Dataset loaded successfully!")

# Step 2: Select input features
X = df[[
    "attendance",
    "study_hours",
    "previous_marks",
    "assignment_score"
]]

# Step 3: Select target variable
y = df["final_marks"]

# Step 4: Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training data:", len(X_train))
print("Testing data:", len(X_test))

# Step 5: Create Linear Regression model
model = LinearRegression()

# Step 6: Train the model
model.fit(X_train, y_train)

print("\nModel trained successfully!")

# Step 7: Predict test marks
y_pred = model.predict(X_test)

# Step 8: Evaluate model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("R2 Score:", round(r2, 2))

# Step 9: Save trained model
joblib.dump(model, "student_model.pkl")

print("\nModel saved successfully!")
