# TOVA Test Implementation with PsychoPy

This guide will help you set up and run the TOVA (Test of Variables of Attention) experiment using PsychoPy. This project is designed for clinical psychologists and researchers to conduct attention assessments.

## 1. Install Git

Git is a version control system used to manage project files. You'll need it to download the TOVA project.

1.  **Download Git**: Visit the official Git website: [https://git-scm.com/downloads](https://git-scm.com/downloads)
2.  **Install Git**: Follow the instructions for your operating system.
    *   **Windows**: Download the installer and run it. You can generally accept the default options.
    *   **macOS**: You can install Git using Homebrew (`brew install git`) or by downloading the installer from the website.
    *   **Linux**: Use your distribution's package manager (e.g., `sudo apt-get install git` for Debian/Ubuntu, `sudo dnf install git` for Fedora).

## 2. Install Visual Studio Code (VS Code)

VS Code is a free and powerful code editor that we'll use to manage and run the TOVA project.

1.  **Download VS Code**: Go to the official VS Code website: [https://code.visualstudio.com/download](https://code.visualstudio.com/download)
2.  **Install VS Code**: Follow the installation instructions for your operating system.

## 3. Clone the TOVA Project

"Cloning" means downloading a copy of the project from its online repository to your computer.

1.  **Open VS Code**.
2.  Go to `View` > `Command Palette...` (or press `Ctrl+Shift+P` on Windows/Linux, `Cmd+Shift+P` on macOS).
3.  Type `Git: Clone` and select it.
4.  When prompted for the "Repository URL", paste the URL provided by Konsulin/Attentive. (e.g., `https://github.com/konsuulin-care/tova-psychopy.git`)
5.  Choose a location on your computer where you want to save the project.
6.  VS Code will download the project files. Once complete, it will ask if you want to open the cloned repository. Click `Open`.

## 4. Install Dependencies (PsychoPy and Python)

The TOVA project relies on specific software components to run correctly.

### Python 3.10 and PsychoPy

The easiest way to manage Python and its libraries is by using a tool called `conda` (often included with Anaconda or Miniconda). If you don't have `conda` installed, you can follow the PsychoPy installation instructions at [https://www.psychopy.org/download.html](https://www.psychopy.org/download.html) for the "Manual Installation" section, which often guides you through `conda` setup.

Once `conda` is installed:

1.  **Open the Terminal in VS Code**: In VS Code, go to `Terminal` > `New Terminal`.
2.  **Navigate to the project folder**: Ensure your terminal is in the main TOVA project folder (where you see files like `env.yml` and `RUN.py`). If not, use `cd your/project/path`.
3.  **Create and activate the PsychoPy environment**:
    ```bash
    conda env create -f env.yml
    conda activate psychopy
    ```
    This command sets up a dedicated environment with Python 3.10 and the necessary PsychoPy libraries, including `numpy` (version less than 2).

### Linux-Specific Setup for Real-time Performance

If you are using Linux, you need to grant special permissions for the Python interpreter to ensure precise timing, which is crucial for the TOVA test.

1.  **Find your Python 3.10 path**: In your activated `psychopy` conda environment, run:
    ```bash
    which python
    ```
    This will output a path like `/home/youruser/miniconda3/envs/psychopy/bin/python`.
2.  **Grant real-time capability**: Replace `/path/to/python3.10` with the path you found in the previous step and run this command:
    ```bash
    sudo setcap cap_sys_nice=eip /path/to/python3.10
    ```
    You will need to enter your system password.

## 5. Configure the Experiment (`.env` file)

The `.env` file contains important settings for the TOVA experiment. You'll need to create this file and fill in some values.

1.  **Create `.env`**: In the main project folder, you'll see a file named `.env.example`. Make a copy of this file and rename the copy to `.env`.
    *   You can do this in VS Code: Right-click on `.env.example`, select `Duplicate`, then rename the new file to `.env`.
2.  **Edit `.env`**: Open the newly created `.env` file in VS Code. You will see a list of variables. Here's what they mean:

    *   `READY_DELAY`: Delay (in seconds) before the first trial starts after showing the “ready” screen. Lets participants prepare.
    *   `STIM_DUR`: Duration (in seconds) that each stimulus (small black box) is shown.
    *   `SOA`: Stimulus Onset Asynchrony: time (in seconds) between the start of one stimulus and the start of the next. Controls trial pacing.
    *   `FULLSCR`: Whether the PsychoPy window opens in fullscreen (`True`) or windowed mode (`False`).
    *   `WINDOW_WIDTH` and `WINDOW_HEIGHT`: Default size of the PsychoPy window (only used if `FULLSCR=False`).
    *   `FONT_H`: Text height, relative to PsychoPy’s "height" units (where screen height = 1.0). Larger = bigger text.
    *   `INSTRUCTION_TEXT`: Proprietary experimental instructions shown to participants before trials.
    *   `INNER_OFFSET`: Distance (in PsychoPy "height" units) that the small inner box is offset vertically from center (up = target, down = non-target).
    *   `N_TARGET`: Number of target trials (stimuli at the top).
    *   `N_NONTARGET`: Number of non-target trials (stimuli at the bottom).
    *   `CSV_DIR`: Directory where detailed trial-by-trial logs (CSV) are saved. Each includes: stimulus type, RT, correctness, etc.
    *   `JSON_DIR`: Directory where summary results (JSON) are saved.

    **Proprietary ALERT Index Weights**:
    The following values are specific to Konsulin and Attentive's scoring methodology. Please obtain these values from Konsulin/Attentive directly.

    *   `ALERT_WEIGHT_TARGET`: Weight for accuracy on target trials (pressing when the small box appears at the top).
    *   `ALERT_WEIGHT_NONTARGET`: Weight for accuracy on non-target trials (not pressing when the box appears at the bottom).
    *   `ALERT_WEIGHT_SPEED`: Weight for reaction speed (mean RT).
    *   `ALERT_WEIGHT_CONSISTENCY`: Weight for consistency (SD of RT).

    Fill in all the values in your `.env` file.

## 6. Run the TOVA Experiment

Once everything is set up, you can run the experiment.

1.  **Open the Terminal in VS Code** (if not already open).
2.  **Activate the PsychoPy environment**:
    ```bash
    conda activate psychopy
    ```
    (You only need to do this once per terminal session).
3.  **Run the experiment**:
    ```bash
    python RUN.py
    ```

## License

TOVA by Attentive x Konsulin is distributed under the [AGPL-3.0 License](./LICENSE). Commercial licenses are available for organizations that wish to use this software without AGPL obligations. Contact [contact@attentiveid.com](mailto:contact@attentiveid.com) or [hello@konsulin.care](mailto:hello@konsulin.care) to obtain a commercial license.
