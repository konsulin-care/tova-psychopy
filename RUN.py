from src.python.display import create_window, show_instruction, show_ready_screen, wait, init_keyboard
from src.python.stimuli import create_stimuli
from src.python.trial import generate_trials, run_trials
from src.python.scoring import compute_metrics
from src.python.utils import show_results
from psychopy import core
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    win = create_window()
    show_instruction(win)  # show proprietary instructions
    show_ready_screen(win)
    wait(float(os.getenv("READY_DELAY", 3.0)))

    outer_box, inner_box, dot = create_stimuli(win)
    kb = init_keyboard()
    global_clock = core.MonotonicClock()
    trials = generate_trials()
    results = run_trials(win, trials, outer_box, inner_box, dot, kb, global_clock)

    ALERT_index, mean_rt, sd_rt = compute_metrics(results, int(os.getenv("N_TARGET", 324)), int(os.getenv("N_NONTARGET", 324)))

    results_text = (
        f"ALERT Index: {ALERT_index:.1f}\n"
        f"Hit RT: {mean_rt:.1f} ms\n"
        f"Consistency: {sd_rt:.1f} ms\n"
        f"Hit: {results['correct_responses']}/{os.getenv('N_TARGET')}\n"
        f"Correct Rejects: {results['correct_rejects']}/{os.getenv('N_NONTARGET')}\n"
        f"Omissions: {results['omissions']}\n"
        f"Commissions: {results['commissions']}"
    )

    show_results(win, results_text)
    win.close(); core.quit()

if __name__ == "__main__":
    main()
