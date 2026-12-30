#!/usr/bin/env python3
"""Play the browser version of the game on the 'Play' page of a built website.

Usage: test_play_page.py <URL of the play page>

The ball must move and both paddles must move when holding their keys.
"""
import sys
import time

import cv2
import numpy
from playwright.sync_api import sync_playwright

TIMEOUT_SECS = 60
WIDTH = 600
HEIGHT = 600
# The color of each paddle: blue, green, red
COLORS = {"red": (0, 0, 255), "blue": (255, 0, 0)}

def find_paddles(shot):
    """Get the x coordinate of the middle of each paddle."""
    rows = {"red": 10, "blue": HEIGHT - 10}
    paddles = {}
    for name, color in COLORS.items():
        row = shot[rows[name]].astype(int)
        columns = numpy.flatnonzero((numpy.abs(row - color) < 30).all(axis=1))
        if len(columns) == 0:
            return None
        paddles[name] = int(columns.mean())
    return paddles


def find_ball(shot):
    """Get the y coordinate of the ball."""
    rows = numpy.flatnonzero((shot > 240).all(axis=2).any(axis=1))
    return int(rows.mean()) if len(rows) else None


def main():
    url = sys.argv[1]
    errors = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        # High enough to not have the header of the website over the game
        page = browser.new_page(viewport={"width": 1600, "height": 2000})
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        frame = page.locator("iframe")

        def screenshot():
            data = numpy.frombuffer(frame.screenshot(), numpy.uint8)
            image = cv2.imdecode(data, cv2.IMREAD_COLOR)
            return cv2.resize(image, (WIDTH, HEIGHT),
                              interpolation=cv2.INTER_NEAREST)

        def wait_for(what, read, is_good):
            print(f"Waiting for {what}")
            deadline = time.time() + TIMEOUT_SECS
            value = read(screenshot())
            while time.time() < deadline:
                if value is not None and is_good(value):
                    print(f"  {value}")
                    return value
                time.sleep(0.05)
                value = read(screenshot())
            raise AssertionError(f"No {what}, but {value}")

        wait_for("both paddles", find_paddles, lambda paddles: True)
        wait_for("the ball going up", find_ball, lambda y: y < 200)
        wait_for("the ball going down", find_ball, lambda y: y > 400)
        frame.click()
        for key, name, is_good in (
                ("a", "red", lambda x: x < 270),
                ("s", "red", lambda x: x > 330),
                ("ArrowRight", "blue", lambda x: x > 330),
                ("h", "blue", lambda x: x < 270)):
            page.keyboard.down(key)
            wait_for(f"the {name} paddle after holding '{key}'", find_paddles,
                     lambda paddles: is_good(paddles[name]))
            page.keyboard.up(key)
        assert not errors, errors
        browser.close()
    print("OK: the game can be played")


if __name__ == "__main__":
    main()
