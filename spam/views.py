from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info
from .models import SpamPrediction


@login_required
def index(request):
    history_qs = SpamPrediction.objects.filter(user=request.user)[:10]
    available_models = models_info()

    context = {
        'project_name': 'SMS Spam Detection',
        'project_name_fa': 'تشخیص پیامک اسپم',
        'models': available_models,
        'default_model': available_models[0]['key'] if available_models else None,
        'history': history_qs,
        'total_predictions': SpamPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'spam/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        text = (data.get('text') or '').strip()
        model_key = data.get('model') or 'nb'
    except (ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    if not text:
        return JsonResponse({'error': 'Please enter some text.'}, status=400)

    try:
        result = predict(text, model_key)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    SpamPrediction.objects.create(
        user=request.user,
        text=text[:2000],
        model_name=model_key,
        predicted_label=result['label'],
        probability=result['probability_spam'],
    )

    result['history_count'] = SpamPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)