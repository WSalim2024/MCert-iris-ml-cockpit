# train_model.py
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
import os

# Ensure the output directory exists
if not os.path.exists('models'):
    os.makedirs('models')

print("Loading Iris dataset...")
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

print("Training Logistic Regression model...")
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# Save the model
model_path = 'models/iris_model.pkl'
joblib.dump(model, model_path)
print(f"Success! Model saved to {model_path}")