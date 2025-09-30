from psychopy import visual, event, core, gui
from psychopy.hardware import keyboard
from dotenv import load_dotenv
import re
import os
import string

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

def get_user_email():
    email_regex = r"[^@]+@[^@]+\.[^@]+"
    while True:
        dlg = gui.Dlg(title="Enter your email")
        dlg.addField("Email:")
        ok_data = dlg.show()
        if dlg.OK:
            email = ok_data[0].strip()
            if re.match(email_regex, email):
                return email
        else:
            core.quit()  # User cancelled
