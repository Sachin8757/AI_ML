from sklearn.linear_model import LinearRegression

hours = [[1], [2], [3]]
marks = [10, 20, 30]

model = LinearRegression()
model.fit(hours, marks)

print(model.predict([[50]]))



import pandas as pd

# Student dataset
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "attendance": [30, 40, 50, 60, 70, 80, 90, 95],
    "result": [
        "Fail", "Fail", "Fail", "Fail",
        "Pass", "Pass", "Pass", "Pass"
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print(df)

# Display basic information
# print(df.info())

# Display statistical summary
print(df.describe())
