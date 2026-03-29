# import os
# import joblib
# import numpy as np
# import pandas as pd
# from django.conf import settings

# # --- Model file paths ---
# MODEL_DIR = os.path.join(settings.BASE_DIR, 'model_files')
# STAGE1_PATH = os.path.join(MODEL_DIR, 'stage1_cls_pipeline.joblib')
# STAGE2_PATH = os.path.join(MODEL_DIR, 'stage2_pipeline.joblib')
# STAGE3_PATH = os.path.join(MODEL_DIR, 'stage3_pipeline.joblib')

# # --- Feature order (must match training) ---
# FEATURE_ORDER = [
#     'pH',
#     'Turbidity',
#     'Conductivity',
#     'TDS',
#     'DO',
#     'BOD',
#     'COD',
#     'Nitrate',
#     'Phosphate',
#     'HeavyMetals',
#     'MicrobialCount',
#     'OilGrease'
# ]

# # --- cache models so they’re not reloaded every time ---
# _models = {}

# def load_model(path):
#     if path not in _models:
#         _models[path] = joblib.load(path)
#     return _models[path]


# # --- helper to detect "Safe" ---
# def is_safe_label(label):
#     s = str(label).strip().lower()
#     return s in ['safe', '0', 'false', 'none', 'nan']


# # --- prediction for one record ---
# def predict_single_row(row_dict):
#     X = np.array([row_dict[f] for f in FEATURE_ORDER]).reshape(1, -1)

#     stage1 = load_model(STAGE1_PATH)
#     stage1_pred = stage1.predict(X)[0]

#     result = {
#         'WaterQuality': stage1_pred,
#         'ContaminantType': None,
#         'RecommendedTreatment': None
#     }

#     if is_safe_label(stage1_pred):
#         # Safe -> stop here
#         return result

#     # Unsafe -> run Stage2 + Stage3
#     stage2 = load_model(STAGE2_PATH)
#     stage3 = load_model(STAGE3_PATH)

#     result['ContaminantType'] = stage2.predict(X)[0]
#     result['RecommendedTreatment'] = stage3.predict(X)[0]

#     return result


# # --- prediction for batch (CSV) ---
# def predict_from_dataframe(df):
#     results = []
#     for _, row in df.iterrows():
#         row_dict = {f: row[f] for f in FEATURE_ORDER}
#         res = predict_single_row(row_dict)
#         results.append(res)
#     return results
"""---------------------------------------------------------------------------------------------"""
# import os
# import joblib
# import pandas as pd
# from django.conf import settings

# # Paths to saved model files
# MODEL_DIR = os.path.join(settings.BASE_DIR, 'model_files')
# STAGE1_PATH = os.path.join(MODEL_DIR, 'stage1_cls_pipeline.joblib')
# STAGE2_PATH = os.path.join(MODEL_DIR, 'stage2_pipeline.joblib')
# STAGE3_PATH = os.path.join(MODEL_DIR, 'stage3_pipeline.joblib')

# # Final feature list (12 features)
# FEATURE_ORDER = [
#     'pH',
#     'Turbidity',
#     'Conductivity',
#     'TDS',
#     'DO',
#     'BOD',
#     'COD',
#     'Nitrate',
#     'Phosphate',
#     'HeavyMetals',
#     'MicrobialCount',
#     'OilGrease'
# ]

# # Cache for loaded models
# _models = {}

# def load_model(path):
#     if path not in _models:
#         obj = joblib.load(path)
#         # Some stages save just pipe, some save dict {"pipe": ..., "classes": ...}
#         if isinstance(obj, dict) and "pipe" in obj:
#             _models[path] = obj["pipe"]
#         else:
#             _models[path] = obj
#     return _models[path]

# def is_safe_label(label):
#     """Check if Stage 1 output means Safe."""
#     s = str(label).strip().lower()
#     return s in ['safe', '0', 'false', 'none', 'nan']

# def predict_single_row(row_dict):
#     """
#     Takes dict of feature:value and runs through Stage 1 → maybe Stage 2 + 3.
#     """
#     # Build DataFrame (not NumPy array) to preserve column names
#     X = pd.DataFrame([row_dict], columns=FEATURE_ORDER)

#     # Stage 1
#     stage1 = load_model(STAGE1_PATH)
#     stage1_pred = stage1.predict(X)[0]

#     result = {
#         'WaterQuality': stage1_pred,
#         'ContaminantType': None,
#         'RecommendedTreatment': None
#     }

#     # If Safe → stop here
#     if is_safe_label(stage1_pred):
#         return result

#     # If Unsafe → run Stage 2 + Stage 3
#     stage2 = load_model(STAGE2_PATH)
#     stage3 = load_model(STAGE3_PATH)

#     stage2_pred = stage2.predict(X)[0]
#     stage3_pred = stage3.predict(X)[0]

#     result['ContaminantType'] = stage2_pred
#     result['RecommendedTreatment'] = stage3_pred

#     return result


# def predict_from_dataframe(df):
#     """
#     For CSV uploads — run predictions row by row.
#     """
#     results = []
#     df = df[FEATURE_ORDER].copy()
#     for _, row in df.iterrows():
#         row_dict = {f: row[f] for f in FEATURE_ORDER}
#         res = predict_single_row(row_dict)
#         results.append(res)
#     return results
"""----------------------------------------------------------------------------------"""
import os
import joblib
import pandas as pd
from django.conf import settings

# === MODEL PATHS ===
MODEL_DIR = os.path.join(settings.BASE_DIR, 'model_files')
STAGE1_PATH = os.path.join(MODEL_DIR, 'stage1_cls_pipeline.joblib')
STAGE2_PATH = os.path.join(MODEL_DIR, 'stage2_pipeline.joblib')
STAGE3_PATH = os.path.join(MODEL_DIR, 'stage3_pipeline.joblib')

# === FEATURES ORDER ===
FEATURE_ORDER = [
    'pH', 'Turbidity', 'Conductivity', 'TDS', 'DO',
    'BOD', 'COD', 'Nitrate', 'Phosphate',
    'HeavyMetals', 'MicrobialCount', 'OilGrease'
]

# === GLOBAL CACHE (prevents reloading XGBoost models repeatedly) ===
_models_cache = {}


def load_model(path):
    """Load joblib model only once (thread-safe caching)."""
    if path not in _models_cache:
        print(f"🔹 Loading model: {os.path.basename(path)}")
        obj = joblib.load(path)
        if isinstance(obj, dict) and "pipe" in obj:
            _models_cache[path] = obj["pipe"]
        else:
            _models_cache[path] = obj
    return _models_cache[path]


def is_safe_label(label):
    """Check if Stage 1 output means Safe."""
    s = str(label).strip().lower()
    return s in ['safe', '0', 'false', 'none', 'nan']


def predict_single_row(row_dict):
    """Predict for one input (manual mode)."""
    X = pd.DataFrame([row_dict], columns=FEATURE_ORDER)

    # Load once
    stage1 = load_model(STAGE1_PATH)
    stage1_pred = stage1.predict(X)[0]

    result = {'WaterQuality': stage1_pred, 'ContaminantType': None, 'RecommendedTreatment': None}

    if is_safe_label(stage1_pred):
        return result

    stage2 = load_model(STAGE2_PATH)
    stage3 = load_model(STAGE3_PATH)

    result['ContaminantType'] = stage2.predict(X)[0]
    result['RecommendedTreatment'] = stage3.predict(X)[0]
    return result


def predict_from_dataframe(df):
    """Batch prediction for CSV uploads (efficient + single model load)."""
    # Ensure DataFrame columns match training
    df = df[FEATURE_ORDER].copy()

    # Load models once
    stage1 = load_model(STAGE1_PATH)
    stage2 = load_model(STAGE2_PATH)
    stage3 = load_model(STAGE3_PATH)

    print(f"🔹 Predicting Stage 1 for {len(df)} samples...")
    stage1_preds = stage1.predict(df)

    results = []
    unsafe_rows = df.loc[[i for i, pred in enumerate(stage1_preds) if str(pred).lower() == 'unsafe']]
    print(f"   Unsafe samples: {len(unsafe_rows)}")

    # Stage 2 + 3 only for unsafe
    if not unsafe_rows.empty:
        stage2_preds = stage2.predict(unsafe_rows)
        stage3_preds = stage3.predict(unsafe_rows)

    for i, pred in enumerate(stage1_preds):
        result = {
            'WaterQuality': pred,
            'ContaminantType': None,
            'RecommendedTreatment': None
        }

        if str(pred).lower() == 'unsafe':
            unsafe_index = unsafe_rows.index.get_loc(i)
            result['ContaminantType'] = stage2_preds[unsafe_index]
            result['RecommendedTreatment'] = stage3_preds[unsafe_index]

        results.append(result)

    print("✅ Batch prediction completed successfully.")
    return results
