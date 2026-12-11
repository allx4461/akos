import unittest
from unittest.mock import patch

import numpy as np

import colour_selector


class ClickPositionTests(unittest.TestCase):
    def test_returns_a_matching_pixel_in_screen_coordinates(self):
        pixels = np.array([[10, 20], [10, 21], [11, 20], [11, 21]])

        x, y = colour_selector.click_position(pixels)

        self.assertIn((y - colour_selector.REGION["top"], x - colour_selector.REGION["left"]),
                      {tuple(pixel) for pixel in pixels})

    @patch("colour_selector.pyautogui.position", return_value=(500, 600))
    @patch("colour_selector.pyautogui.moveTo")
    @patch("colour_selector.pyautogui.click")
    @patch("colour_selector.pyautogui.doubleClick")
    def test_double_click_restores_the_cursor_and_clicks(self, double_click, click, move_to, position):
        pixels = np.array([[10, 20], [10, 21], [11, 20], [11, 21]])

        colour_selector.click_target(pixels)

        position.assert_called_once_with()
        double_click.assert_called_once_with(*colour_selector.click_position(pixels))
        move_to.assert_called_once_with((500, 600))
        click.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
