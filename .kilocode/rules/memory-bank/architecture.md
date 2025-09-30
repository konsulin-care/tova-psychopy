# TOVA Test Implementation - System Architecture

## System Architecture

### Overview
Single-file Python application using PsychoPy framework for precise visual stimulus presentation and response time measurement in attention testing.

### Source Code Structure

The application is now structured into multiple Python files within the `src/python` directory, promoting modularity and maintainability.

```
src/python/
├── data_io.py    - Handles data saving (CSV, JSON) and type conversions.
├── display.py    - Manages PsychoPy window, text display, instructions, and user input (email).
├── scoring.py    - Contains logic for computing performance metrics and the ALERT index.
├── stimuli.py    - Defines and positions visual stimuli for trials.
├── trial.py      - Generates trial sequences and executes individual trials, collecting response data.
└── utils.py      - Provides utility functions, such as displaying final results.
```

### Key Technical Decisions

1. **Modular Architecture**: Application logic is split into distinct files for better organization and separation of concerns.
2. **Monotonic Clock**: Uses `core.MonotonicClock()` for stable timing across different system loads.
3. **Hardware Keyboard**: Implements `keyboard.Keyboard()` for sub-millisecond response time precision.
4. **Frame-Accurate Timing**: Uses `win.callOnFlip()` for precise stimulus-to-response timing.

### Design Patterns

1. **State Machine Pattern**: Linear flow through distinct phases (instructions → ready → test → results).
2. **Configuration-Driven**: Test parameters are defined externally (e.g., in `.env` file) for easy modification.
3. **Event-Driven Input**: Non-blocking keyboard input with precise timing windows.

### Component Relationships

```
User Input (display.py, trial.py)
    ↓
Event Processing (display.py, trial.py)
    ↓
Trial State Management (trial.py)
    ↓
Visual Stimulus (stimuli.py)
    ↓
Window Rendering (display.py, trial.py)
    ↓
Response Recording (trial.py)
    ↓
Scoring Logic (scoring.py)
    ↓
Metrics Calculation (scoring.py)
    ↓
Results Display (utils.py)
    ↓
Data Storage (data_io.py)
```

### Critical Implementation Paths

1. **Timing Control Path (trial.py)**:
   ```
   global_clock.getTime() → onset → deadline → SOA enforcement
   ```

2. **Stimulus Presentation Path (stimuli.py, trial.py)**:
   ```
   position_inner_box() → outer_box.draw() → inner_box.draw() → win.flip() → core.wait(STIM_DUR)
   ```

3. **Response Collection Path (trial.py)**:
   ```
   kb.getKeys() → key_name extraction → rt_s recording → responded flag
   ```

4. **Scoring Path (scoring.py)**:
   ```
   Trial type check → Response validation → Counter increment → RT recording
   ```

### Data Flow Architecture

```
Trial Generation (trial.py) → Stimulus Display (stimuli.py, trial.py) → Response Collection (trial.py) → Scoring (scoring.py) → Metrics (scoring.py) → Results Display (utils.py) → Data Storage (data_io.py)
     ↓                               ↓                                ↓                                ↓                             ↓                                ↓                                ↓
  Random shuffle                 100ms timing                     Hardware kb                      Accuracy calc                 ALERT Index                      Text display                     CSV/JSON output
```

### Performance Considerations

- **Real-time Priority**: Requires `CAP_SYS_NICE` capability on Linux for consistent timing
- **Frame Synchronization**: Uses PsychoPy's frame-accurate flip timing
- **Memory Efficiency**: Minimal object creation, reuse of visual stimuli
- **CPU Optimization**: Short wait cycles (0.001s) for responsive input detection