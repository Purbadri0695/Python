import sklearn
from sklearn.linear_model import LinearRegression

print("scikit-learn version:", sklearn.__version__)

# Simple ML test
X = [[1], [2], [3], [4]]
y = [2, 4, 6, 8]

model = LinearRegression()
model.fit(X, y)

print("Prediction for 5:", model.predict([[5]]))
