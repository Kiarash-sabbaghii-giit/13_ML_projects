from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, FEATURE_NAMES
from .models import CancerPrediction


@login_required
def index(request):
    history_qs = CancerPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Breast Cancer Detection',
        'project_name_fa': 'تشخیص سرطان سینه',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'history': history_qs,
        'total_predictions': CancerPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'cancer/index.html', context)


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

    CancerPrediction.objects.create(
        user=request.user,
        mean_radius=features[0],
        mean_texture=features[1],
        mean_perimeter=features[2],
        mean_area=features[3],
        mean_smoothness=features[4],
        mean_compactness=features[5],
        mean_concavity=features[6],
        mean_concave_points=features[7],
        mean_symmetry=features[8],
        mean_fractal_dimension=features[9],
        predicted_label=result['label'],
        probability_malignant=result['probability_malignant'],
    )

    result['history_count'] = CancerPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)