from django.urls import path
from . import views

app_name = 'iris'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/predict/', views.api_predict, name='api_predict'),
    path('api/history/', views.api_history, name='api_history'),
]