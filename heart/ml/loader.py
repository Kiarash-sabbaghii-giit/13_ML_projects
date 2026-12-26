import joblib
import numpy as np
from pathlib import Path

ML_DIR = Path(__file__).resolve().parent

_LR_FILE = 'best_logistic_regression.pkl'
_XGB_FILE = 'best_xgboost.pkl'

# ۱۱ ویژگی خام که کاربر وارد می‌کند
RAW_FEATURES = [
    'Age', 'Sex', 'ChestPainType', 'RestingBP', 'Cholesterol',
    'FastingBS', 'RestingECG', 'MaxHR', 'ExerciseAngina',
    'Oldpeak', 'ST_Slope',
]

# ۱۸ ستون نهایی که مدل‌ها انتظار دارند
MODEL_FEATURES = [
    'Age', 'Sex', 'RestingBP', 'Cholesterol', 'FastingBS',
    'MaxHR', 'ExerciseAngina', 'Oldpeak',
    'RestingECG_LVH', 'RestingECG_Normal', 'RestingECG_ST',
    'ChestPainType_ASY', 'ChestPainType_ATA', 'ChestPainType_NAP', 'ChestPainType_TA',
    'ST_Slope_Down', 'ST_Slope_Flat', 'ST_Slope_Up',
]

# مقادیر مجاز categorical ها
CATEGORICAL_OPTIONS = {
    'Sex': ['M', 'F'],
    'ChestPainType': ['ASY', 'ATA', 'NAP', 'TA'],
    'RestingECG': ['LVH', 'Normal', 'ST'],
    'ExerciseAngina': ['Y', 'N'],
    'ST_Slope': ['Down', 'Flat', 'Up'],
}

_lr_cache = {}
_xgb_cache = {}
_scaler_cache = {}


def get_lr_pipeline():
    if 'lr' in _lr_cache:
        return _lr_cache['lr']
    path = ML_DIR / _LR_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Logistic pipeline not found: {path}. Place '{_LR_FILE}' inside 'heart/ml/'."
        )
    pl = joblib.load(path)
    _lr_cache['lr'] = pl
    return pl


def get_xgb():
    if 'xgb' in _xgb_cache:
        return _xgb_cache['xgb']
    path = ML_DIR / _XGB_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"XGBoost model not found: {path}. Place '{_XGB_FILE}' inside 'heart/ml/'."
        )
    m = joblib.load(path)
    _xgb_cache['xgb'] = m
    return m


def get_scaler_from_pipeline():
    """scaler را از داخل Pipeline Logistic استخراج می‌کند."""
    if 'sc' in _scaler_cache:
        return _scaler_cache['sc']
    pl = get_lr_pipeline()
    sc = None
    if hasattr(pl, 'steps'):
        for name, step in pl.steps:
            if hasattr(step, 'transform') and hasattr(step, 'mean_'):
                sc = step
                break
    if sc is not None:
        _scaler_cache['sc'] = sc
    return sc


def encode_features(raw: dict) -> list:
    """
    raw: دیکشنری با ۱۱ کلید خام
    خروجی: لیست ۱۸ عددی به ترتیب MODEL_FEATURES
    """
    # مقادیر عددی
    age = float(raw['Age'])
    sex = 1.0 if str(raw['Sex']).upper() in ('M', '1', 'TRUE') else 0.0
    resting_bp = float(raw['RestingBP'])
    cholesterol = float(raw['Cholesterol'])
    fasting_bs = float(raw['FastingBS'])
    max_hr = float(raw['MaxHR'])
    exercise_angina = 1.0 if str(raw['ExerciseAngina']).upper() in ('Y', '1', 'TRUE') else 0.0
    oldpeak = float(raw['Oldpeak'])

    # one-hot ها
    cpt = str(raw['ChestPainType']).upper()
    ecg = str(raw['RestingECG']).upper()
    slope = str(raw['ST_Slope']).upper()

    # ترتیب دقیقاً مطابق MODEL_FEATURES
    return [
        age,                                           # Age
        sex,                                           # Sex
        resting_bp,                                    # RestingBP
        cholesterol,                                   # Cholesterol
        fasting_bs,                                    # FastingBS
        max_hr,                                        # MaxHR
        exercise_angina,                               # ExerciseAngina
        oldpeak,                                       # Oldpeak
        1.0 if ecg == 'LVH' else 0.0,                  # RestingECG_LVH
        1.0 if ecg == 'NORMAL' else 0.0,               # RestingECG_Normal
        1.0 if ecg == 'ST' else 0.0,                   # RestingECG_ST
        1.0 if cpt == 'ASY' else 0.0,                  # ChestPainType_ASY
        1.0 if cpt == 'ATA' else 0.0,                  # ChestPainType_ATA
        1.0 if cpt == 'NAP' else 0.0,                  # ChestPainType_NAP
        1.0 if cpt == 'TA' else 0.0,                   # ChestPainType_TA
        1.0 if slope == 'DOWN' else 0.0,               # ST_Slope_Down
        1.0 if slope == 'FLAT' else 0.0,               # ST_Slope_Flat
        1.0 if slope == 'UP' else 0.0,                 # ST_Slope_Up
    ]


def _extract_probabilities(model, X):
    if hasattr(model, 'predict_proba'):
        try:
            proba = model.predict_proba(X)[0]
            return [float(p) for p in proba]
        except Exception:
            pass
    if hasattr(model, 'decision_function'):
        try:
            s = float(model.decision_function(X)[0])
            p1 = 1.0 / (1.0 + np.exp(-s))
            return [1.0 - p1, p1]
        except Exception:
            pass
    return None


def predict(raw_features: dict, model_key: str = 'lr'):
    """
    raw_features: دیکشنری با کلیدهای RAW_FEATURES (۱۱ تا)
    """
    # اعتبارسنجی
    for name in RAW_FEATURES:
        if name not in raw_features:
            raise ValueError(f"Missing feature: {name}")

    features = encode_features(raw_features)
    X_raw = np.array([features], dtype=float)

    if model_key == 'lr':
        pl = get_lr_pipeline()
        pred = int(pl.predict(X_raw)[0])
        proba = _extract_probabilities(pl, X_raw)
    elif model_key == 'xgb':
        xgb_model = get_xgb()
        scaler = get_scaler_from_pipeline()
        X_scaled = scaler.transform(X_raw) if scaler is not None else X_raw
        pred = int(xgb_model.predict(X_scaled)[0])
        proba = _extract_probabilities(xgb_model, X_scaled)
    else:
        raise ValueError(f"Unknown model: {model_key}")

    # class 1 = disease, 0 = healthy
    label = 'disease' if pred == 1 else 'healthy'

    return {
        'class_index': pred,
        'label': label,
        'probabilities': proba,
        'probability_disease': proba[1] if proba else None,
        'probability_healthy': proba[0] if proba else None,
        'encoded_features': features,
    }


def models_info():
    return [
        {
            'key': 'lr',
            'name': 'Logistic Regression',
            'desc': 'Balanced Logistic Regression + StandardScaler',
            'icon_key': 'logistic',
        },
        {
            'key': 'xgb',
            'name': 'XGBoost',
            'desc': 'Gradient Boosted Trees',
            'icon_key': 'xgboost',
        },
    ]