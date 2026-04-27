from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os
import joblib
import numpy as np

app = Flask(__name__)

# Load model and scaler
try:
    model = joblib.load("rf_gld_model.pkl")
    scaler = joblib.load("scaler.pkl")
    print("Model and Scaler loaded successfully.")
except Exception as e:
    print(f"Error loading model/scaler: {e}")
    model, scaler = None, None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not scaler:
        return jsonify({'error': 'Model not loaded on the server.'}), 500

    try:
        data = request.json
        spx = float(data.get('SPX', 0))
        uso = float(data.get('USO', 0))
        slv = float(data.get('SLV', 0))
        eur_usd = float(data.get('EUR_USD', 0))

        # Expected feature order: ['SPX', 'USO', 'SLV', 'EUR/USD']
        features = np.array([[spx, uso, slv, eur_usd]])
        
        # Scale features
        scaled_features = scaler.transform(features)
        
        # Predict
        prediction = model.predict(scaled_features)[0]
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2)
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/dashboard_data')
def dashboard_data():
    if not model or not scaler:
        return jsonify({'error': 'Model not loaded.'}), 500
        
    dataset_path = "gld_price_data.csv"
    if not os.path.exists(dataset_path):
        return jsonify({'error': 'Dataset not found.'}), 404

    try:
        df = pd.read_csv(dataset_path)
        # Take the last 100 records for the dashboard
        df_recent = df.tail(100).copy()
        
        feature_cols = ['SPX', 'USO', 'SLV', 'EUR/USD']
        actual_features = [col for col in feature_cols if col in df_recent.columns]
        
        X = df_recent[actual_features]
        y_actual = df_recent['GLD'].tolist()
        dates = df_recent['Date'].astype(str).tolist() if 'Date' in df_recent.columns else [str(i) for i in range(len(y_actual))]
        
        X_scaled = scaler.transform(X)
        y_pred = model.predict(X_scaled).tolist()
        
        return jsonify({
            'dates': dates,
            'actual': y_actual,
            'predicted': y_pred
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
