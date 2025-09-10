import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Simulated dataset (replace with real pulse data)
# Columns: 'Pulse Rate' and 'Lie' (1 = Lie, 0 = Truth)
data = {
    'Pulse Rate': [72, 75, 80, 85, 90, 95, 100, 105, 110, 115],
    'Lie': [0, 0, 0, 1, 1, 1, 1, 1, 1, 1]
}
df = pd.DataFrame(data)

# Split data into training and testing sets
X = df[['Pulse Rate']]
y = df['Lie']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Test the model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Simulate a new pulse rate input
new_pulse_rate = np.array([[92]])  # Replace with real-time pulse data
prediction = model.predict(new_pulse_rate)
if prediction[0] == 1:
    print("Lie Detected!")
else:
    print("Truth Detected!")
