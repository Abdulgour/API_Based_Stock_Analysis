import pandas as pd

def process_data(json_data):
    # Extract time series
    time_series = json_data.get("Time Series (5min)", {})
    
    # Convert to DataFrame
    df = pd.DataFrame.from_dict(time_series, orient='index')
    

    # Clean data
    df.index = pd.to_datetime(df.index)
    df = df.rename(columns={
        '1. open': 'open',
        '2. high': 'high',
        '3. low': 'low',
        '4. close': 'close',
        '5. volume': 'volume'
    }).astype(float)
    

    return df.sort_index()
## Add this function to handle API errors:
def add_technical_indicators(df, window=20):
    # Add technical indicators with error handling"""
    try:
        df['SMA'] = df['close'].rolling(window).mean()
        df['EMA'] = df['close'].ewm(span=window).mean()
        return df.dropna()
    except Exception as e:
        print(f"Error adding indicators: {e}")
        return df