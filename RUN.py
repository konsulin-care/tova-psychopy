from src.python.display import create_window, get_user_email, show_instruction, show_ready_screen, wait, init_keyboard
from src.python.stimuli import create_stimuli
from src.python.trial import generate_tova_trials, run_trials
from src.python.scoring import compute_metrics
from src.python.utils import show_results
from src.python.data_io import save_trial_data_csv, save_score_json
from psychopy import core
from dotenv import load_dotenv
import os

load_dotenv()

def main():

    # Get user email via PsychoPy input
    email = get_user_email()
    user_name = email.split("@")[0]  # strip domain for filenames
    win = create_window()

    # Show proprietary instructions
    show_instruction(win)
    show_ready_screen(win)
    wait(float(os.getenv("READY_DELAY", 3.0)))

    # Create stimuli
    outer_box, inner_box, dot = create_stimuli(win)
    kb = init_keyboard()
    global_clock = core.MonotonicClock()

    # Generate trials
    trials = generate_tova_trials()

    # Run trials and collect per-trial data
    trial_data = run_trials(win, trials, outer_box, inner_box, dot, kb, global_clock)

    # Save trial data to CSV
    csv_path = save_trial_data_csv(trial_data, user_name)
    print(f"Trial data saved to: {csv_path}")

    # Compute metrics
    metrics = compute_metrics(trial_data)

    # Save JSON score
    json_path = save_score_json(email, metrics)
    print(f"Score JSON saved to: {json_path}")

    # Prepare results text
    results_text = (
        f"ALERT Index: {metrics['ALERT_index']:.1f}\n"
        f"Mean RT: {metrics['mean_rt']:.1f} ms\n"
        f"Consistency: {metrics['sd_rt']:.1f} ms\n"
        f"Hits: {metrics['hits']}/{int(os.getenv('N_TARGET', 324))}\n"
        f"Correct Rejects: {metrics['correct_rejects']}/{int(os.getenv('N_NONTARGET', 324))}\n"
        f"Omissions: {metrics['omissions']}\n"
        f"Commissions: {metrics['commissions']}"
    )

    # Display results
    show_results(win, results_text)

    win.close()
    core.quit()

if __name__ == "__main__":
    main()
