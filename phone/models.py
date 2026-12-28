from django.db import models
from django.contrib.auth.models import User


class PhonePrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='phone_predictions')
    sale = models.FloatField()
    weight = models.FloatField()
    resolution = models.FloatField()
    ppi = models.FloatField()
    cpu_core = models.FloatField()
    cpu_freq = models.FloatField()
    internal_mem = models.FloatField()
    ram = models.FloatField()
    rear_cam = models.FloatField()
    front_cam = models.FloatField()
    battery = models.FloatField()
    thickness = models.FloatField()
    predicted_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_price}"