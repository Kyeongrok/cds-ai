"""PyAutoGUI 래퍼 (게임 윈도우 상대좌표)."""

from __future__ import annotations

import logging
import time

import pyautogui

from cds_ai.capture.window import WindowRect
from cds_ai.config import ActionConfig

logger = logging.getLogger(__name__)


class GameInput:
    """게임 윈도우 상대좌표로 입력을 전달한다."""

    def __init__(self, window: WindowRect, config: ActionConfig, dry_run: bool = False) -> None:
        self._window = window
        self._config = config
        self._dry_run = dry_run

        pyautogui.FAILSAFE = config.failsafe
        pyautogui.PAUSE = config.safety_pause

    def click(self, x: int, y: int, button: str = "left") -> None:
        """윈도우 상대좌표 (x, y)를 클릭."""
        abs_x = self._window.left + x
        abs_y = self._window.top + y
        logger.debug("클릭: (%d, %d) -> 절대 (%d, %d)", x, y, abs_x, abs_y)

        if self._dry_run:
            return

        pyautogui.click(abs_x, abs_y, button=button)
        time.sleep(self._config.click_delay)

    def double_click(self, x: int, y: int) -> None:
        abs_x = self._window.left + x
        abs_y = self._window.top + y
        logger.debug("더블클릭: (%d, %d)", x, y)

        if self._dry_run:
            return

        pyautogui.doubleClick(abs_x, abs_y)
        time.sleep(self._config.click_delay)

    def right_click(self, x: int, y: int) -> None:
        self.click(x, y, button="right")

    def key(self, key: str) -> None:
        """키 입력."""
        logger.debug("키 입력: %s", key)
        if self._dry_run:
            return
        pyautogui.press(key)

    def hotkey(self, *keys: str) -> None:
        """핫키 조합."""
        logger.debug("핫키: %s", "+".join(keys))
        if self._dry_run:
            return
        pyautogui.hotkey(*keys)

    def move_to(self, x: int, y: int) -> None:
        """마우스 이동 (클릭 없이)."""
        abs_x = self._window.left + x
        abs_y = self._window.top + y
        if self._dry_run:
            return
        pyautogui.moveTo(abs_x, abs_y)

    def update_window(self, window: WindowRect) -> None:
        """윈도우 위치 업데이트 (이동/리사이즈 시)."""
        self._window = window
