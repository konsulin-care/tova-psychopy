# TOVA Test Implementation with PsychoPy

This project provides an implementation of the **TOVA (Test of Variables of Attention)** using **PsychoPy** and **Python 3.10**. It allows researchers and developers to run the TOVA test in a controlled experimental environment.

## Installation

You can run this project using either the standalone PsychoPy distribution or by installing PsychoPy manually:

1. **Standalone PsychoPy:** Download and install from the official site: [PsychoPy Downloads](https://www.psychopy.org/download.html).  
2. **Manual Installation:** Follow the instructions on the PsychoPy documentation to install all dependencies.  

### Requirements

- **Python version:** 3.10  
- **Python packages:** Ensure `numpy` is installed with a version below 2 (e.g., `numpy<2`).  
- **Graphics and image support:** Make sure **GLU** and **TIFF5** are available on your system.  

### Linux-Specific Setup

For real-time tracking in Linux, your Python interpreter must have the `CAP_SYS_NICE` capability:

```bash
sudo setcap cap_sys_nice=eip /path/to/python3.10
```

This grants the necessary permissions for high-priority scheduling during the test.

## Usage

1. Ensure all dependencies are installed as described above.  
2. Launch the TOVA test script using Python 3.10.  
3. Follow the on-screen instructions to run the test.  

## Notes

- This implementation is designed for research and educational purposes.  
- Compatibility has been tested with Python 3.10; other versions may not be supported.  
- Real-time performance in Linux requires the `CAP_SYS_NICE` adjustment.  

## References

- [PsychoPy Documentation](https://www.psychopy.org/)  
- TOVA test description: original psychological assessment methodology.  

This project provides a reliable framework for running the TOVA test using open-source tools and Python-based experimentation.
