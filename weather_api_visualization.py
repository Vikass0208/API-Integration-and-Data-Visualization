import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Valid API key
API_KEY = '27dd164a811fff51341d09182c57e74c'
CITY = 'Ahmedabad'
URL = f'https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric'

# Fetch Data
response = requests.get(URL)
data = response.json()

# Check if data is valid
if response.status_code == 200 and 'list' in data:
    forecast_list = data['list']
    weather_data = {
        'DateTime': [],
        'Temperature (°C)': [],
        'Humidity (%)': [],
        'Wind Speed (m/s)': []
    }

    for entry in forecast_list:
        weather_data['DateTime'].append(entry['dt_txt'])
        weather_data['Temperature (°C)'].append(entry['main']['temp'])
        weather_data['Humidity (%)'].append(entry['main']['humidity'])
        weather_data['Wind Speed (m/s)'].append(entry['wind']['speed'])

    # Convert to DataFrame
    df = pd.DataFrame(weather_data)
    df['DateTime'] = pd.to_datetime(df['DateTime'])

    # Plot temperature trends
    plt.figure(figsize=(12,6))
    sns.lineplot(x='DateTime', y='Temperature (°C)', data=df, marker='o')
    plt.title(f'Temperature Forecast for {CITY}')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Plot humidity trends
    plt.figure(figsize=(12,6))
    sns.lineplot(x='DateTime', y='Humidity (%)', data=df, color='orange', marker='o')
    plt.title(f'Humidity Forecast for {CITY}')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

else:
    print("Error fetching forecast data:", data)
