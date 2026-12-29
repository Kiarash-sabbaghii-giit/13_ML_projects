from django.db import models
from django.contrib.auth.models import User


class SocialAdsPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_ads_predictions')
    gender = models.CharField(max_length=16)
    age = models.FloatField()
    salary = models.FloatField()
    predicted_label = models.CharField(max_length=32)   # purchased / not_purchased
    probability_purchased = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"