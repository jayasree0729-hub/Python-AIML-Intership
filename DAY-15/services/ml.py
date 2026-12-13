import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[50, 30], [60, 40], [70, 50], [80, 60],
              [90, 70], [95, 85], [40, 20], [75, 65]])
y = np.array([35, 45, 55, 65, 78, 92, 25, 72])
model = LinearRegression()
model.fit(X, y)

def predict_marks(attendance, internal_mark):
    result = model.predict([[attendance, internal_mark]])[0]
    return round(float(np.clip(result, 0, 100)), 2)
