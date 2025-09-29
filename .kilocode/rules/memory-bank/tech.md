# TOVA Test Implementation - Technical Documentation

## Technologies Used

### Core Framework
- **PsychoPy**: Open-source Python library for creating psychology experiments
  - Visual stimulus presentation with precise timing
  - Hardware-accelerated graphics rendering
  - Cross-platform window management

### Programming Language
- **Python 3.10**: Primary development language
  - Modern Python features and performance optimizations
  - Extensive scientific computing ecosystem

### Key Libraries
- **NumPy**: Numerical computing library for statistical calculations
  - Reaction time analysis and metrics computation
  - Array operations for performance metrics

## Development Setup

### Environment Management
- **Conda Environment**: `psychopy` environment defined in `env.yml`
  - Isolated Python environment for reproducible builds
  - Dependency version pinning for consistency

### Required Dependencies
- **psychopy**: Core framework for stimulus presentation
- **numpy<2**: Numerical computing (constrained to avoid compatibility issues)
- **python=3.10**: Specific Python version requirement

## Technical Constraints

### Timing Requirements
- **Stimulus Duration**: Must maintain exactly 100ms presentation time
- **Response Window**: 2-second response collection period per trial
- **Inter-Stimulus Interval**: Precise 2-second gaps between trials
- **Frame Synchronization**: Must sync with display refresh rate

### Performance Constraints
- **Real-time Priority**: Requires `CAP_SYS_NICE` capability on Linux
- **Sub-millisecond Precision**: Hardware keyboard for accurate response times
- **Memory Efficiency**: Minimal object creation during trial loops

### Platform Constraints
- **Graphics Support**: Requires GLU and TIFF libraries
- **Display Capabilities**: Must support fullscreen mode
- **Input Hardware**: Requires reliable keyboard input

## Dependencies

### Runtime Dependencies
```yaml
name: psychopy
channels:
  - conda-forge
  - bioconda
  - defaults
dependencies:
  - pip
  - python=3.10
  - numpy<2
```

### System Dependencies (Linux)
- **GLU Library**: OpenGL utilities for graphics rendering
- **TIFF5 Library**: Image format support
- **CAP_SYS_NICE Capability**: Real-time scheduling permissions

## Tool Usage Patterns

### Development Workflow
1. **Environment Setup**: Create conda environment from `env.yml`
2. **Code Execution**: Run `python attova.py` for testing
3. **Debug Mode**: Set `FULLSCR = False` for windowed development
4. **Parameter Tuning**: Modify constants at top of `attova.py`

### Testing Patterns
- **Short Trials**: Use `N_TARGET = 10` for quick testing
- **Full Trials**: Set `N_TARGET = 324` for complete assessment
- **Timing Verification**: Monitor console output for timing accuracy

### Deployment Patterns
- **Standalone PsychoPy**: Use official PsychoPy distribution
- **Conda Installation**: Install PsychoPy via conda-forge channel
- **System Configuration**: Set real-time permissions on Linux

## Performance Characteristics

### Timing Accuracy
- **Stimulus Presentation**: <1ms deviation from target duration
- **Response Time Measurement**: <5ms precision
- **Inter-trial Consistency**: Stable SOA across system loads

### Resource Usage
- **CPU**: Minimal usage with efficient wait cycles
- **Memory**: Low footprint with object reuse
- **Graphics**: Hardware acceleration for smooth rendering

## Compatibility

### Supported Platforms
- **Linux**: Primary development and deployment platform
- **Windows**: Compatible with proper PsychoPy installation
- **macOS**: Supported through PsychoPy framework

### Version Compatibility
- **Python 3.10**: Tested and verified
- **NumPy < 2.0**: Constrained for compatibility
- **PsychoPy**: Latest stable version recommended