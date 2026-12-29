from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('iris/', include('iris.urls')),
    path('diabetes/', include('diabetes.urls')),
    path('spam/', include('spam.urls')),
    path('sentiment/', include('sentiment.urls')),
    path('cancer/', include('cancer.urls')),
    path('wine/', include('wine.urls')),
    path('heart/', include('heart.urls')),
    path('phone/', include('phone.urls')),
    path('churn/', include('churn.urls')),
    path('social_ads/', include('social_ads.urls')),
]