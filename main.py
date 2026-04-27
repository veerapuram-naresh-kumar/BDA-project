import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

def generate_dummy_data(dataset_path):
    print(f"[INFO] {dataset_path} not found. Generating a dummy dataset for demonstration...")
    dates = pd.date_range(start='2010-01-01', periods=1000)
    np.random.seed(42)
    spx = np.linspace(1000, 4000, 1000) + np.random.normal(0, 50, 1000)
    uso = np.linspace(30, 80, 1000) + np.random.normal(0, 5, 1000)
    slv = np.linspace(15, 30, 1000) + np.random.normal(0, 2, 1000)
    eur_usd = np.linspace(1.2, 1.1, 1000) + np.random.normal(0, 0.02, 1000)
    
    # GLD is correlated with SLV and SPX
    gld = 50 + 2.5 * slv + 0.01 * spx + np.random.normal(0, 2, 1000)
    
    dummy_df = pd.DataFrame({
        'Date': dates,
        'SPX': spx,
        'GLD': gld,
        'USO': uso,
        'SLV': slv,
        'EUR/USD': eur_usd
    })
    dummy_df.to_csv(dataset_path, index=False)
    print("[INFO] Dummy dataset generated successfully.")

def main():
    print("[INFO] Starting Gold Price Prediction Pipeline (Scikit-Learn Version).")

    # 1. Data Ingestion
    dataset_path = "gld_price_data.csv"
    if not os.path.exists(dataset_path):
        generate_dummy_data(dataset_path)

    try:
        df = pd.read_csv(dataset_path)
        print("[INFO] Dataset loaded successfully.")
    except Exception as e:
        print(f"[ERROR] Could not load dataset {dataset_path}.")
        print("Details:", e)
        return

    # EDA & Cleaning
    df = df.dropna()
    
    # Generate Correlation Heatmap
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(numeric_cols) > 1:
        plt.figure(figsize=(8, 6))
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Correlation Heatmap")
        plt.tight_layout()
        plt.savefig("correlation_heatmap.png")
        print("[INFO] Correlation heatmap saved as correlation_heatmap.png")

    # 2. Preprocessing
    feature_cols = ['SPX', 'USO', 'SLV', 'EUR/USD']
    actual_features = [col for col in feature_cols if col in df.columns]
    
    if not actual_features:
        print("[WARNING] Expected feature columns not found. Using all numeric columns except target 'GLD'.")
        actual_features = [c for c in numeric_cols if c != 'GLD' and c != 'Date']

    if 'GLD' not in df.columns:
        print("[ERROR] Target column 'GLD' not found in dataset. Exiting.")
        return

    print(f"[INFO] Using features: {actual_features}")

    X = df[actual_features]
    y = df['GLD']

    # Train/Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"[INFO] Data split: {len(X_train)} training samples, {len(X_test)} test samples.")

    # Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 3. Model Training (Random Forest)
    print("[INFO] Training Random Forest Regressor...")
    rf_model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
    rf_model.fit(X_train_scaled, y_train)

    # 4. Model Evaluation
    predictions = rf_model.predict(X_test_scaled)
    
    r2 = r2_score(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)

    print("\n" + "="*40)
    print("      MODEL EVALUATION METRICS")
    print("="*40)
    print(f"R2 Score: {r2:.4f} (Target > 0.98)")
    print(f"RMSE:     {rmse:.4f}")
    print(f"MAE:      {mae:.4f}")
    print(f"MSE:      {mse:.4f}")
    print("="*40 + "\n")

    # 5. Actual vs Predicted Visualization
    plt.figure(figsize=(10, 6))
    
    # We will plot a subset or the whole test set
    plt.plot(y_test.values, label="Actual GLD", color="blue", alpha=0.6)
    plt.plot(predictions, label="Predicted GLD", color="red", alpha=0.6, linestyle='dashed')
    
    plt.title("Actual vs Predicted Gold Prices")
    plt.xlabel("Test Samples")
    plt.ylabel("Gold Price")
    plt.legend()
    plt.tight_layout()
    plt.savefig("actual_vs_predicted.png")
    print("[INFO] Actual vs Predicted plot saved as actual_vs_predicted.png")

    # Save model and scaler
    model_path = "rf_gld_model.pkl"
    scaler_path = "scaler.pkl"
    try:
        joblib.dump(rf_model, model_path)
        joblib.dump(scaler, scaler_path)
        print(f"[INFO] Model and scaler saved to {model_path} and {scaler_path}")
    except Exception as e:
        print(f"[WARNING] Could not save model/scaler: {e}")

    print("[INFO] Pipeline completed successfully.")

if __name__ == "__main__":
    main()
