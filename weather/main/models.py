from django.db import models

# Create your models here.
class SearchHistory(models.Model):
    city_name = models.CharField(max_length=100)
    temperature = models.FloatField(null=True, blank=True)
    humidity = models.IntegerField(null=True, blank=True)
    pressure = models.IntegerField(null=True, blank=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Show city, temperature in °C/°F, humidity, pressure and time.
        temp_c = None if self.temperature is None else round(self.temperature, 1)
        temp_f = None if self.temperature is None else round(self.temperature * 9 / 5 + 32, 1)
        temp_str = "N/A"
        if temp_c is not None:
            temp_str = f"{temp_c}°C / {temp_f}°F"
        humidity = f"{self.humidity}%" if self.humidity is not None else "N/A"
        pressure = f"{self.pressure} hPa" if self.pressure is not None else "N/A"
        time_str = self.searched_at.strftime('%Y-%m-%d %H:%M') if self.searched_at else "N/A"
        return f"{self.city_name} - {temp_str}, Humidity: {humidity}, Pressure: {pressure}, {time_str}"

    @property
    def temperature_celsius(self):
        """Returns stored temperature in Celsius (rounded to 1 decimal) or None."""
        return None if self.temperature is None else round(self.temperature, 1)

    @property
    def temperature_fahrenheit(self):
        """Returns temperature converted to Fahrenheit (rounded to 1 decimal) or None."""
        if self.temperature is None:
            return None
        return round(self.temperature * 9 / 5 + 32, 1)