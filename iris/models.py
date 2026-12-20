from django.db import models
from django.contrib.auth.models import User


class IrisPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='iris_predictions')
    model_name = models.CharField(max_length=32)
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    predicted_class = models.CharField(max_length=32)
    probabilities = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_class} ({self.model_name})"