import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Sample Data
data = {
    "experience": [1, 2, 3, 4, 5],
    "salary": [20000, 25000, 30000, 35000, 40000]
}

df = pd.DataFrame(data)

X = df[["experience"]]
y = df["salary"]

model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved!")
