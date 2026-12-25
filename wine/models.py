from django.db import models
from django.contrib.auth.models import User


class WinePrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wine_predictions')
    alcohol = models.FloatField()
    malic_acid = models.FloatField()
    ash = models.FloatField()
    alcalinity_of_ash = models.FloatField()
    magnesium = models.FloatField()
    total_phenols = models.FloatField()
    flavanoids = models.FloatField()
    nonflavanoid_phenols = models.FloatField()
    proanthocyanins = models.FloatField()
    color_intensity = models.FloatField()
    hue = models.FloatField()
    od280_od315 = models.FloatField()
    proline = models.FloatField()
    predicted_label = models.CharField(max_length=64)
    predicted_class_index = models.IntegerField()
    probability = models.FloatField(null=True, blank=True)   # احتمال کلاس پیش‌بینی‌شده
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"