# from django.shortcuts import render
# from .forms import WaterInputForm, FEATURES
# from .utils import predict_single_row, predict_from_dataframe
# import pandas as pd

# def home(request):
#     return render(request, 'predictor/home.html')

# def about(request):
#     return render(request, 'predictor/about.html')

# def predict_view(request):
#     context = {}
#     if request.method == 'POST':
#         form = WaterInputForm(request.POST, request.FILES)
#         if form.is_valid():
#             csv_file = form.cleaned_data.get('csv_file')

#             # --- CSV upload mode ---
#             if csv_file:
#                 try:
#                     df = pd.read_csv(csv_file)
#                 except Exception as e:
#                     context['error'] = f'Error reading CSV: {e}'
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 missing = [f for f in FEATURES if f not in df.columns]
#                 if missing:
#                     context['error'] = 'CSV missing columns: ' + ', '.join(missing)
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 df = df[FEATURES].astype(float)
#                 preds = predict_from_dataframe(df)

#                 results = []
#                 for i, row in df.iterrows():
#                     out = dict(row)
#                     out.update(preds[i])
#                     results.append(out)

#                 return render(request, 'predictor/results.html',
#                               {'results': results, 'is_batch': True})

#             # --- Manual input mode ---
#             row_dict = {f: form.cleaned_data[f] for f in FEATURES}
#             result = predict_single_row(row_dict)
#             output = {**row_dict, **result}

#             return render(request, 'predictor/results.html',
#                           {'results': [output], 'is_batch': False})

#     else:
#         form = WaterInputForm()

#     return render(request, 'predictor/predict.html', {'form': form})
""" --------------------------------------------------------------------------------"""

# from django.shortcuts import render
# from .forms import WaterInputForm, FEATURES
# from .utils import predict_single_row, predict_from_dataframe
# import pandas as pd

# def home(request):
#     return render(request, 'predictor/home.html')

# def about(request):
#     return render(request, 'predictor/about.html')

# def predict_view(request):
#     context = {}
#     if request.method == 'POST':
#         form = WaterInputForm(request.POST, request.FILES)
#         if form.is_valid():
#             csv_file = form.cleaned_data.get('csv_file')

#             # CSV upload mode
#             if csv_file:
#                 try:
#                     df = pd.read_csv(csv_file)
#                 except Exception as e:
#                     context['error'] = f'Error reading CSV: {e}'
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # check CSV has required columns
#                 missing = [f for f in FEATURES if f not in df.columns]
#                 if missing:
#                     context['error'] = 'CSV missing columns: ' + ', '.join(missing)
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # Keep only FEATURES and cast to float
#                 df = df[FEATURES].astype(float)
#                 preds = predict_from_dataframe(df)

#                 results = []
#                 for i, row in df.iterrows():
#                     out = dict(row)
#                     out.update(preds[i])
#                     results.append(out)

#                 return render(request, 'predictor/results.html',
#                               {'results': results, 'is_batch': True})

#             # Manual input mode
#             row_dict = {f: form.cleaned_data[f] for f in FEATURES}
#             result = predict_single_row(row_dict)
#             output = {**row_dict, **result}
#             return render(request, 'predictor/results.html',
#                           {'results': [output], 'is_batch': False})
#     else:
#         form = WaterInputForm()

#     return render(request, 'predictor/predict.html', {'form': form})
"""------------------------------------------------------------------------------------ working code below"""
# from django.shortcuts import render
# from .forms import WaterInputForm, FEATURES
# from .utils import predict_single_row, predict_from_dataframe
# import pandas as pd


# def home(request):
#     """Render home page."""
#     return render(request, 'predictor/home.html')


# def about(request):
#     """Render about page."""
#     return render(request, 'predictor/about.html')


# def predict_view(request):
#     """
#     Handle both manual input and CSV upload prediction.
#     Includes debugging prints for monitoring.
#     """
#     context = {}
#     print("📥 Enter predict_view - method:", request.method)
#     if request.method == 'POST':
#         form = WaterInputForm(request.POST, request.FILES)
#         print("📥 POST request received")
#         print("FILES keys:", list(request.FILES.keys()))
#         print("FILES repr:", repr(request.FILES))

#         if form.is_valid():
#             csv_file = form.cleaned_data.get('csv_file')

#             # === CSV Upload Mode ===
#             if csv_file:
#                 print("✅ CSV upload received:", csv_file.name)
#                 try:
#                     # Reset pointer (sometimes Django reads halfway)
#                     csv_file.seek(0)

#                     # Force comma delimiter
#                     df = pd.read_csv(csv_file, sep=",", engine="python")
#                     print("✅ CSV read successfully:", df.shape)

#                 except Exception as e:
#                     print("❌ CSV read error:", e)
#                     context['error'] = f'Error reading CSV: {e}'
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # Check for required columns
#                 missing = [f for f in FEATURES if f not in df.columns]
#                 if missing:
#                     print("⚠️ Missing columns in CSV:", missing)
#                     context['error'] = 'CSV missing columns: ' + ', '.join(missing)
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # Select only valid columns and convert to float
#                 try:
#                     df = df[FEATURES].astype(float)
#                     print("✅ DataFrame formatted correctly:", df.shape)
#                 except Exception as e:
#                     print("❌ Column conversion error:", e)
#                     context['error'] = f"Column conversion error: {e}"
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # Run model predictions
#                 try:
#                     preds = predict_from_dataframe(df)
#                     print("✅ Predictions completed successfully for", len(preds), "rows.")
#                 except Exception as e:
#                     print("❌ Prediction error:", e)
#                     context['error'] = f"Prediction error: {e}"
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#                 # Combine results
#                 results = []
#                 for i, row in df.iterrows():
#                     out = dict(row)
#                     out.update(preds[i])
#                     results.append(out)
#                 print("✅ Final results prepared successfully.")

#                 return render(
#                     request,
#                     'predictor/results.html',
#                     {'results': results, 'is_batch': True}
#                 )

#             # === Manual Input Mode ===
#             else:
#                 try:
#                     row_dict = {f: form.cleaned_data[f] for f in FEATURES}
#                     print("✅ Manual input received:", row_dict)
#                     result = predict_single_row(row_dict)
#                     output = {**row_dict, **result}
#                     print("✅ Manual prediction successful:", output)
#                     return render(
#                         request,
#                         'predictor/results.html',
#                         {'results': [output], 'is_batch': False}
#                     )
#                 except Exception as e:
#                     print("❌ Manual prediction error:", e)
#                     context['error'] = f"Error during manual prediction: {e}"
#                     return render(request, 'predictor/predict.html', {'form': form, **context})

#         else:
#             print("⚠️ Invalid form input")
#             context['error'] = "Invalid form data. Please check your input values."

#     else:
#         form = WaterInputForm()

#     return render(request, 'predictor/predict.html', {'form': form})
"""-------------images included--------------------------------------------"""
from django.shortcuts import render
from django.templatetags.static import static
from .forms import WaterInputForm, FEATURES
from .utils import predict_single_row

# =============================
# 🧭 Static Mappings (Images + Descriptions)
# =============================

CONTAMINANT_MAP = {
    "Chemical-heavy": {
        "image": "chemical-heavy.jpg",
        "text": "Contains excessive chemicals like detergents that harm aquatic life."
    },
    "Microbial-heavy": {
        "image": "microbial-heavy.jpg",
        "text": "High bacterial load can cause infections and odors."
    },
    "Heavy-metal-heavy": {
        "image": "heavy-metal.jpg",
        "text": "Toxic metals like lead and mercury accumulate in organisms."
    },
    "Mixed": {
        "image": "mixed.jpg",
        "text": "Combination of multiple contaminants, causing both chemical and biological pollution."
    },
    "NR": {
        "image": "nr.jpg",
        "text": "Not recognized / no predominant contaminant."
    }
}

TREATMENT_MAP = {
    "Sand Filter": {
        "image": "sand-filter.jpg",
        "text": "Removes suspended solids and particles."
    },
    "Activated Carbon": {
        "image": "activated-carbon.jpg",
        "text": "Adsorbs chemicals and reduces odor/color."
    },
    "UV/Chlorination": {
        "image": "uv-chlorination.jpg",
        "text": "Disinfects microbial contaminants."
    },
    "Biochar": {
        "image": "biochar.jpg",
        "text": "Absorbs pollutants and improves water quality."
    },
    "Membrane Filtration": {
        "image": "membrane-filtration.jpg",
        "text": "Removes even fine contaminants and pathogens."
    },
    "Combined": {
        "image": "combined.jpg",
        "text": "Multi-stage filtration for high contamination levels."
    }
}

# =============================
# 🌐 View Functions
# =============================

def home(request):
    """Render home page."""
    return render(request, 'predictor/home.html')


def about(request):
    """Render about page."""
    return render(request, 'predictor/about.html')


def predict_view(request):
    """
    Handles manual prediction input and returns structured result
    including images and descriptions for contaminant and treatment types.
    """
    context = {}
    print("📥 Enter predict_view - method:", request.method)

    if request.method == 'POST':
        form = WaterInputForm(request.POST)
        print("📥 POST request received")

        if form.is_valid():
            try:
                # --- Collect form input ---
                row_dict = {f: form.cleaned_data[f] for f in FEATURES}
                print("✅ Manual input received:", row_dict)

                # --- Run prediction ---
                result = predict_single_row(row_dict)
                output = {**row_dict, **result}
                print("✅ Prediction successful:", output)

                # --- Extract model outputs ---
                contaminant_name = result.get('ContaminantType', 'NR')
                treatment_name = result.get('RecommendedTreatment', 'Combined')

                # --- Fetch mapping info ---
                cinfo = CONTAMINANT_MAP.get(contaminant_name, CONTAMINANT_MAP['NR'])
                tinfo = TREATMENT_MAP.get(treatment_name, TREATMENT_MAP['Combined'])

                # --- Attach static URLs and text ---
                output['contaminant_image'] = static(f'predictor/images/{cinfo["image"]}')
                output['contaminant_desc'] = cinfo["text"]

                output['treatment_image'] = static(f'predictor/images/{tinfo["image"]}')
                output['treatment_desc'] = tinfo["text"]

                # --- Return enhanced result ---
                return render(
                    request,
                    'predictor/results.html',
                    {'results': [output], 'is_batch': False}
                )

            except Exception as e:
                print("❌ Prediction error:", e)
                context['error'] = f"Error during prediction: {e}"
                return render(request, 'predictor/predict.html', {'form': form, **context})

        else:
            print("⚠️ Invalid form input")
            context['error'] = "Invalid form data. Please check your inputs."

    else:
        form = WaterInputForm()

    return render(request, 'predictor/predict.html', {'form': form})
