# serve_model.py
from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the model
model_path = 'models/iris_model.pkl'
# Fallback for Docker pathing if needed
if not os.path.exists(model_path):
    model_path = 'iris_model.pkl'

model = joblib.load(model_path)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        input_data = np.array(data['input']).reshape(1, -1)
        prediction = model.predict(input_data)
        return jsonify({'prediction': int(prediction[0])})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    # Host 0.0.0.0 is required for Docker containers
    app.run(host='0.0.0.0', port=80)