from psychopy import visual
from dotenv import load_dotenv
import os

load_dotenv()
INNER_OFFSET = float(os.getenv("INNER_OFFSET", 0.10))

def create_stimuli(win):
    outer_box = visual.Rect(win, width=0.5, height=0.5, fillColor="white", lineColor="white", pos=(0, 0))
    inner_box = visual.Rect(win, width=0.1, height=0.1, fillColor="black", lineColor="black")
    dot = visual.Circle(win, radius=0.01, fillColor="white", lineColor="white", pos=(0, 0))
    return outer_box, inner_box, dot

def position_inner_box(inner_box, trial_type):
    inner_box.pos = (0, INNER_OFFSET if trial_type == "target" else -INNER_OFFSET)
