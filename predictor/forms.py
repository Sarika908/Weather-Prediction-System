from django import forms

class WeatherForm(forms.Form):
    temperature = forms.FloatField(label="Temperature (°C)")
    humidity = forms.FloatField(label="Humidity (%)")
    windspeed = forms.FloatField(label="Wind Speed (km/h)")
    pressure = forms.FloatField(label="Pressure (hPa)")
    cloudcover = forms.FloatField(label="Cloud Cover (%)")
    visibility = forms.FloatField(label="Visibility (km)")
    rainfall = forms.FloatField(label="Rainfall (mm)")