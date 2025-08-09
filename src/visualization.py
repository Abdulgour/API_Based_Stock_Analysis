import matplotlib.pyplot as plt

def plot_price_data(df, title):
    plt.figure(figsize=(12, 6))
    plt.plot(df.index, df['close'], label='Close Price')
    plt.plot(df.index, df['SMA'], label='Simple Moving Average')
    plt.plot(df.index, df['EMA'], label='Exponential Moving Average')
    plt.title(title)
    plt.xlabel('Time')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.show()