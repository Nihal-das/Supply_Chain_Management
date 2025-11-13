from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import pandas as pd
import joblib
import os
import json
from django.conf import settings

# ==============================
# 1. Load model once
# ==============================
MODEL_PATH = os.path.join(os.path.dirname(__file__), "ml", "xgboost_model.pkl")
model = joblib.load(MODEL_PATH)

# ==============================
# 2. Define expected features
# ==============================
FEATURES = [
    "week_of_the_month_first_week",
    "second",
    "third",
    "fourth_or_fifth_week",
    "day_of_the_week_monday_to_friday",
    "day_of_the_week_saturday",
    "day_of_the_week_sunday",
    "promo_active",
    "holiday",
    "season_summer",
    "season_winter",
    "season_spring",
    "season_fall",
    "stock_level",
    "price_discount"
]

# ==============================
# 3. Frontend home page
# ==============================
def index(request):
    return render(request, 'forecast/index.html')


# ==============================
# 4. Predict via JSON POST
# ==============================
@csrf_exempt
def predict_orders(request):
    if request.method == "POST":
        try:
            # Try to parse JSON
            data = json.loads(request.body)
            
            # If data is a list of records, convert to DataFrame
            if isinstance(data, list):
                df = pd.DataFrame(data)
            else:
                df = pd.DataFrame([data])

            # Make sure all expected features exist
            missing_cols = set(FEATURES) - set(df.columns)
            if missing_cols:
                return JsonResponse({"error": f"Missing columns: {missing_cols}"}, status=400)

            df = df[FEATURES]  # reorder columns
            
            # Predict
            prediction = model.predict(df)
            prediction_list = prediction.tolist()  # convert to JSON serializable
            
            return JsonResponse({"prediction": prediction_list})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"message": "Send a POST request with input data."})


# ==============================
# 5. Predict via CSV upload
# ==============================
@csrf_exempt
def predict_csv(request):
    if request.method == "POST" and request.FILES.get("dataset"):
        try:
            uploaded_file = request.FILES["dataset"]
            df = pd.read_csv(uploaded_file)

            # Clean column names
            df.columns = (
                df.columns.str.strip()
                .str.lower()
                .str.replace(" ", "_")
                .str.replace("-", "_")
                .str.replace(r"[()]", "", regex=True)
            )

            # Check for missing columns
            missing_cols = set(FEATURES) - set(df.columns)
            if missing_cols:
                return render(request, 'forecast/index.html', {"error": f"Missing columns: {missing_cols}"})

            # Reorder features
            df_features = df[FEATURES]
            df["predicted_orders"] = model.predict(df_features)

            # Save CSV
            save_dir = os.path.join(settings.MEDIA_ROOT, "predictions")
            os.makedirs(save_dir, exist_ok=True)
            save_path = os.path.join(save_dir, f"predicted_{uploaded_file.name}")
            df.to_csv(save_path, index=False)

            # For template, use MEDIA_URL
            file_url = os.path.join(settings.MEDIA_URL, "predictions", f"predicted_{uploaded_file.name}")


            # Render results page
            return render(request, 'forecast/results.html', {
            "tables": [df.head().to_html(classes='table table-striped', index=False)],
            "file_saved": file_url,
            "predictions": df["predicted_orders"].tolist()
        })

        except Exception as e:
            return render(request, 'forecast/index.html', {"error": str(e)})

    return render(request, 'forecast/index.html', {"error": "No file uploaded."})