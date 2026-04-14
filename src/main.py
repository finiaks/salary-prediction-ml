import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib as job
import matplotlib.pyplot as plt

#Data
df = pd.read_csv("../data/salary.csv")

#Features & Target
x = df[["YearsExperience"]]
y = df["Salary"]

#Create Model
model = LinearRegression()

#train
model.fit(x,y)

#predict
y_pred = model.predict(x)

#new data
new_pred = pd.DataFrame([[5.5]], columns = ["YearsExperience"])
pred_sal = model.predict(new_pred)

print("Predicted Salary for 5.5 years experience:",pred_sal[0])

#Plot
plt.scatter(x,y)
plt.plot(x,y_pred)
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Salary Prediction")
plt.show()

#Save Model
job.dump(model,"../model/salary_pred_model.pkl")