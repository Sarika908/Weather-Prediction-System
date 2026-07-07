from django.db import models

class PredictionHistory(models.Model):
    temperature = models.FloatField()
    humidity = models.FloatField()
    windspeed = models.FloatField()
    pressure = models.FloatField()
    cloudcover = models.FloatField()
    visibility = models.FloatField()
    rainfall = models.FloatField()

    prediction = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.prediction