
import joblib
import os
import sklearn

scalers = {
    "Supervised RobustScaler": "robust_scaler.joblib",
    "Unsupervised RobustScaler": "ml_models/scalars/robust_scaler_unsupervised.joblib"
}

print("=" * 55)
print("       IPS SCALER VERIFICATION")
print("=" * 55)

print("Scikit-learn version:", sklearn.__version__)

for name, path in scalers.items():

    print("\nChecking:", name)

    if not os.path.exists(path):
        print("ERROR: Scaler file not found")
        continue

    try:
        scaler = joblib.load(path)

        print("SUCCESS: Scaler loaded")
        print("Scaler type:", type(scaler).__name__)

        if hasattr(scaler, "n_features_in_"):
            print("Expected input features:", scaler.n_features_in_)

        if hasattr(scaler, "feature_names_in_"):
            print("Feature names:", len(scaler.feature_names_in_))

        if hasattr(scaler, "center_"):
            print("Center values:", len(scaler.center_))

        if hasattr(scaler, "scale_"):
            print("Scale values:", len(scaler.scale_))

    except Exception as e:
        print("ERROR:", str(e))

print("\nSCALER VERIFICATION COMPLETED")
