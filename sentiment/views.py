from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info
from .models import SentimentPrediction


@login_required
def index(request):
    history_qs = SentimentPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Persian Comment Sentiment',
        'project_name_fa': 'تحلیل احساسات کامنت فارسی',
        'models': models_info(),
        'history': history_qs,
        'total_predictions': SentimentPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'sentiment/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        text = (data.get('text') or '').strip()
    except (ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    if not text:
        return JsonResponse({'error': 'Please enter a comment.'}, status=400)

    try:
        result = predict(text)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    SentimentPrediction.objects.create(
        user=request.user,
        text=text[:2000],
        predicted_label=result['label'],
        probability=result['probability_sad'],
    )

    result['history_count'] = SentimentPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)