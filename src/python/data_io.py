import pandas as pd
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
CSV_DIR = os.getenv("CSV_DIR", "./results")

def save_trial_data_csv(trial_data, user_name):
    """
    Saves trial data to CSV with derived columns (0/1).
    Filename: "{user_name} - YYYYMMDD HHMMSS.csv"
    """
    if not os.path.exists(CSV_DIR):
        os.makedirs(CSV_DIR)

    df = pd.DataFrame(trial_data)

    # Derived columns as 0/1
    df['hit'] = ((df['is_target']) & (df['is_click'])).astype(int)
    df['omission'] = ((df['is_target']) & (~df['is_click'])).astype(int)
    df['commission'] = ((~df['is_target']) & (df['is_click'])).astype(int)
    df['correct_reject'] = ((~df['is_target']) & (~df['is_click'])).astype(int)

    # Convert original booleans to 0/1 as well
    df['is_target'] = df['is_target'].astype(int)
    df['is_click'] = df['is_click'].astype(int)

    timestamp = datetime.now().strftime("%Y%m%d %H%M%S")
    filename = f"{user_name} - {timestamp}.csv"
    filepath = os.path.join(CSV_DIR, filename)

    df.to_csv(filepath, index=False)
    return filepath
