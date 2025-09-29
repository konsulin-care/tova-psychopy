# TOVA Test Implementation - Product Definition

## Why This Project Exists

This project implements the **Test of Variables of Attention (TOVA)**, a standardized psychological assessment tool used to measure attention, impulsivity, and processing speed. The TOVA test is widely used in clinical and research settings to evaluate attention-related disorders and treatment effectiveness.

## Problems It Solves

1. **Standardized Assessment**: Provides a reliable, computer-based implementation of the TOVA test that ensures consistent stimulus presentation and precise timing measurements.

2. **Research Accessibility**: Makes the TOVA test available to researchers and clinicians who need a cost-effective alternative to commercial testing software.

3. **Precise Timing**: Uses PsychoPy's high-precision timing capabilities to ensure accurate stimulus presentation (100ms) and response time measurement.

4. **Quantitative Metrics**: Calculates standardized attention metrics including reaction time, omission/commission errors, and the ALERT Index.

## How It Should Work

### User Experience

1. **Simple Interface**: Participants see clear, minimal visual instructions in Indonesian language
2. **Clear Task Instructions**: Visual cues explain when to respond (upper target) vs. withhold response (lower non-target)
3. **Automated Timing**: Stimuli appear automatically every 2 seconds for 100ms duration
4. **Immediate Feedback**: Displays comprehensive results including ALERT Index and detailed performance metrics
5. **Easy Exit**: ESC key available at any time to exit the test

### Test Flow

```
Instructions → Wait for SPACE → Ready Screen → Test Trials → Results Display
```

### Test Parameters

- **Stimulus Duration**: 100ms (industry standard)
- **Inter-Stimulus Interval**: 2 seconds
- **Target/Non-target Ratio**: 1:1 (equal distribution)
- **Trial Count**: Currently 10 each (configurable to 324 for full test)
- **Response Window**: 2 seconds per trial

## User Experience Goals

1. **Minimal Cognitive Load**: Simple visual design reduces distraction from the attention task
2. **Clear Instructions**: Indonesian language interface ensures accessibility
3. **Reliable Results**: Precise timing and standardized scoring provide trustworthy metrics
4. **Research Ready**: Output suitable for statistical analysis and research documentation
5. **Clinical Utility**: Results format appropriate for clinical interpretation and patient feedback

## Target Users

1. **Researchers**: Conducting attention studies in psychology, neuroscience, or clinical research
2. **Clinicians**: Assessing attention disorders in clinical practice
3. **Students**: Learning about attention testing methodologies
4. **Developers**: Building attention assessment tools or games

## Success Metrics

- **Timing Accuracy**: Stimulus presentation within 1ms of target duration
- **Response Time Precision**: Reaction time measurement accuracy within 5ms
- **User Completion Rate**: >95% of participants complete the full test
- **Cross-Platform Reliability**: Consistent results across different hardware configurations