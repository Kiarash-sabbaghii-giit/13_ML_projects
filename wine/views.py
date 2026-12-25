from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, FEATURE_NAMES
from .models import WinePrediction


@login_required
def index(request):
    history_qs = WinePrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Wine Classification',
        'project_name_fa': 'تشخیص کیفیت شراب',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'history': history_qs,
        'total_predictions': WinePrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'wine/index.html', context)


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

    prob_selected = None
    if result['probabilities'] is not None:
        prob_selected = result['probabilities'][result['class_index']]

    WinePrediction.objects.create(
        user=request.user,
        alcohol=features[0],
        malic_acid=features[1],
        ash=features[2],
        alcalinity_of_ash=features[3],
        magnesium=features[4],
        total_phenols=features[5],
        flavanoids=features[6],
        nonflavanoid_phenols=features[7],
        proanthocyanins=features[8],
        color_intensity=features[9],
        hue=features[10],
        od280_od315=features[11],
        proline=features[12],
        predicted_label=result['label'],
        predicted_class_index=result['class_index'],
        probability=prob_selected,
    )

    result['history_count'] = WinePrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)