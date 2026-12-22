from django.db import models
from django.contrib.auth.models import User


class SpamPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='spam_predictions')
    text = models.TextField()
    model_name = models.CharField(max_length=32)
    predicted_label = models.CharField(max_length=16)   # "spam" / "ham"
    probability = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label} ({self.model_name})"