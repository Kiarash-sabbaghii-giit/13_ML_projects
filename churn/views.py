from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import (
    predict, models_info, FEATURE_NAMES, CATEGORICAL_OPTIONS, _bool_to_int
)
from .models import ChurnPrediction


@login_required
def index(request):
    history_qs = ChurnPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Bank Churn Prediction',
        'project_name_fa': 'پیش‌بینی ترک مشتری',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'categorical_options': CATEGORICAL_OPTIONS,
        'history': history_qs,
        'total_predictions': ChurnPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'churn/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        raw = {name: data[name] for name in FEATURE_NAMES}
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(raw)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    ChurnPrediction.objects.create(
        user=request.user,
        credit_score=float(raw['CreditScore']),
        geography=str(raw['Geography']),
        gender=str(raw['Gender']),
        age=float(raw['Age']),
        tenure=float(raw['Tenure']),
        balance=float(raw['Balance']),
        num_of_products=float(raw['NumOfProducts']),
        has_cr_card=_bool_to_int(raw['HasCrCard']),
        is_active_member=_bool_to_int(raw['IsActiveMember']),
        estimated_salary=float(raw['EstimatedSalary']),
        predicted_label=result['label'],
        probability_churned=result['probability_churned'],
    )

    result['history_count'] = ChurnPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)