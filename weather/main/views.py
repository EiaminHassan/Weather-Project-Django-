import requests
from django.shortcuts import render
from .models import SearchHistory
from django.conf import settings

def index(request):
    weather = error = None
    recent_searches = SearchHistory.objects.order_by('-searched_at')[:5]

    if request.method == "POST":
        city = request.POST.get('city', '').strip()
        if city:
            try:
                resp = requests.get(
                    f"https://api.openweathermap.org/data/2.5/weather",
                    params={"q": city, "appid": settings.WEATHER_API_KEY, "units": "metric"},
                    timeout=5
                )
                data = resp.json()
                if resp.status_code == 200:
                    weather = {
                        'city': f"{data['name']}, {data['sys']['country']}",
                        'temperature': data['main']['temp'],
                        'humidity': data['main']['humidity'],
                        'pressure': data['main']['pressure'],
                        'description': data['weather'][0]['description'].title(),
                        'icon': data['weather'][0]['icon'],
                    }
                    # Save search
                    SearchHistory.objects.create(
                        city_name=data['name'],
                        temperature=data['main']['temp'],
                        humidity=data['main']['humidity'],
                        pressure=data['main']['pressure'],
                        description=data['weather'][0]['description'].title()
                    )
                    recent_searches = SearchHistory.objects.order_by('-searched_at')[:5]
                else:
                    error = data.get("message", "Could not fetch weather data.")
            except requests.RequestException:
                error = "Network error. Please try again."
        else:
            error = "Please enter a city name."

    return render(request, "index.html", {
        'weather': weather,
        'error': error,
        'recent_searches': recent_searches
    })
