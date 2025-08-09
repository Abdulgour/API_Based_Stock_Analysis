import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('ALPHAVANTAGE_API_KEY')

def fetch_intraday_data(symbol="IBM", interval="5min"):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval={interval}&apikey={API_KEY}"
    response = requests.get(url)
    return response.json()

# Example usage
if __name__ == "__main__":
    data = fetch_intraday_data()
    print(list(data.keys()))  # Check available data sections