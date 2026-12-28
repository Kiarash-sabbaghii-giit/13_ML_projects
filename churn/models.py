from django.db import models
from django.contrib.auth.models import User


class ChurnPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='churn_predictions')
    credit_score = models.FloatField()
    geography = models.CharField(max_length=16)
    gender = models.CharField(max_length=16)
    age = models.FloatField()
    tenure = models.FloatField()
    balance = models.FloatField()
    num_of_products = models.FloatField()
    has_cr_card = models.FloatField()
    is_active_member = models.FloatField()
    estimated_salary = models.FloatField()
    predicted_label = models.CharField(max_length=16)   # churned / stayed
    probability_churned = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"