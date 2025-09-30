import numpy as np
import pandas as pd
import os
from datetime import datetime
from dotenv import load_dotenv
import json

load_dotenv()
CSV_DIR = os.getenv("CSV_DIR", "./results/csv")
JSON_DIR = os.getenv("JSON_DIR", "./results/json")

def to_native_type(value):
    """Convert NumPy numeric types to native Python types for JSON serialization."""
    if isinstance(value, (np.float32, np.float64)):
        return float(value)
    elif isinstance(value, (np.integer, np.int32, np.int64)):
        return int(value)
    else:
        return value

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

def save_score_json(email, score_dict):
    """
    Saves score as JSON: {"email": ..., "score": ...}
    Converts all numeric types to native Python types for JSON serialization.
    """
    if not os.path.exists(JSON_DIR):
        os.makedirs(JSON_DIR)
    
    user_name = email.split("@")[0]
    timestamp = datetime.now().strftime("%Y%m%d %H%M%S")
    filename = f"{user_name} - {timestamp}.json"
    filepath = os.path.join(JSON_DIR, filename)

    # Convert all values in score_dict to native Python types
    score_serializable = {k: to_native_type(v) for k, v in score_dict.items()}

    data = {
        "email": email,
        "score": score_serializable
    }

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    return filepath
