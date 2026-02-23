import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Sample dataset
data = {
    "job_role": [
        "Software Engineer", "Software Engineer",
        "Data Scientist", "Data Scientist",
        "UI/UX Designer", "UI/UX Designer"
    ],
    "experience": [1, 5, 1, 5, 1, 5],
    "salary": [30000, 70000, 35000, 80000, 25000, 60000]
}

df = pd.DataFrame(data)

# Convert job_role → numbers
df = pd.get_dummies(df, columns=["job_role"])

X = df.drop("salary", axis=1)
y = df["salary"]

model = LinearRegression()
model.fit(X, y)

pickle.dump((model, X.columns), open("model.pkl", "wb"))
print("Model trained with job roles!")