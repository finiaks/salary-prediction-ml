# Salary Prediction using Linear Regression (Machine Learning)

## 📌 Project Overview

This project predicts **salary based on years of experience** using a **Linear Regression model**. It demonstrates how machine learning can learn relationships between variables and make accurate numeric predictions.

---

## 🚀 Features

- Linear Regression model implementation
- Data visualization (scatter plot + best-fit line)
- Prediction system for new input
- Model saving and loading using joblib
- Clean and simple project structure

---

## 🧠 Concepts Used

- Supervised Learning
- Linear Regression
- Feature-Target Relationship
- Model Training
- Continuous Value Prediction

---

## 📂 Project Structure

```
salary-prediction/
│
├── data/
│   └── salary.csv
│
├── model/
│   └── model.pkl
│
├── src/
│   ├── main.py            # Training and visualization
│   └── predict_sal.py     # Predict salary for new input
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The dataset contains:

- **YearsExperience** → Input feature
- **Salary** → Target output

Example:

```
YearsExperience,Salary
1,30000
2,35000
3,40000
...
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/finiaks/salary-prediction-ml.git
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run training and visualization

```bash
python src/main.py
```

---

### 4️⃣ Run prediction

```bash
python src/predict.py
```

---

### 5️⃣ Enter input

```
Enter years of experience: 5.5
```

---

### ✅ Output

```
Predicted Salary: 52500
```

---

## 📈 Output Visualization

- Scatter plot shows actual data points
- Line shows predicted relationship

---

## ⚠️ Important Notes

- Model works best for values within dataset range
- Output is continuous (numeric prediction)
- Data is linear, so model performs accurately

---

## 🛠️ Tech Stack

- Python
- Pandas
- Matplotlib
- Scikit-learn

---

## 📈 Future Improvements

- Add more features (education, skills, location)
- Use larger dataset
- Build web app using Streamlit
- Deploy model online

---

## 💡 Conclusion

This project shows how machine learning can be used to predict numerical values based on input features using regression techniques.

---

## 👨‍💻 Author

Akshay Prakash
