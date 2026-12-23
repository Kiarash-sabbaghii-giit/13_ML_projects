import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_PIPELINE_FILE = 'logistic_regression_model.joblib'
_VECTORIZER_FILE = 'tfidf_vectorizer.joblib'

_pipeline_cache = {}
_vectorizer_cache = {}


def get_pipeline():
    if 'pl' in _pipeline_cache:
        return _pipeline_cache['pl']
    path = ML_DIR / _PIPELINE_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Pipeline file not found: {path}. "
            f"Place '{_PIPELINE_FILE}' inside 'sentiment/ml/'."
        )
    pl = joblib.load(path)
    _pipeline_cache['pl'] = pl
    return pl


def get_vectorizer():
    if 'vec' in _vectorizer_cache:
        return _vectorizer_cache['vec']
    path = ML_DIR / _VECTORIZER_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Vectorizer file not found: {path}. "
            f"Place '{_VECTORIZER_FILE}' inside 'sentiment/ml/'."
        )
    vec = joblib.load(path)
    _vectorizer_cache['vec'] = vec
    return vec


def _extract_probabilities(model, X):
    """احتمال کلاس sad (index 1) رو برمی‌گردونه."""
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            if len(proba) == 2:
                return float(proba[1]), float(proba[0])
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


def predict(text: str):
    """
    1) پیش‌پردازش با preprocess_final
    2) TF-IDF transform
    3) مدل Logistic Regression pipeline پیش‌بینی می‌کنه
    class 0 = happy, class 1 = sad (طبق خواسته‌ی خودت)
    """
    from .preprocess import preprocess_final

    cleaned = preprocess_final(text)

    vectorizer = get_vectorizer()
    pipeline = get_pipeline()

    X = vectorizer.transform([cleaned])

    # ⚠️ اگر pipeline خودش شامل vectorizer هم هست، این بخش باید عوض بشه
    # فرض اینه: pipeline فقط مدل logistic regression هست (نه vectorizer)
    pred = int(pipeline.predict(X)[0])

    # sad = 1 ، happy = 0
    label = 'sad' if pred == 1 else 'happy'

    p_sad, p_happy = _extract_probabilities(pipeline, X)

    return {
        'class_index': pred,
        'label': label,
        'probability_sad': p_sad,
        'probability_happy': p_happy,
        'cleaned_text': cleaned,
        'vectorizer_features': int(X.shape[1]),
    }


def models_info():
    return [
        {
            'key': 'lr_pipeline',
            'name': 'Logistic Regression',
            'desc': 'Best pipeline (TF-IDF + Logistic Regression)',
            'icon_key': 'logistic',
        },
    ]