from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, IRIS_CLASSES, FEATURE_NAMES
from .models import IrisPrediction


@login_required
def index(request):
    history_qs = IrisPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Iris Classification',
        'project_name_fa': 'پیش‌بینی گل زنبق',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'classes': IRIS_CLASSES,
        'history': history_qs,
        'total_predictions': IrisPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'iris/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        model_name = data.get('model', 'knn')
        features = [
            float(data['sepal_length']),
            float(data['sepal_width']),
            float(data['petal_length']),
            float(data['petal_width']),
        ]
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(model_name, features)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    IrisPrediction.objects.create(
        user=request.user,
        model_name=model_name,
        sepal_length=features[0],
        sepal_width=features[1],
        petal_length=features[2],
        petal_width=features[3],
        predicted_class=result['class_name'],
        probabilities=result['probabilities_map'],
    )

    result['history_count'] = IrisPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)


@login_required
def api_history(request):
    rows = IrisPrediction.objects.filter(user=request.user)[:10]
    data = [{
        'model': r.model_name,
        'features': [r.sepal_length, r.sepal_width, r.petal_length, r.petal_width],
        'predicted_class': r.predicted_class,
        'created_at': r.created_at.strftime('%Y-%m-%d %H:%M'),
    } for r in rows]
    return JsonResponse({'history': data, 'total': IrisPrediction.objects.filter(user=request.user).count()})