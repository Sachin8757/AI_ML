from sklearn.linear_model import LinearRegression

hours = [[1], [2], [3]]
marks = [10, 20, 30]

model = LinearRegression()
model.fit(hours, marks)

print(model.predict([[50]]))