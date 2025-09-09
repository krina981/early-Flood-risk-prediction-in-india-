from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model
model = joblib.load('best_flood_risk_model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = [data[key] for key in ['X','Y','Slope','Curvature','Aspect','TWI','FA','Drainage','Rainfall']]
    prediction = model.predict([features])[0]
    return jsonify({'flood_risk': float(prediction)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000,use_reloader=False)
