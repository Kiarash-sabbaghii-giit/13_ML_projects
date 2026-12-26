from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, RAW_FEATURES, CATEGORICAL_OPTIONS
from .models import HeartPrediction


@login_required
def index(request):
    history_qs = HeartPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Heart Disease Prediction',
        'project_name_fa': 'تشخیص بیماری قلبی',
        'models': models_info(),
        'raw_features': RAW_FEATURES,
        'categorical_options': CATEGORICAL_OPTIONS,
        'history': history_qs,
        'total_predictions': HeartPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'heart/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        raw = {name: data[name] for name in RAW_FEATURES}
        model_key = data.get('model') or 'lr'
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(raw, model_key)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    # ذخیره در تاریخچه (مقادیر خام ۱۱ تایی)
    HeartPrediction.objects.create(
        user=request.user,
        age=float(raw['Age']),
        sex=1.0 if str(raw['Sex']).upper() == 'M' else 0.0,
        resting_bp=float(raw['RestingBP']),
        cholesterol=float(raw['Cholesterol']),
        fasting_bs=float(raw['FastingBS']),
        max_hr=float(raw['MaxHR']),
        exercise_angina=1.0 if str(raw['ExerciseAngina']).upper() == 'Y' else 0.0,
        oldpeak=float(raw['Oldpeak']),
        resting_ecg_lvh=1.0 if str(raw['RestingECG']).upper() == 'LVH' else 0.0,
        resting_ecg_normal=1.0 if str(raw['RestingECG']).upper() == 'NORMAL' else 0.0,
        resting_ecg_st=1.0 if str(raw['RestingECG']).upper() == 'ST' else 0.0,
        chest_pain_asy=1.0 if str(raw['ChestPainType']).upper() == 'ASY' else 0.0,
        chest_pain_ata=1.0 if str(raw['ChestPainType']).upper() == 'ATA' else 0.0,
        chest_pain_nap=1.0 if str(raw['ChestPainType']).upper() == 'NAP' else 0.0,
        chest_pain_ta=1.0 if str(raw['ChestPainType']).upper() == 'TA' else 0.0,
        st_slope_down=1.0 if str(raw['ST_Slope']).upper() == 'DOWN' else 0.0,
        st_slope_flat=1.0 if str(raw['ST_Slope']).upper() == 'FLAT' else 0.0,
        st_slope_up=1.0 if str(raw['ST_Slope']).upper() == 'UP' else 0.0,
        model_name=model_key,
        predicted_label=result['label'],
        probability_disease=result['probability_disease'],
    )

    result['history_count'] = HeartPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)