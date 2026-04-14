import joblib as job
import pandas as pd

#Load Data
model = job.load("../model/salary_pred_model.pkl")

#User Input
exp = float(input("Enter the Experience:"))

#prediction
new_df = pd.DataFrame([[exp]], columns = ["YearsExperience"])
pred = model.predict(new_df)

print("Predicted Salary:",int(pred[0]))