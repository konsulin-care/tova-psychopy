from psychopy import visual, event, core
from psychopy.hardware import keyboard
from dotenv import load_dotenv
import os

load_dotenv()

FONT_H = float(os.getenv("FONT_H", 0.03))
WINDOW_SIZE = [int(os.getenv("WINDOW_WIDTH", 1024)), int(os.getenv("WINDOW_HEIGHT", 768))]
FULLSCR = os.getenv("FULLSCR", "True") == "True"
INSTRUCTION_TEXT = os.getenv("INSTRUCTION_TEXT", "Instruction not set.")

def create_window():
    return visual.Window(size=WINDOW_SIZE, color="black", units="height", fullscr=FULLSCR)

def show_text(win, text, wait_for_space=True):
    stim = visual.TextStim(win, text=text, color="white", height=FONT_H, wrapWidth=1.4)
    stim.draw(); win.flip()
    if wait_for_space:
        while True:
            keys = event.getKeys()
            if "escape" in keys:
                win.close(); core.quit()
            if "space" in keys:
                break

def show_instruction(win):
    """Show the proprietary experiment instructions."""
    show_text(win, INSTRUCTION_TEXT, wait_for_space=True)

def show_ready_screen(win):
    stim = visual.TextStim(win, text="Siap siap!", color="white", height=FONT_H)
    stim.draw(); win.flip()

def wait(duration):
    core.wait(duration)

def init_keyboard():
    return keyboard.Keyboard()

def get_user_name(win):
    """
    Collects user name via PsychoPy window input.
    Returns string; defaults to 'Anonymous' if empty.
    """
    user_name = ""
    prompt = visual.TextStim(win, text="Please enter your name:\n\n(Press ENTER to confirm)", color="white", height=FONT_H, wrapWidth=1.4)
    input_text = visual.TextStim(win, text=user_name, color="white", height=FONT_H, pos=(0, -0.1), wrapWidth=1.4)
    
    while True:
        prompt.draw()
        input_text.setText(user_name)
        input_text.draw()
        win.flip()
        
        keys = event.getKeys()
        for k in keys:
            if k == "escape":
                win.close(); core.quit()
            elif k == "return":
                return user_name if user_name.strip() else "Anonymous"
            elif k == "backspace":
                user_name = user_name[:-1]
            elif len(k) == 1:
                user_name += k
        core.wait(0.01)
