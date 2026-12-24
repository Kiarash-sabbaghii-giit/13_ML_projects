from django.db import models
from django.contrib.auth.models import User


class CancerPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cancer_predictions')
    mean_radius = models.FloatField()
    mean_texture = models.FloatField()
    mean_perimeter = models.FloatField()
    mean_area = models.FloatField()
    mean_smoothness = models.FloatField()
    mean_compactness = models.FloatField()
    mean_concavity = models.FloatField()
    mean_concave_points = models.FloatField()
    mean_symmetry = models.FloatField()
    mean_fractal_dimension = models.FloatField()
    predicted_label = models.CharField(max_length=16)   # malignant / benign
    probability_malignant = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"