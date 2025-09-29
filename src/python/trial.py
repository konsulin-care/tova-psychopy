import random
from psychopy import core
from .stimuli import position_inner_box
from dotenv import load_dotenv
import os

load_dotenv()
SOA = float(os.getenv("SOA", 2.0))
STIM_DUR = float(os.getenv("STIM_DUR", 0.1))
N_TARGET = int(os.getenv("N_TARGET", 324))
N_NONTARGET = int(os.getenv("N_NONTARGET", 324))

def generate_tova_trials():
    """
    Generate trials following T.O.V.A. convention:
    - First half: target-infrequent (ratio 1:3.5)
    - Second half: target-frequent (ratio 3.5:1)
    Returns a shuffled list of trial types.
    """
    half_trials = (N_TARGET + N_NONTARGET) // 2

    # First half: target-infrequent
    n_target_first = int(half_trials / 4.5)          # 1 / (1+3.5) = ~0.222 fraction
    n_nontarget_first = half_trials - n_target_first
    first_half = ["target"] * n_target_first + ["non-target"] * n_nontarget_first
    random.shuffle(first_half)

    # Second half: target-frequent
    n_nontarget_second = int(half_trials / 4.5)      # 1 / (1+3.5) = ~0.222 fraction
    n_target_second = half_trials - n_nontarget_second
    second_half = ["target"] * n_target_second + ["non-target"] * n_nontarget_second
    random.shuffle(second_half)

    return first_half + second_half

def run_trials(win, trials, outer_box, inner_box, dot, kb, global_clock):
    """
    Run trials and collect per-trial data:
    Each entry is a dictionary with keys:
      - trial: trial index
      - is_target: True/False
      - is_click: True/False
      - reaction_time_ms: float or None
    """
    trial_data = []

    for idx, trial_type in enumerate(trials):
        onset = global_clock.getTime()
        deadline = onset + SOA

        # Stimulus display
        position_inner_box(inner_box, trial_type)
        outer_box.draw(); inner_box.draw(); win.flip()
        core.wait(STIM_DUR)

        # Fixation and keyboard reset
        dot.draw()
        win.callOnFlip(kb.clearEvents)
        win.callOnFlip(kb.clock.reset)
        win.flip()

        responded = False
        is_click = False
        rt_ms = None

        while global_clock.getTime() < deadline:
            keys = kb.getKeys(keyList=["space", "escape"], waitRelease=False, clear=False)
            if keys and not responded:
                k = keys[0]
                if k.name == "escape":
                    win.close(); core.quit()
                rt_ms = k.rt * 1000.0
                is_click = (k.name == "space")
                responded = True
            core.wait(0.001)

        trial_data.append({
            "trial": idx + 1,
            "is_target": trial_type == "target",
            "is_click": is_click,
            "reaction_time_ms": rt_ms
        })

    return trial_data
