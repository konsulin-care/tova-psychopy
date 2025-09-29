import numpy as np
from dotenv import load_dotenv
import os

load_dotenv()
ALERT_WEIGHT_TARGET = float(os.getenv("ALERT_WEIGHT_TARGET", 0.4))
ALERT_WEIGHT_NONTARGET = float(os.getenv("ALERT_WEIGHT_NONTARGET", 0.3))
ALERT_WEIGHT_SPEED = float(os.getenv("ALERT_WEIGHT_SPEED", 0.2))
ALERT_WEIGHT_CONSISTENCY = float(os.getenv("ALERT_WEIGHT_CONSISTENCY", 0.1))

def clamp(x):
    return max(0.0, min(1.0, x))

def compute_metrics(results, total_target, total_nontarget):
    correct_rts = results["correct_rts_ms"]
    mean_rt = np.mean(correct_rts) if correct_rts else float("nan")
    sd_rt = np.std(correct_rts, ddof=1) if len(correct_rts) > 1 else float("nan")

    acc_target = results["correct_responses"] / total_target if total_target else 0.0
    acc_nontarget = results["correct_rejects"] / total_nontarget if total_nontarget else 0.0

    speed_score = clamp((600.0 - mean_rt) / (600.0 - 250.0)) if not np.isnan(mean_rt) else 0.0
    consistency_score = clamp((200.0 - sd_rt) / (200.0 - 50.0)) if not np.isnan(sd_rt) else 0.0

    ALERT_index = 100.0 * (
        ALERT_WEIGHT_TARGET * acc_target +
        ALERT_WEIGHT_NONTARGET * acc_nontarget +
        ALERT_WEIGHT_SPEED * speed_score +
        ALERT_WEIGHT_CONSISTENCY * consistency_score
    )
    return ALERT_index, mean_rt, sd_rt
