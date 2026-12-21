from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, FEATURE_NAMES
from .models import DiabetesPrediction


@login_required
def index(request):
    history_qs = DiabetesPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Diabetes Prediction',
        'project_name_fa': 'تشخیص دیابت',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'history': history_qs,
        'total_predictions': DiabetesPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'diabetes/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        features = [
            float(data['pregnancies']),
            float(data['glucose']),
            float(data['blood_pressure']),
            float(data['skin_thickness']),
            float(data['insulin']),
            float(data['bmi']),
            float(data['diabetes_pedigree_function']),
            float(data['age']),
        ]
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(features)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    DiabetesPrediction.objects.create(
        user=request.user,
        pregnancies=features[0],
        glucose=features[1],
        blood_pressure=features[2],
        skin_thickness=features[3],
        insulin=features[4],
        bmi=features[5],
        diabetes_pedigree_function=features[6],
        age=features[7],
        predicted_label=result['label'],
        probability=result['probability_diabetic'],
    )

    result['history_count'] = DiabetesPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)