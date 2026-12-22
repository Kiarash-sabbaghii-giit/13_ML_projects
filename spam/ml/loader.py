import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent


MODEL_SPECS = {
    'rf': {
        'file': 'random_forest_classwight.pkl',        # ✅ همین که فرستادی
        'name': 'Random Forest',
        'desc': 'Balanced class-weight Random Forest',
        'icon_key': 'brain',
    },
    'svm': {
        'file': 'sv_classwight.pkl',                    # ⚠️ اسم فایل SVM خودت رو بذار
        'name': 'Linear SVM',
        'desc': 'Support Vector Machine',
        'icon_key': 'xgboost',
    },
    'lr': {
        'file': 'logestic_regression_classwight.pkl',    # ⚠️ اسم فایل Logistic Regression خودت رو بذار
        'name': 'Logistic Regression',
        'desc': 'Linear classifier',
        'icon_key': 'logistic',
    },
}

# TF-IDF vectorizer — همون اسمی که فرستادی (با typo)
_VECTORIZER_FILE = 'featue_extract_tfidf.pkl'
# =====================================================================


_vectorizer_cache = {}
_model_cache = {}


def get_vectorizer():
    if 'tfidf' in _vectorizer_cache:
        return _vectorizer_cache['tfidf']
    path = ML_DIR / _VECTORIZER_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"TF-IDF vectorizer not found: {path}. "
            f"Place '{_VECTORIZER_FILE}' inside 'spam/ml/'."
        )
    vec = joblib.load(path)
    _vectorizer_cache['tfidf'] = vec
    return vec


def get_model(model_key: str):
    if model_key in _model_cache:
        return _model_cache[model_key]
    spec = MODEL_SPECS.get(model_key)
    if spec is None:
        raise ValueError(f"Unknown model: {model_key}")
    path = ML_DIR / spec['file']
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. Place '{spec['file']}' inside 'spam/ml/'."
        )
    model = joblib.load(path)
    _model_cache[model_key] = model
    return model


def get_available_models():
    """فقط مدل‌هایی که فایل .pkl‌شون موجوده رو برمی‌گردونه."""
    out = []
    for key, spec in MODEL_SPECS.items():
        if (ML_DIR / spec['file']).exists():
            out.append({
                'key': key,
                'name': spec['name'],
                'desc': spec['desc'],
                'icon_key': spec['icon_key'],
            })
    return out


def models_info():
    return get_available_models()


def _extract_probabilities(model, X):
    """
    احتمال کلاس spam (index 1) رو برمی‌گردونه.
    اگر مدل predict_proba نداره، از decision_function + sigmoid استفاده می‌کنه.
    """
    # predict_proba (RF, LR, NB)
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            if len(proba) == 2:
                return float(proba[1]), float(proba[0])
        except Exception:
            pass

    # decision_function (LinearSVC, SVC)
    if hasattr(model, 'decision_function'):
        try:
            score = float(model.decision_function(X)[0])
            p = 1.0 / (1.0 + np.exp(-score))   # sigmoid
            return p, 1.0 - p
        except Exception:
            pass

    return None, None


def predict(text: str, model_key: str = 'rf'):
    """
    1) پیش‌پردازش متن با preprocess_text
    2) TF-IDF transform با vectorizer
    3) پیش‌بینی با مدل انتخاب‌شده
    """
    from .preprocess import preprocess_text

    cleaned = preprocess_text(text)

    vectorizer = get_vectorizer()
    model = get_model(model_key)

    X = vectorizer.transform([cleaned])
    pred = int(model.predict(X)[0])

    # ⚠️ اگر ترتیب کلاس‌ها در مدلت برعکسه (spam=0, ham=1)، این خط رو برعکس کن
    label = 'spam' if pred == 1 else 'ham'

    p_spam, p_ham = _extract_probabilities(model, X)

    return {
        'class_index': pred,
        'label': label,
        'probability_spam': p_spam,
        'probability_ham': p_ham,
        'cleaned_text': cleaned,
        'vectorizer_features': int(X.shape[1]),
    }