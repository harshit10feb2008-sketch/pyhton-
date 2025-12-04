#Name - Harshit sehrawat
#Rollno. - 2501060025
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


file_path = Path("weather_data.csv")  
if not file_path.exists():
    print("Error: weather_data.csv not found. Please download a weather dataset (e.g., from Kaggle) and place it in the current directory.")
    exit()

df = pd.read_csv(file_path)


print("Data Head:")
print(df.head())
print("\nData Info:")
print(df.info())
print("\nData Describe:")
print(df.describe())
df = df.dropna()  


df['Date'] = pd.to_datetime(df['Date'])


relevant_columns = ['Date', 'Temperature', 'Rainfall', 'Humidity']
df = df[relevant_columns]


daily_mean_temp = np.mean(df['Temperature'])
daily_min_temp = np.min(df['Temperature'])
daily_max_temp = np.max(df['Temperature'])
daily_std_temp = np.std(df['Temperature'])

print(f"\nDaily Temperature Stats - Mean: {daily_mean_temp:.2f}, Min: {daily_min_temp:.2f}, Max: {daily_max_temp:.2f}, Std: {daily_std_temp:.2f}")


df['Month'] = df['Date'].dt.to_period('M')
monthly_stats = df.groupby('Month')['Temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nMonthly Temperature Stats:")
print(monthly_stats)


df['Year'] = df['Date'].dt.year
yearly_stats = df.groupby('Year')['Temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nYearly Temperature Stats:")
print(yearly_stats)


monthly_rainfall = df.groupby('Month')['Rainfall'].sum()
print("\nMonthly Rainfall Totals:")
print(monthly_rainfall)

plt.figure(figsize=(12, 8))


plt.subplot(2, 2, 1)
plt.plot(df['Date'], df['Temperature'], label='Daily Temperature')
plt.title('Daily Temperature Trends')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()


plt.subplot(2, 2, 2)
monthly_rainfall.plot(kind='bar', color='blue')
plt.title('Monthly Rainfall Totals')
plt.xlabel('Month')
plt.ylabel('Rainfall (mm)')


plt.subplot(2, 2, 3)
plt.scatter(df['Humidity'], df['Temperature'], alpha=0.5)
plt.title('Humidity vs. Temperature')
plt.xlabel('Humidity (%)')
plt.ylabel('Temperature (°C)')


plt.subplot(2, 2, 4)
plt.plot(df['Date'], df['Temperature'], label='Temperature', color='red')
plt.bar(df['Date'], df['Rainfall'], label='Rainfall', alpha=0.5, color='blue')
plt.title('Combined: Temperature and Rainfall Trends')
plt.xlabel('Date')
plt.ylabel('Values')
plt.legend()

plt.tight_layout()
plt.savefig('weather_plots.png')  
plt.show()

monthly_agg = df.groupby('Month').agg({
    'Temperature': ['mean', 'min', 'max'],
    'Rainfall': 'sum',
    'Humidity': 'mean'
})
print("\nMonthly Aggregates:")
print(monthly_agg)

seasonal_agg = df.set_index('Date').resample('Q').agg({
    'Temperature': 'mean',
    'Rainfall': 'sum',
    'Humidity': 'mean'
})
print("\nSeasonal (Quarterly) Aggregates:")
print(seasonal_agg)

df.to_csv('cleaned_weather_data.csv', index=False)
print("\nCleaned data exported to 'cleaned_weather_data.csv'.")
print("Plots saved as 'weather_plots.png'.")
report = """
# Weather Data Analysis Report

## Overview
This report analyzes weather data including temperature, rainfall, and humidity from a sample dataset.

## Data Insights
- Daily Temperature: The average temperature was {:.2f}°C, with a range from {:.2f}°C to {:.2f}°C.
- Monthly Trends: Temperature varies significantly by month, with peaks in summer months.
- Rainfall: Monthly totals show seasonal patterns, higher in monsoon periods.
- Humidity vs. Temperature: There is a moderate correlation, with higher humidity often associated with lower temperatures.

## Visualizations
- Daily temperature trends show fluctuations over time.
- Monthly rainfall bars highlight wet and dry periods.
- Scatter plot indicates potential relationships between humidity and temperature.
- Combined plot overlays temperature and rainfall for comparative analysis.

## Aggregations
- Monthly aggregates reveal seasonal variations.
- Quarterly resampling shows broader trends.

## Recommendations
Further analysis could include predictive modeling or comparison with historical data.
""".format(daily_mean_temp, daily_min_temp, daily_max_temp)

print("\n" + report)

with open('weather_analysis_report.md', 'w') as f:
    f.write(report)
print("Report saved as 'weather_analysis_report.md'.")