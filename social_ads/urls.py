from django.urls import path
from . import views

app_name = 'social_ads'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/predict/', views.api_predict, name='api_predict'),
]