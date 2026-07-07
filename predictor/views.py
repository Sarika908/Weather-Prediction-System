from django.shortcuts import render
from .forms import WeatherForm
from .models import PredictionHistory
from .ml.predict import predict_weather


def home(request):
    prediction = None

    if request.method == "POST":
        form = WeatherForm(request.POST)

        if form.is_valid():
            temperature = form.cleaned_data["temperature"]
            humidity = form.cleaned_data["humidity"]
            windspeed = form.cleaned_data["windspeed"]
            pressure = form.cleaned_data["pressure"]
            cloudcover = form.cleaned_data["cloudcover"]
            visibility = form.cleaned_data["visibility"]
            rainfall = form.cleaned_data["rainfall"]

            prediction = predict_weather(
                temperature,
                humidity,
                windspeed,
                pressure,
                cloudcover,
                visibility,
                rainfall
            )

            PredictionHistory.objects.create(
                temperature=temperature,
                humidity=humidity,
                windspeed=windspeed,
                pressure=pressure,
                cloudcover=cloudcover,
                visibility=visibility,
                rainfall=rainfall,
                prediction=prediction
            )

    else:
        form = WeatherForm()

    return render(
        request,
        "predictor/home.html",
        {
            "form": form,
            "prediction": prediction
        }
    )

def history(request):
    predictions = PredictionHistory.objects.all().order_by("-created_at")

    return render(
        request,
        "predictor/history.html",
        {
            "predictions": predictions
        }
    )