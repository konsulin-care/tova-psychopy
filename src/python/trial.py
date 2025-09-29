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

def generate_trials():
    trials = ["target"] * N_TARGET + ["non-target"] * N_NONTARGET
    random.shuffle(trials)
    return trials

def run_trials(win, trials, outer_box, inner_box, dot, kb, global_clock):
    results = {
        "correct_responses": 0,
        "omissions": 0,
        "commissions": 0,
        "correct_rejects": 0,
        "false_responses": 0,
        "correct_rts_ms": []
    }

    for trial_type in trials:
        onset = global_clock.getTime()
        deadline = onset + SOA

        # Stimulus
        position_inner_box(inner_box, trial_type)
        outer_box.draw(); inner_box.draw(); win.flip()
        core.wait(STIM_DUR)

        # Fixation
        dot.draw()
        win.callOnFlip(kb.clearEvents)
        win.callOnFlip(kb.clock.reset)
        win.flip()

        responded = False
        key_name, rt_s = None, None

        while global_clock.getTime() < deadline:
            keys = kb.getKeys(keyList=["space", "escape"], waitRelease=False, clear=False)
            if keys and not responded:
                k = keys[0]
                key_name = k.name
                if key_name == "escape":
                    win.close(); core.quit()
                rt_s = k.rt
                responded = True
            core.wait(0.001)

        # Scoring
        if trial_type == "target":
            if responded and key_name == "space":
                results["correct_responses"] += 1
                results["correct_rts_ms"].append(rt_s * 1000.0)
            else:
                results["omissions"] += 1
        else:
            if responded and key_name == "space":
                results["commissions"] += 1
                results["false_responses"] += 1
            else:
                results["correct_rejects"] += 1

    return results
