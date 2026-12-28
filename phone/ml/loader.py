import joblib
import numpy as np
from pathlib import Path

# ============================================================
# ✅ وصله‌ی سازگاری برای SimpleImputer (رفع خطای _fill_dtype)
# ============================================================
# ============================================================
# ✅ وصله‌ی سازگاری برای SimpleImputer (نسخه‌ی اصلاح‌شده)
# ============================================================
import sklearn.impute
from sklearn.impute import SimpleImputer

if not hasattr(SimpleImputer, '_fill_dtype'):
    if not hasattr(SimpleImputer, '_original_transform'):
        SimpleImputer._original_transform = SimpleImputer.transform

    def _patched_simple_imputer_transform(self, X):
        if not hasattr(self, '_fill_dtype'):
            if hasattr(self, 'statistics_'):
                self._fill_dtype = self.statistics_.dtype
            else:
                self._fill_dtype = np.float64
        # ⚠️ بدون پاس دادن copy — فقط X را بده
        return self._original_transform(X)

    SimpleImputer.transform = _patched_simple_imputer_transform
# ============================================================
# پایان وصله
# ============================================================
# ============================================================
# پایان وصله
# ============================================================


ML_DIR = Path(__file__).resolve().parent

_MODEL_FILE = 'best_phone_price_model.pkl'
_SCALER_FILE = 'scaler_cellphone.pkl'

# ۱۲ ویژگی به ترتیب feature_names_in_ مدل
FEATURE_NAMES = [
    'Sale', 'weight', 'resoloution', 'ppi', 'cpu core',
    'cpu freq', 'internal mem', 'ram', 'RearCam',
    'Front_Cam', 'battery', 'thickness',
]

_model_cache = {}
_scaler_cache = {}


def get_model():
    if 'm' in _model_cache:
        return _model_cache['m']
    path = ML_DIR / _MODEL_FILE
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. "
            f"Place '{_MODEL_FILE}' inside 'phone/ml/'."
        )
    m = joblib.load(path)
    _model_cache['m'] = m
    return m


def get_scaler():
    if 's' in _scaler_cache:
        return _scaler_cache['s']
    path = ML_DIR / _SCALER_FILE
    if not path.exists():
        return None
    s = joblib.load(path)
    _scaler_cache['s'] = s
    return s


def predict(features: list):
    """
    features: ۱۲ عدد به ترتیب FEATURE_NAMES
    خروجی: قیمت پیش‌بینی‌شده
    """
    if len(features) != len(FEATURE_NAMES):
        raise ValueError(f"Expected {len(FEATURE_NAMES)} features, got {len(features)}")

    model = get_model()
    X_raw = np.array([features], dtype=float)

    # اگر Pipeline خودش imputer + scaler دارد، مستقیم X_raw را می‌دهیم
    if hasattr(model, 'steps'):
        X_input = X_raw
    else:
        sc = get_scaler()
        X_input = sc.transform(X_raw) if sc is not None else X_raw

    pred = float(model.predict(X_input)[0])

    return {
        'predicted_price': round(pred, 2),
    }


def models_info():
    return [
        {
            'key': 'knn',
            'name': 'KNN Regressor (Pipeline)',
            'desc': 'Median Imputer + StandardScaler + KNN (k=9)',
            'icon_key': 'knn',
        },
    ]