import joblib
import numpy as np
import pandas as pd
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_MODEL_FILE = 'best_churn_model.pkl'

FEATURE_NAMES = [
    'CreditScore', 'Geography', 'Gender', 'Age', 'Tenure',
    'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary',
]

CATEGORICAL_OPTIONS = {
    'Geography': ['France', 'Germany', 'Spain'],
    'Gender': ['Male', 'Female'],
    'HasCrCard': ['Yes', 'No'],
    'IsActiveMember': ['Yes', 'No'],
}

_model_cache = {}


def get_model():
    if 'm' in _model_cache:
        return _model_cache['m']
    path = ML_DIR / _MODEL_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Place '{_MODEL_FILE}' inside 'churn/ml/'."
        )
    m = joblib.load(path)
    _model_cache['m'] = m
    return m


def _bool_to_int(val):
    """Yes / No / 1 / 0 / True / False را به 1 / 0 تبدیل می‌کند."""
    if isinstance(val, bool):
        return 1.0 if val else 0.0
    s = str(val).strip().lower()
    if s in ('yes', 'y', 'true', '1'):
        return 1.0
    if s in ('no', 'n', 'false', '0'):
        return 0.0
    raise ValueError(f"Invalid boolean value: {val}")


def _extract_probabilities(model, X):
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            return float(proba[0]), float(proba[1])
        except Exception:
            pass
    return None, None


def predict(raw_features: dict):
    for name in FEATURE_NAMES:
        if name not in raw_features:
            raise ValueError(f"Missing feature: {name}")

    X_df = pd.DataFrame([{
        'CreditScore': float(raw_features['CreditScore']),
        'Geography': str(raw_features['Geography']),
        'Gender': str(raw_features['Gender']),
        'Age': float(raw_features['Age']),
        'Tenure': float(raw_features['Tenure']),
        'Balance': float(raw_features['Balance']),
        'NumOfProducts': float(raw_features['NumOfProducts']),
        'HasCrCard': _bool_to_int(raw_features['HasCrCard']),
        'IsActiveMember': _bool_to_int(raw_features['IsActiveMember']),
        'EstimatedSalary': float(raw_features['EstimatedSalary']),
    }], columns=FEATURE_NAMES)

    model = get_model()
    pred = int(model.predict(X_df)[0])
    p_stayed, p_churned = _extract_probabilities(model, X_df)

    # 0 = stayed, 1 = churned
    label = 'churned' if pred == 1 else 'stayed'

    return {
        'class_index': pred,
        'label': label,
        'probability_stayed': p_stayed,
        'probability_churned': p_churned,
    }


def models_info():
    return [
        {
            'key': 'best',
            'name': 'Best Churn Model (Pipeline)',
            'desc': 'Auto preprocessing + best ML classifier',
            'icon_key': 'brain',
        },
    ]