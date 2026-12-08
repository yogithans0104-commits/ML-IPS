
import joblib
import os
import warnings

warnings.filterwarnings("ignore")

models = {
    "KNN": "ml_models/supervised/knn_model.joblib",
    "Random Forest": "ml_models/supervised/random_forest.joblib",
    "XGBoost": "ml_models/supervised/xgboost.joblib",
    "Isolation Forest": "isolation_forest.joblib",
    "KMeans": "kmeans_model.joblib"
}

print("=" * 55)
print("       IPS MODEL VERIFICATION")
print("=" * 55)

loaded_models = {}

for name, path in models.items():

    print(f"\nChecking {name}...")

    if not os.path.exists(path):
        print("ERROR: Model file not found")
        continue

    try:
        model = joblib.load(path)
        loaded_models[name] = model

        print("SUCCESS: Model loaded")
        print("Model type:", type(model).__name__)

        if hasattr(model, "n_features_in_"):
            print("Expected input features:", model.n_features_in_)

        if hasattr(model, "feature_names_in_"):
            print("Feature names:", len(model.feature_names_in_))

    except Exception as e:
        print("ERROR:", str(e))

print("\n" + "=" * 55)
print("VERIFICATION COMPLETED")
print("Successfully loaded:", len(loaded_models))
print("=" * 55)
