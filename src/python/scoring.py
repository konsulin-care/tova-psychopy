import numpy as np
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()
ALERT_WEIGHT_TARGET = float(os.getenv("ALERT_WEIGHT_TARGET", 0.4))
ALERT_WEIGHT_NONTARGET = float(os.getenv("ALERT_WEIGHT_NONTARGET", 0.3))
ALERT_WEIGHT_SPEED = float(os.getenv("ALERT_WEIGHT_SPEED", 0.2))
ALERT_WEIGHT_CONSISTENCY = float(os.getenv("ALERT_WEIGHT_CONSISTENCY", 0.1))

def clamp(x):
    return max(0.0, min(1.0, x))

def compute_metrics(trial_data):
    """
    Computes ALERT index and basic metrics from per-trial data.
    Uses derived columns if available to reduce redundant calculations.
    """
    df = pd.DataFrame(trial_data)

    # Convert numeric 0/1 back to boolean
    for col in ['is_target', 'is_click', 'hit', 'omission', 'commission', 'correct_reject']:
        if col in df.columns:
            df[col] = df[col].astype(bool)

    # Ensure derived columns exist
    if 'hit' not in df:
        df['hit'] = df['is_target'] & df['is_click']
    if 'omission' not in df:
        df['omission'] = df['is_target'] & (~df['is_click'])
    if 'commission' not in df:
        df['commission'] = (~df['is_target']) & (df['is_click'])
    if 'correct_reject' not in df:
        df['correct_reject'] = (~df['is_target']) & (~df['is_click'])

    correct_rts = df.loc[df['hit'], 'reaction_time_ms'].dropna().values

    mean_rt = np.mean(correct_rts) if len(correct_rts) else float("nan")
    sd_rt = np.std(correct_rts, ddof=1) if len(correct_rts) > 1 else float("nan")

    total_target = df['is_target'].sum()
    total_nontarget = (~df['is_target']).sum()

    acc_target = df['hit'].sum() / total_target if total_target else 0.0
    acc_nontarget = df['correct_reject'].sum() / total_nontarget if total_nontarget else 0.0

    speed_score = clamp((600.0 - mean_rt) / (600.0 - 250.0)) if not np.isnan(mean_rt) else 0.0
    consistency_score = clamp((200.0 - sd_rt) / (200.0 - 50.0)) if not np.isnan(sd_rt) else 0.0

    ALERT_index = 100.0 * (
        ALERT_WEIGHT_TARGET * acc_target +
        ALERT_WEIGHT_NONTARGET * acc_nontarget +
        ALERT_WEIGHT_SPEED * speed_score +
        ALERT_WEIGHT_CONSISTENCY * consistency_score
    )

    return {
        "ALERT_index": ALERT_index,
        "mean_rt": mean_rt,
        "sd_rt": sd_rt,
        "hits": df['hit'].sum(),
        "correct_rejects": df['correct_reject'].sum(),
        "omissions": df['omission'].sum(),
        "commissions": df['commission'].sum()
    }
