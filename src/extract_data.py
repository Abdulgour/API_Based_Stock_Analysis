import os
import pandas as pd
import json
from datafetcher import fetch_intraday_data
from dataprocessor import add_technical_indicators, process_data

def ensure_directory(directory):
#Create directory if it doesn't exist
    if not os.path.exists(directory):
        os.makedirs(directory)


def save_json(data, filename):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Saved JSON data to {filename}")

def save_csv(df, filename):
    """Save DataFrame to CSV"""
    df.to_csv(filename)
    print(f"Saved CSV data to {filename}")


def save_excel(df, filename):
    """Save DataFrame to Excel"""
    df.to_excel(filename)
    print(f"Saved Excel data to {filename}")


def main():
    # Create data directory
    ensure_directory('data')
    
    # Fetch raw data
    raw_data = fetch_intraday_data(symbol="IBM")
    
        
    # Save raw JSON
    save_json(raw_data, 'data/raw_ibm_data.json')
    
    # Process data
    processed_data = process_data(raw_data)
    
    # Save processed data in multiple formats
    save_csv(processed_data, 'data/processed_ibm_data.csv')
    save_excel(processed_data, 'data/processed_ibm_data.xlsx')
    
    # Add technical indicators and save
    enhanced_data = add_technical_indicators(processed_data.copy())
    save_csv(enhanced_data, 'data/enhanced_ibm_data.csv')
    save_excel(enhanced_data, 'data/enhanced_ibm_data.xlsx')
    
    print("\nData extraction complete!")
if __name__ == "__main__":
    # Add rate limiting safety
    import time
    start_time = time.time()
    
    main()
    
    # Ensure minimum 12s between API calls
    elapsed = time.time() - start_time
    if elapsed < 12:
        time.sleep(12 - elapsed)