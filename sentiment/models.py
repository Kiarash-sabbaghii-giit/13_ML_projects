from django.db import models
from django.contrib.auth.models import User


class SentimentPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sentiment_predictions')
    text = models.TextField()
    predicted_label = models.CharField(max_length=16)   # "happy" / "sad"
    probability = models.FloatField(null=True, blank=True)   # احتمال sad
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"