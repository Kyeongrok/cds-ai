"""win32gui로 게임 윈도우 탐지."""

from __future__ import annotations

import logging
from dataclasses import dataclass

import win32gui
import win32con

logger = logging.getLogger(__name__)


@dataclass
class WindowRect:
    left: int
    top: int
    width: int
    height: int
    hwnd: int

    @property
    def right(self) -> int:
        return self.left + self.width

    @property
    def bottom(self) -> int:
        return self.top + self.height

    @property
    def center(self) -> tuple[int, int]:
        return self.left + self.width // 2, self.top + self.height // 2


def find_window(title: str, fallback_titles: list[str] | None = None) -> WindowRect | None:
    """게임 윈도우를 찾아 위치/크기를 반환한다."""
    titles_to_try = [title] + (fallback_titles or [])

    for t in titles_to_try:
        hwnd = _find_by_partial_title(t)
        if hwnd:
            rect = win32gui.GetWindowRect(hwnd)
            left, top, right, bottom = rect
            result = WindowRect(
                left=left, top=top,
                width=right - left, height=bottom - top,
                hwnd=hwnd,
            )
            logger.info("게임 윈도우 발견: '%s' at (%d,%d) %dx%d",
                        t, result.left, result.top, result.width, result.height)
            return result

    logger.warning("게임 윈도우를 찾을 수 없음: %s", titles_to_try)
    return None


def bring_to_front(hwnd: int) -> None:
    """게임 윈도우를 최상단으로 올린다."""
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)


def _find_by_partial_title(partial: str) -> int | None:
    result = []

    def callback(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            text = win32gui.GetWindowText(hwnd)
            if partial in text:
                result.append(hwnd)

    win32gui.EnumWindows(callback, None)
    return result[0] if result else None
