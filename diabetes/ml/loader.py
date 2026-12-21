import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

FEATURE_NAMES = [
    'Pregnancies',
    'Glucose',
    'BloodPressure',
    'SkinThickness',
    'Insulin',
    'BMI',
    'DiabetesPedigreeFunction',
    'Age',
]

_model_cache = {}
_scaler_cache = None
_feature_names_cache = None


def get_model():
    global _model_cache
    if 'xgb' in _model_cache:
        return _model_cache['xgb']
    path = ML_DIR / 'xgb_scaled_balanced.pkl'
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. Place 'xgb_scaled_balanced.pkl' inside 'diabetes/ml/'."
        )
    model = joblib.load(path)
    _model_cache['xgb'] = model
    return model


def get_scaler():
    global _scaler_cache
    if _scaler_cache is not None:
        return _scaler_cache
    path = ML_DIR / 'scaler.pkl'
    if not path.exists():
        raise FileNotFoundError(
            f"Scaler file not found: {path}. Place 'scaler.pkl' inside 'diabetes/ml/'."
        )
    _scaler_cache = joblib.load(path)
    return _scaler_cache


def get_feature_names():
    global _feature_names_cache
    if _feature_names_cache is not None:
        return _feature_names_cache
    path = ML_DIR / 'feature_names.pkl'
    if path.exists():
        _feature_names_cache = list(joblib.load(path))
    else:
        _feature_names_cache = FEATURE_NAMES
    return _feature_names_cache


def predict(features: list):
    """
    features: [Pregnancies, Glucose, BloodPressure, SkinThickness,
               Insulin, BMI, DiabetesPedigreeFunction, Age]  (مقادیر خام)
    پشت پرده: scaler.transform انجام می‌شود بعد به مدل داده می‌شود.
    """
    if len(features) != len(FEATURE_NAMES):
        raise ValueError(f"Expected {len(FEATURE_NAMES)} features, got {len(features)}")

    model = get_model()
    scaler = get_scaler()

    X_raw = np.array([features], dtype=float)
    X_scaled = scaler.transform(X_raw)

    pred = int(model.predict(X_scaled)[0])

    proba_diabetic = None
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X_scaled)[0]
            proba_diabetic = float(proba[1])
        except Exception:
            proba_diabetic = None

    label = 'Diabetic' if pred == 1 else 'Healthy'

    return {
        'class_index': pred,
        'label': label,
        'probability_diabetic': proba_diabetic,
        'probability_healthy': (1.0 - proba_diabetic) if proba_diabetic is not None else None,
        'scaled_features': [round(float(x), 4) for x in X_scaled[0]],
        'raw_features': features,
    }


def models_info():
    return [
        {
            'key': 'xgb',
            'name': 'XGBoost (Scaled & Balanced)',
            'desc': 'Gradient Boosted Trees with StandardScaler',
            'icon_key': 'xgboost',
        },
    ]