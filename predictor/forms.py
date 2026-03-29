# from django import forms

# # --- Input features ---
# FEATURES = [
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
#     'OilGrease',
#     'WQI'
# ]

# class WaterInputForm(forms.Form):
#     # numeric inputs
#     for feat in FEATURES:
#         locals()[feat] = forms.FloatField(label=feat, required=True)
#     del feat

#     # CSV upload (optional)
#     csv_file = forms.FileField(
#         required=False,
#         help_text='Upload CSV with columns: ' + ', '.join(FEATURES)
#     )

# from django import forms

# # FINAL input features — 12 features (WQI removed)
# FEATURES = [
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

# class WaterInputForm(forms.Form):
#     # Create numeric fields for features
#     for feat in FEATURES:
#         locals()[feat] = forms.FloatField(label=feat, required=True)
#     del feat

#     # CSV upload (optional). Help text must mention the 12 columns.
#     csv_file = forms.FileField(
#         required=False,
#         help_text='Upload CSV with columns: ' + ', '.join(FEATURES)
#     )
"""-------------------------------------------------------------------------------"""

from django import forms

# Final 12 input features
FEATURES = [
    'pH',
    'Turbidity',
    'Conductivity',
    'TDS',
    'DO',
    'BOD',
    'COD',
    'Nitrate',
    'Phosphate',
    'HeavyMetals',
    'MicrobialCount',
    'OilGrease'
]

# Define valid input ranges for each parameter
RANGES = {
    'pH': (1, 14),
    'Turbidity': (0, 10000),          # extended slightly for 1000+
    'Conductivity': (0, 20000),       # extended slightly for 10000+
    'TDS': (0, 2000),
    'DO': (0, 14),
    'BOD': (0, 300),
    'COD': (0, 1000),
    'Nitrate': (0, 50),
    'Phosphate': (0, 4),
    'HeavyMetals': (0.001, 10),       # 0.001 to 10 mg/L+
    'MicrobialCount': (0, 10000000),  # extended for 1,000,000+
    'OilGrease': (0, 20)
}

class WaterInputForm(forms.Form):
    """
    Form with range restrictions for all 12 features.
    """

    # Dynamically create float fields with min/max
    for feat in FEATURES:
        min_val, max_val = RANGES[feat]
        locals()[feat] = forms.FloatField(
            label=feat,
            required=True,
            min_value=min_val,
            max_value=max_val,
            widget=forms.NumberInput(attrs={
                'step': 'any',
                'placeholder': f'{min_val} - {max_val}'
            }),
            help_text=f'Allowed range: {min_val} - {max_val}'
        )
    del feat

    # Optional CSV upload
    csv_file = forms.FileField(
        required=False,
        help_text='Upload CSV with columns: ' + ', '.join(FEATURES)
    )
