from django.urls import path
from . import views

app_name = 'spam'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/predict/', views.api_predict, name='api_predict'),
]