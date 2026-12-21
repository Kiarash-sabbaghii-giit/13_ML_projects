from django.db import models
from django.contrib.auth.models import User


class DiabetesPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='diabetes_predictions')
    pregnancies = models.FloatField()
    glucose = models.FloatField()
    blood_pressure = models.FloatField()
    skin_thickness = models.FloatField()
    insulin = models.FloatField()
    bmi = models.FloatField()
    diabetes_pedigree_function = models.FloatField()
    age = models.FloatField()
    predicted_label = models.CharField(max_length=32)   # "Diabetic" / "Healthy"
    probability = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.predicted_label}"