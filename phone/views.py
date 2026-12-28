from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, FEATURE_NAMES
from .models import PhonePrediction


@login_required
def index(request):
    history_qs = PhonePrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Mobile Price Prediction',
        'project_name_fa': 'پیش‌بینی قیمت گوشی',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'history': history_qs,
        'total_predictions': PhonePrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'phone/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        features = [float(data[name]) for name in FEATURE_NAMES]
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(features)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    PhonePrediction.objects.create(
        user=request.user,
        sale=features[0],
        weight=features[1],
        resolution=features[2],
        ppi=features[3],
        cpu_core=features[4],
        cpu_freq=features[5],
        internal_mem=features[6],
        ram=features[7],
        rear_cam=features[8],
        front_cam=features[9],
        battery=features[10],
        thickness=features[11],
        predicted_price=result['predicted_price'],
    )

    result['history_count'] = PhonePrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)