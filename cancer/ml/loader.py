import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_MODEL_FILE = 'xgboost_cancer.pkl'

FEATURE_NAMES = [
    'mean radius', 'mean texture', 'mean perimeter', 'mean area',
    'mean smoothness', 'mean compactness', 'mean concavity',
    'mean concave points', 'mean symmetry', 'mean fractal dimension',
    'radius error', 'texture error', 'perimeter error', 'area error',
    'smoothness error', 'compactness error', 'concavity error',
    'concave points error', 'symmetry error', 'fractal dimension error',
    'worst radius', 'worst texture', 'worst perimeter', 'worst area',
    'worst smoothness', 'worst compactness', 'worst concavity',
    'worst concave points', 'worst symmetry', 'worst fractal dimension',
]

_model_cache = {}


def get_model():
    if 'xgb' in _model_cache:
        return _model_cache['xgb']
    path = ML_DIR / _MODEL_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Place '{_MODEL_FILE}' inside 'cancer/ml/'."
        )
    m = joblib.load(path)
    _model_cache['xgb'] = m
    return m


def _extract_probabilities(model, X):
    """
    از predict_proba استفاده می‌کند.
    اگر در دسترس نبود، از decision_function + sigmoid.
    """
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            if len(proba) == 2:
                return float(proba[1]), float(proba[0])   # p_malignant, p_benign
        except Exception:
            pass
    if hasattr(model, 'decision_function'):
        try:
            score = float(model.decision_function(X)[0])
            p = 1.0 / (1.0 + np.exp(-score))
            return p, 1.0 - p
        except Exception:
            pass
    return None, None


def predict(features: list):
    """
    features: لیستی از ۳۰ ویژگی به ترتیب FEATURE_NAMES
    در دیتاست Breast Cancer Wisconsin:
      class 0 = malignant (سرطانی)
      class 1 = benign (خوش‌خیم)
    """
    if len(features) != len(FEATURE_NAMES):
        raise ValueError(f"Expected {len(FEATURE_NAMES)} features, got {len(features)}")

    model = get_model()

    X = np.array([features], dtype=float)
    pred = int(model.predict(X)[0])

    # 0 = malignant, 1 = benign
    label = 'malignant' if pred == 0 else 'benign'

    # از predict_proba برای احتمال استفاده می‌کنیم
    # ترتیب probability متناظر با classes_ است: [malignant, benign]
    p_malignant, p_benign = _extract_probabilities(model, X)

    return {
        'class_index': pred,
        'label': label,
        'probability_malignant': p_malignant,
        'probability_benign': p_benign,
    }


def models_info():
    return [
        {
            'key': 'xgb',
            'name': 'XGBoost',
            'desc': 'Gradient Boosted Trees on 30 features',
            'icon_key': 'xgboost',
        },
    ]