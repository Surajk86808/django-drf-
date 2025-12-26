from django.db import models

class Prediction(models.Model):
    symbol = models.CharField(max_length=10)
    predicted_price = models.FloatField()
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.symbol} - {self.predicted_price}"
