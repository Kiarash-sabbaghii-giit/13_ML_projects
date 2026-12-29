from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .ml.loader import predict, models_info, FEATURE_NAMES, CATEGORICAL_OPTIONS
from .models import SocialAdsPrediction


@login_required
def index(request):
    history_qs = SocialAdsPrediction.objects.filter(user=request.user)[:10]
    context = {
        'project_name': 'Social Network Ads',
        'project_name_fa': 'پیش‌بینی خرید از تبلیغات',
        'models': models_info(),
        'feature_names': FEATURE_NAMES,
        'categorical_options': CATEGORICAL_OPTIONS,
        'history': history_qs,
        'total_predictions': SocialAdsPrediction.objects.filter(user=request.user).count(),
    }
    return render(request, 'social_ads/index.html', context)


@login_required
@require_POST
def api_predict(request):
    try:
        data = json.loads(request.body)
        raw = {
            'gender': data['gender'],
            'age': data['age'],
            'salary': data['salary'],
        }
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({'error': f'Invalid input: {e}'}, status=400)

    try:
        result = predict(raw)
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'Prediction failed: {e}'}, status=500)

    SocialAdsPrediction.objects.create(
        user=request.user,
        gender=str(raw['gender']),
        age=float(raw['age']),
        salary=float(raw['salary']),
        predicted_label=result['label'],
        probability_purchased=result['probability_purchased'],
    )

    result['history_count'] = SocialAdsPrediction.objects.filter(user=request.user).count()
    return JsonResponse(result)