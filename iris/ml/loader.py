# iris/ml/loader.py
import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

IRIS_CLASSES = ['setosa', 'versicolor', 'virginica']

FEATURE_NAMES = [
    'sepal length (cm)',
    'sepal width (cm)',
    'petal length (cm)',
    'petal width (cm)',
]

# فایل‌های مدل در همین پوشه (iris/ml/)
MODEL_FILES = {
    'knn': 'KNN_unscaled_iris.pkl',
    'logistic': 'logistic_regression_unscaled_iris.pkl',
    'xgboost': 'xgboost_iris.pkl',
}

_model_cache = {}


def get_model(model_name: str):
    """
    مدل را از دیسک بارگذاری و کش می‌کند.
    model_name: 'knn' | 'logistic' | 'xgboost'
    """
    if model_name in _model_cache:
        return _model_cache[model_name]

    filename = MODEL_FILES.get(model_name)
    if filename is None:
        raise ValueError(f"Unknown model: {model_name}")

    path = ML_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Make sure '{filename}' is placed inside 'iris/ml/'."
        )

    model = joblib.load(path)
    _model_cache[model_name] = model
    return model


def predict(model_name: str, features: list):
    """
    features: [sepal_length, sepal_width, petal_length, petal_width]
    برمی‌گرداند: dict شامل class_index, class_name, probabilities, probabilities_map
    """
    model = get_model(model_name)
    X = np.array([features], dtype=float)
    pred = int(model.predict(X)[0])

    proba = None
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0].tolist()
        except Exception:
            proba = None

    return {
        'class_index': pred,
        'class_name': IRIS_CLASSES[pred],
        'probabilities': proba,
        'probabilities_map': (
            {IRIS_CLASSES[i]: round(float(p), 4) for i, p in enumerate(proba)}
            if proba is not None else None
        ),
    }


def models_info():
    return [
        {
            'key': 'knn',
            'name': 'KNN (unscaled)',
            'desc': 'K-Nearest Neighbors, k=5',
            'icon_key': 'knn',
        },
        {
            'key': 'logistic',
            'name': 'Logistic Regression',
            'desc': 'Multiclass logistic regression',
            'icon_key': 'logistic',
        },
        {
            'key': 'xgboost',
            'name': 'XGBoost',
            'desc': 'Gradient Boosted Trees',
            'icon_key': 'xgboost',
        },
    ]