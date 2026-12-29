import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_MODEL_FILE = 'best_social_network_model.pkl'

FEATURE_NAMES = ['gender', 'age', 'salary']

CATEGORICAL_OPTIONS = {
    'gender': ['Male', 'Female'],
}

_model_cache = {}


def get_model():
    if 'm' in _model_cache:
        return _model_cache['m']
    path = ML_DIR / _MODEL_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Place '{_MODEL_FILE}' inside 'social_ads/ml/'."
        )
    m = joblib.load(path)
    _model_cache['m'] = m
    return m


def _gender_to_num(val):
    """
    تبدیل Gender به عدد.
    در training معمولاً Male=1 و Female=0 (یا برعکس).
    اگر در مدل تو برعکس بود، این تابع را عوض کن.
    """
    s = str(val).strip().lower()
    if s in ('male', 'm', '1'):
        return 1.0
    if s in ('female', 'f', '0'):
        return 0.0
    raise ValueError(f"Invalid gender: {val}")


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

    gender_num = _gender_to_num(raw_features['gender'])
    age = float(raw_features['age'])
    salary = float(raw_features['salary'])

    # آرایه‌ی numpy (نه DataFrame) — چون Pipeline با StandardScaler و SVC کار می‌کند
    X = np.array([[gender_num, age, salary]], dtype=float)

    model = get_model()
    pred = int(model.predict(X)[0])

    p_not_buy, p_buy = _extract_probabilities(model, X)

    label = 'purchased' if pred == 1 else 'not_purchased'

    return {
        'class_index': pred,
        'label': label,
        'probability_purchased': p_buy,
        'probability_not_purchased': p_not_buy,
    }


def models_info():
    return [
        {
            'key': 'svm',
            'name': 'SVM (Best Model)',
            'desc': 'RBF SVM with hyperparameter tuning',
            'icon_key': 'brain',
        },
    ]