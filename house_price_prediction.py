import numpy as np
from sklearn.linear_model import LinearRegression

# House size in square feet
x = np.array([500, 800, 1000, 1200, 1500]).reshape(-1, 1)
# House price in lakhs
y = np.array([10, 16, 20, 24, 30])

model = LinearRegression()

model.fit(x, y)

size = int(input("Enter house size (sq ft): "))
predicted_price = model.predict([[size]])

print(f"Estimated House Price: ₹{predicted_price[0]:.2f} lakhs")