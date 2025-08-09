# API_Based_Project/main.py
from datafetcher import fetch_intraday_data
from dataprocessor import process_data, add_technical_indicators
from visualization import plot_price_data

# Fetch data
raw_data = fetch_intraday_data(symbol="IBM")

# Process data
processed_data = process_data(raw_data)
enhanced_data = add_technical_indicators(processed_data)

# Visualize
plot_price_data(enhanced_data, title="IBM 5-min Price Data")


# Basic analysis
print("\nLatest 5 entries:")
print(enhanced_data.tail())

print("\nStatistical Summary:")
print(enhanced_data.describe())