# Control Systems Final Project

# Folders
## microcontroller/
for the arduino code
- embedded side of things (real time control of stepper motors)

## pc/
for the vision system code (and maybe the control algrithm)
- laptop side of things (running the vision system)

# Contributing
Please no rebasing

# Using serial.py
1. in the root folder, make a venv:

`python -m venv .venv`

2. activate it:

`source .venv/bin/activate`

Or, if you're on windows:

`.venv\Scripts\activate.bat`

`.venv\Scripts\Activate.ps1`

...depending on if you're using powershell or CMD.

4. install dependencies:

`pip install -r requirements.txt`

Now the serial.py should function as intended
