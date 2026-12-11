import numpy as np
REGION = {"left": 1040, "top": 45, "width": 410, "height": 860}#
TARGET = np.array([0xD5, 0x44, 0x45])# 
TOL = 20
MIN_PIXELS = 10
COOLDOWN = 3.0
POLL_INTERVAL = 0.3

import pyautogui
pyautogui.FAILSAFE = True
