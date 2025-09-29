from psychopy import visual, event
from dotenv import load_dotenv
import os

load_dotenv()
FONT_H = float(os.getenv("FONT_H", 0.03))

def show_results(win, results_text):
    stim = visual.TextStim(win, text=results_text, color="white", height=FONT_H, wrapWidth=1.4)
    stim.draw(); win.flip()
    while True:
        if "escape" in event.getKeys():
            break
