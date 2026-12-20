from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')


def home(request):
    """
    صفحه لندینگ - همان UI که در تصویر فرستادی.
    """
    return render(request, 'core/home.html')