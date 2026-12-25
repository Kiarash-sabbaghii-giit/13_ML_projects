import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_PIPELINE_FILE = 'wine_model_logestic.pkl'
_SCALER_FILE = 'scaler_wine.pkl'

FEATURE_NAMES = [
    'alcohol', 'malic_acid', 'ash', 'alcalinity_of_ash', 'magnesium',
    'total_phenols', 'flavanoids', 'nonflavanoid_phenols',
    'proanthocyanins', 'color_intensity', 'hue',
    'od280/od315_of_diluted_wines', 'proline',
]

CLASS_NAMES = {
    0: 'Class 1 (low quality)',
    1: 'Class 2 (medium quality)',
    2: 'Class 3 (high quality)',
}

_pipeline_cache = {}
_scaler_cache = {}
_is_pipeline_cache = {}


def _load_pipeline():
    if 'pl' in _pipeline_cache:
        return _pipeline_cache['pl']
    path = ML_DIR / _PIPELINE_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Place '{_PIPELINE_FILE}' inside 'wine/ml/'."
        )
    pl = joblib.load(path)
    _pipeline_cache['pl'] = pl
    return pl


def _is_full_pipeline(pl):
    """آیا pipeline خودش شامل scaler هم هست؟"""
    return hasattr(pl, 'steps')


def _load_scaler():
    if 'sc' in _scaler_cache:
        return _scaler_cache['sc']
    path = ML_DIR / _SCALER_FILE
    if not path.exists():
        return None
    sc = joblib.load(path)
    _scaler_cache['sc'] = sc
    return sc


def _extract_probabilities(model, X):
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            return [float(p) for p in proba]
        except Exception:
            pass
    return None


def predict(features: list):
    """
    features: ۱۳ ویژگی به ترتیب FEATURE_NAMES
    خروجی: class_index (0,1,2), label, probabilities برای هر سه کلاس
    """
    if len(features) != len(FEATURE_NAMES):
        raise ValueError(f"Expected {len(FEATURE_NAMES)} features, got {len(features)}")

    pl = _load_pipeline()
    X_raw = np.array([features], dtype=float)

    if _is_full_pipeline(pl):
        # Pipeline خودش scaler دارد
        X_input = X_raw
    else:
        # اگر Pipeline فقط مدل است، scaler جدا لازم است
        sc = _load_scaler()
        if sc is not None:
            X_input = sc.transform(X_raw)
        else:
            X_input = X_raw

    pred = int(pl.predict(X_input)[0])

    label = CLASS_NAMES.get(pred, f'class_{pred}')

    proba = _extract_probabilities(pl, X_input)

    return {
        'class_index': pred,
        'label': label,
        'probabilities': proba,
        'probabilities_map': (
            {f'class_{i}': round(proba[i], 4) for i in range(len(proba))}
            if proba is not None else None
        ),
    }


def models_info():
    return [
        {
            'key': 'logistic',
            'name': 'Logistic Regression Pipeline',
            'desc': 'StandardScaler + Logistic Regression',
            'icon_key': 'logistic',
        },
    ]