import time

import mss
import numpy as np
from config import REGION, TARGET, POLL_INTERVAL, TOL, MIN_PIXELS, COOLDOWN


def target_pixels(sct):
    image = np.array(sct.grab(REGION))[:, :, 2::-1]
    return np.argwhere(np.abs(image.astype(int) - TARGET).max(axis=2) <= TOL)


def click_position(pixels):
    center = pixels.mean(axis=0)
    row, column = pixels[np.argmin(((pixels - center) ** 2).sum(axis=1))]
    return REGION["left"] + int(column), REGION["top"] + int(row)


def click_target(pixels):
    previous_position = pyautogui.position()
    pyautogui.doubleClick(*click_position(pixels))
    pyautogui.moveTo(previous_position)
    pyautogui.click()


def main():#
    was_present = False
    last_click = 0.0

    with mss.mss() as sct:
        while True:
            pixels = target_pixels(sct)
            present = len(pixels) >= MIN_PIXELS
            now = time.monotonic()

            if present and not was_present and now - last_click >= COOLDOWN:
                click_target(pixels)
                last_click = now

            was_present = present
            time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
