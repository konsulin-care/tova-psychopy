# TOVA Test Implementation - System Architecture

## System Architecture

### Overview
Single-file Python application using PsychoPy framework for precise visual stimulus presentation and response time measurement in attention testing.

### Source Code Structure

```
attova.py (177 lines) - Main implementation file
├── Parameter definitions (lines 6-14)
├── Window initialization (lines 16-17)
├── Instructions display (lines 19-45)
├── Ready screen (lines 49-52)
├── Stimuli definitions (lines 54-57)
├── Trial sequence generation (lines 59-63)
├── Counters initialization (lines 66-72)
├── Main trial loop (lines 74-118)
├── Metrics calculation (lines 120-149)
└── Results display (lines 151-177)
```

### Key Technical Decisions

1. **Single File Architecture**: Complete implementation in one Python file for simplicity and ease of deployment
2. **Monotonic Clock**: Uses `core.MonotonicClock()` for stable timing across different system loads
3. **Hardware Keyboard**: Implements `keyboard.Keyboard()` for sub-millisecond response time precision
4. **Frame-Accurate Timing**: Uses `win.callOnFlip()` for precise stimulus-to-response timing

### Design Patterns

1. **State Machine Pattern**: Linear flow through distinct phases (instructions → ready → test → results)
2. **Configuration-Driven**: All test parameters defined at top of file for easy modification
3. **Event-Driven Input**: Non-blocking keyboard input with precise timing windows

### Component Relationships

```
User Input (keyboard.Keyboard)
    ↓
Event Processing (getKeys)
    ↓
Trial State Management (onset/deadline)
    ↓
Visual Stimulus (Rect/Circle objects)
    ↓
Window Rendering (win.flip)
    ↓
Response Recording (rt_s, responded)
    ↓
Scoring Logic (omissions/commissions/correct)
    ↓
Metrics Calculation (ALERT Index)
    ↓
Results Display (TextStim)
```

### Critical Implementation Paths

1. **Timing Control Path**:
   ```
   global_clock.getTime() → onset → deadline → SOA enforcement
   ```

2. **Stimulus Presentation Path**:
   ```
   inner_box.pos → outer_box.draw() → inner_box.draw() → win.flip() → core.wait(STIM_DUR)
   ```

3. **Response Collection Path**:
   ```
   kb.getKeys() → key_name extraction → rt_s recording → responded flag
   ```

4. **Scoring Path**:
   ```
   Trial type check → Response validation → Counter increment → RT recording
   ```

### Data Flow Architecture

```
Trial Generation → Stimulus Display → Response Collection → Scoring → Metrics → Results
     ↓              ↓              ↓              ↓              ↓              ↓
  Random shuffle  100ms timing   Hardware kb   Accuracy calc  ALERT Index  Text display
```

### Performance Considerations

- **Real-time Priority**: Requires `CAP_SYS_NICE` capability on Linux for consistent timing
- **Frame Synchronization**: Uses PsychoPy's frame-accurate flip timing
- **Memory Efficiency**: Minimal object creation, reuse of visual stimuli
- **CPU Optimization**: Short wait cycles (0.001s) for responsive input detection