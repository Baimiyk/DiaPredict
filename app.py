import os
import pickle
import traceback
import numpy as np
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Constants for default values and validation
LIMITS = {
    'Pregnancies': {'min': 0, 'max': 20, 'default': 2, 'label': 'Kehamilan (Pregnancies)'},
    'Glucose': {'min': 0, 'max': 300, 'default': 120, 'label': 'Glukosa (Glucose)'},
    'BloodPressure': {'min': 0, 'max': 200, 'default': 70, 'label': 'Tekanan Darah (Blood Pressure)'},
    'SkinThickness': {'min': 0, 'max': 100, 'default': 20, 'label': 'Ketebalan Kulit (Skin Thickness)'},
    'Insulin': {'min': 0, 'max': 1000, 'default': 80, 'label': 'Insulin'},
    'BMI': {'min': 0.0, 'max': 80.0, 'default': 25.0, 'label': 'Indeks Massa Tubuh (BMI)'},
    'DiabetesPedigreeFunction': {'min': 0.0, 'max': 3.0, 'default': 0.47, 'label': 'Diabetes Pedigree Function'},
    'Age': {'min': 1, 'max': 120, 'default': 33, 'label': 'Umur (Age)'}
}

# Global variables for models and scaler
model_dt = None
model_svc = None
scaler = None

def load_ml_assets():
    global model_dt, model_svc, scaler
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    scaler_path = os.path.join(os.path.dirname(__file__), 'scaler.pkl')

    if os.path.exists(model_path) and os.path.exists(scaler_path):
        try:
            with open(model_path, 'rb') as f:
                models = pickle.load(f)
                model_dt = models[0]
                model_svc = models[1]
            with open(scaler_path, 'rb') as f:
                scaler = pickle.load(f)
            print("Successfully loaded model.pkl and scaler.pkl")
        except Exception as e:
            print("Error loading models or scaler:")
            traceback.print_exc()
    else:
        print(f"Warning: model.pkl or scaler.pkl not found at {os.path.dirname(__file__)}")

# Load the models and scaler at startup
load_ml_assets()

@app.route('/')
def index():
    return render_template('index.html', limits=LIMITS)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Determine content type and extract data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form

        # Extract and validate input values
        input_data = []
        validation_errors = {}

        for key, config in LIMITS.items():
            val_raw = data.get(key)
            if val_raw is None or val_raw == '':
                # Fallback to default
                val = config['default']
            else:
                try:
                    if isinstance(config['default'], float):
                        val = float(val_raw)
                    else:
                        val = int(val_raw)
                except ValueError:
                    validation_errors[key] = f"Harus berupa angka valid."
                    val = config['default']

            # Limit validation
            if val < config['min'] or val > config['max']:
                validation_errors[key] = f"Nilai harus di antara {config['min']} dan {config['max']}."

            input_data.append(val)

        if validation_errors:
            return jsonify({
                'status': 'error',
                'errors': validation_errors
            }), 400

        # Convert to numpy array and scale
        features_arr = np.array([input_data])
        if scaler is not None:
            features_scaled = scaler.transform(features_arr)
        else:
            features_scaled = features_arr

        # Perform predictions
        pred_dt = None
        pred_svc = None

        if model_dt is not None:
            pred_dt = int(model_dt.predict(features_scaled)[0])

        if model_svc is not None:
            pred_svc = int(model_svc.predict(features_scaled)[0])

        # Prepare outputs
        result = {
            'status': 'success',
            'inputs': {key: input_data[i] for i, key in enumerate(LIMITS.keys())},
            'predictions': {
                'decision_tree': {
                    'class': pred_dt,
                    'label': 'Diabetes' if pred_dt == 1 else 'Sehat (Normal)'
                },
                'svm': {
                    'class': pred_svc,
                    'label': 'Diabetes' if pred_svc == 1 else 'Sehat (Normal)'
                }
            }
        }
        return jsonify(result)

    except Exception as e:
        error_msg = traceback.format_exc()
        print(error_msg)
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
