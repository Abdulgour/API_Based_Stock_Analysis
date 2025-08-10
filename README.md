# API Based Stock Market Data Analysis Project

## Overview
This project fetches, processes, and visualizes intraday stock market data for IBM using the Alpha Vantage API. It demonstrates a complete workflow for financial data analysis, from API data acquisition to visualization and export.

![Stock Price Visualization](figure1.png)

## Key Features
- **API Integration**: Fetches real-time stock data from Alpha Vantage
- **Data Processing**: Cleans and transforms raw JSON into structured data
- **Technical Analysis**: Calculates Simple Moving Average (SMA) and Exponential Moving Average (EMA)
- **Data Export**: Saves data in multiple formats (JSON, CSV, Excel)
- **Visualization**: Generates professional financial charts
- **Rate Limiting**: Respects API usage limits

## Project Structure

stock-data-project/
├── src/
│   ├── data_fetcher.py       # Fetches data from Alpha Vantage API
│   ├── dataprocessor.py      # Processes data and adds technical indicators
│   ├── visualization.py      # Creates price charts
│   ├── extract_data.py       # Saves data to files
│   └── main.py               # Main workflow orchestration
├── data/                     # Output data (not committed to Git)
│   ├── raw_ibm_data.json
│   ├── processed_ibm_data.csv
│   ├── processed_ibm_data.xlsx
│   ├── enhanced_ibm_data.csv
│   └── enhanced_ibm_data.xlsx
├── .gitignore                # Specifies files to ignore in version control
├── requirements.txt          # Python dependencies
└── README.md                 # This file

## Technical Components

### 1. Data Acquisition (`data_fetcher.py`)
- Connects to Alpha Vantage API using your API key
- Fetches intraday stock data (5-minute intervals by default)
- Handles API responses and error checking
- Uses environment variables for secure API key storage

### 2. Data Processing (`dataprocessor.py`)
- Converts raw JSON to structured Pandas DataFrame
- Cleans and normalizes data:
  - Converts string values to floats
  - Renames columns to more readable formats
  - Converts timestamps to datetime objects
- Calculates technical indicators:
  - Simple Moving Average (SMA)
  - Exponential Moving Average (EMA)

### 3. Data Export (`extract_data.py`)
- Creates data directory if it doesn't exist
- Saves data in multiple formats:
  - Raw JSON (preserves original API response)
  - Processed CSV (clean data without indicators)
  - Enhanced CSV/Excel (data with technical indicators)
- Implements rate limiting to comply with API restrictions

### 4. Visualization (`visualization.py`)
- Generates professional financial charts using Matplotlib
- Plots:
  - Closing price
  - Simple Moving Average (SMA)
  - Exponential Moving Average (EMA)
- Customizable titles and labels
- Saves output as PNG image

### 5. Main Workflow (`main.py`)
- Orchestrates the entire data pipeline:
  1. Fetch data from API
  2. Process and clean data
  3. Add technical indicators
  4. Visualize results
  5. Perform basic analysis
- Displays statistical summary and latest entries

## Getting Started

### Prerequisites
- Python 3.8+
- [Alpha Vantage API Key](https://www.alphavantage.co/support/#api-key) (free tier)

### Installation
1. Clone the repository:
```bash
git clone https://github.com/your-username/stock-data-project.git
cd stock-data-project


2. Create and activate virtual environment:
```bash
python -m venv venv
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file with your API key:
```env
ALPHAVANTAGE_API_KEY=your_api_key_here
```

### Usage
**Run data extraction:**
```bash
python src/extract_data.py
```
- Fetches data from API
- Saves raw and processed data to `data/` directory
- Respects API rate limits (5 requests/minute)

**Run main analysis:**
```bash
python src/main.py
```
- Executes full workflow: fetch → process → visualize → analyze
- Generates price chart (`price_chart.png`)
- Prints statistical summary to console

## Output Examples

### Console Output
```
Latest 5 entries:
                       open    high     low   close volume       SMA       EMA
timestamp                                                                     
2025-08-08 19:55:00  138.50  138.78  138.45  138.60   4321  138.5750  138.5875
2025-08-08 19:50:00  138.45  138.62  138.40  138.55   3876  138.5250  138.5437
...

Statistical Summary:
             open        high         low       close        volume          SMA          EMA
count  100.000000  100.000000  100.000000  100.000000    100.000000   100.000000   100.000000
mean   137.920000  138.120000  137.750000  137.935000   4230.000000   137.935000   137.935000
...
```

### Data Files
1. **Raw JSON**: `data/raw_ibm_data.json` (original API response)
2. **Processed CSV**: `data/processed_ibm_data.csv` (clean data without indicators)
3. **Enhanced Excel**: `data/enhanced_ibm_data.xlsx` (data with technical indicators)

### Visualization
![Stock Price with SMA and EMA](price_chart.png)

## Important Notes
- **API Rate Limits**: Free tier allows 5 requests/minute and 500 requests/day
- **Data Freshness**: Intraday data is typically delayed by 5-15 minutes
- **Market Hours**: Data only available during exchange hours (9:30 AM - 4:00 PM EST)
- **Data Retention**: The `data/` directory is not version-controlled (add your own data)

## Customization Options
1. Change stock symbol (edit `symbol` parameter in function calls)
2. Modify time interval (valid options: 1min, 5min, 15min, 30min, 60min)
3. Adjust technical indicator window size (default: 20 periods)
4. Customize visualization parameters in `visualization.py`

## Future Enhancements
1. Support for multiple stocks
2. Additional technical indicators (RSI, MACD, Bollinger Bands)
3. Real-time data streaming
4. Automated email/SMS alerts
5. Integration with trading platforms
6. Backtesting framework for trading strategies

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Connect
📧 Email: padhanabdul@gmail.com
💼 LinkedIn: [Mohd Abdullah](https://www.linkedin.com/in/mohd-abdullah-783073244/)  
📂 GitHub: [Mohd Abdullah's GitHub](https://github.com/Abdulgour)  
🏆 HackerRank: [Mohd Abdullah's HackerRank](https://www.hackerrank.com/profile/padhanabdul)  
💡 LeetCode: [Mohd Abdullah's LeetCode](https://leetcode.com/u/abdulgour/)