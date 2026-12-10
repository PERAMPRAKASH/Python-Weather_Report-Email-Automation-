
import os
import requests
import smtplib

from email.message import EmailMessage

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

CITY = "Hyderabad"

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

if not SENDER_EMAIL or not RECEIVER_EMAIL:
    raise ValueError("Email configuration is missing.")


def get_secret(environment_name, local_file):
    """Read credentials from environment variables or local files."""

    value = os.getenv(environment_name)

    if value:
        return value

    if os.path.exists(local_file):
        with open(local_file, "r") as file:
            return file.read().strip()

    raise ValueError(f"Missing credential: {environment_name}")


API_KEY = get_secret("OPENWEATHER_API_KEY", "api_key.txt")
EMAIL_PASSWORD = get_secret("GMAIL_APP_PASSWORD", "gmail_password.txt")


def get_weather():
    params = {
        "appid": API_KEY,
        "q": CITY,
        "units": "metric"
    }

    print("Fetching weather from OpenWeatherMap...", flush=True)

    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()

    print("Weather fetched successfully!", flush=True)

    return response.json()


def send_email(weather_data):

    temperature = weather_data["main"]["temp"]
    description = weather_data["weather"][0]["description"]
    humidity = weather_data["main"]["humidity"]
    wind_speed = weather_data["wind"]["speed"]

    subject = f"Hourly Weather Report - {CITY}"

    body = f"""
Hello Prakash,

Here is your hourly weather report.

City: {weather_data["name"]}
Temperature: {temperature} °C
Weather: {description}
Humidity: {humidity} %
Wind Speed: {wind_speed} m/s

Have a great day!

Automated Weather Application
"""

    message = EmailMessage()
    message["From"] = SENDER_EMAIL
    message["To"] = RECEIVER_EMAIL
    message["Subject"] = subject

    message.set_content(body)

    print("Connecting to Gmail SMTP...", flush=True)

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls()
        server.login(SENDER_EMAIL, EMAIL_PASSWORD)
        server.send_message(message)

    print("Email sent successfully!", flush=True)


def main():

    print("Weather automation started!", flush=True)

    weather_data = get_weather()

    send_email(weather_data)

    print("Execution completed successfully!", flush=True)


if __name__ == "__main__":
    main()
