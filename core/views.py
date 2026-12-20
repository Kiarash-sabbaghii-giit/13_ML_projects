from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.apps import apps


def home(request):
    """صفحه‌ی اصلی — هم برای مهمان، هم برای کاربر لاگین‌شده."""
    return render(request, 'core/home.html')


@login_required
def dashboard(request):
    total_predictions = 0
    try:
        IrisPrediction = apps.get_model('iris', 'IrisPrediction')
        total_predictions = IrisPrediction.objects.filter(user=request.user).count()
    except Exception:
        pass

    return render(request, 'core/dashboard.html', {
        'total_predictions': total_predictions,
        'projects_count': 1,
    })