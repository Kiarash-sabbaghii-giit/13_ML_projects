from django.db import models
from django.contrib.auth.models import User


class HeartPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='heart_predictions')
    age = models.FloatField()
    sex = models.FloatField()
    resting_bp = models.FloatField()
    cholesterol = models.FloatField()
    fasting_bs = models.FloatField()
    max_hr = models.FloatField()
    exercise_angina = models.FloatField()
    oldpeak = models.FloatField()
    resting_ecg_lvh = models.FloatField()
    resting_ecg_normal = models.FloatField()
    resting_ecg_st = models.FloatField()
    chest_pain_asy = models.FloatField()
    chest_pain_ata = models.FloatField()
    chest_pain_nap = models.FloatField()
    chest_pain_ta = models.FloatField()
    st_slope_down = models.FloatField()
    st_slope_flat = models.FloatField()
    st_slope_up = models.FloatField()
    model_name = models.CharField(max_length=16)
    predicted_label = models.CharField(max_length=16)   # disease / healthy
    probability_disease = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label} ({self.model_name})"