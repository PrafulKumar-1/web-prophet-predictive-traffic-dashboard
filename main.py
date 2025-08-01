import pandas as pd
import numpy as np
from prophet import Prophet
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_percentage_error

# Generate synthetic website traffic data
np.random.seed(42)
dates = pd.date_range(start='2022-01-01', end='2023-12-31', freq='D')
traffic = 100 + np.sin(np.arange(len(dates)) / 30) * 50 + np.random.normal(0, 10, len(dates))
data = pd.DataFrame({'ds': dates, 'y': traffic})

# Simulate a marketing campaign boost
campaign_start = pd.to_datetime('2023-06-01')
campaign_end = pd.to_datetime('2023-06-30')
data.loc[(data['ds'] >= campaign_start) & (data['ds'] <= campaign_end), 'y'] += 30

# Simulate a social media trend
trend_start = pd.to_datetime('2023-10-01')
trend_end = pd.to_datetime('2023-10-15')
data.loc[(data['ds'] >= trend_start) & (data['ds'] <= trend_end), 'y'] += 40

# Create the Prophet model
model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=True,
    daily_seasonality=False,
    seasonality_mode='additive'
)

# Fit the model to the historical data
model.fit(data)

# Create a dataframe for future dates (next month)
future = model.make_future_dataframe(periods=30)

# Make predictions
forecast = model.predict(future)

# Evaluate the model (MAPE on the historical data)
actual = data['y']
predicted = forecast['yhat'][:len(data)]
mape = mean_absolute_percentage_error(actual, predicted) * 100

print(f"Mean Absolute Percentage Error (MAPE): {mape:.2f}%")

# Plot the forecast
fig = model.plot(forecast)
plt.title('Website Traffic Forecast')
plt.xlabel('Date')
plt.ylabel('Traffic')
plt.show()

# Plot the components
fig_components = model.plot_components(forecast)
plt.show()

# Display the forecast dataframe (last 30 days)
print("\nForecast for the next 30 days:")
print(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(30))