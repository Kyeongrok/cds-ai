"""안전장치 (일시정지, 멈춤 감지)."""

from __future__ import annotations

import logging
import time

logger = logging.getLogger(__name__)


class SafetyMonitor:
    """봇 실행 중 안전장치를 관리한다."""

    PAUSE_KEY = "f12"

    def __init__(self, stuck_threshold: float = 30.0) -> None:
        self._stuck_threshold = stuck_threshold
        self._paused = False
        self._last_state_change = time.time()
        self._running = True

    def start(self) -> None:
        """F12 키로 일시정지/재개 토글."""
        try:
            import keyboard
            keyboard.on_press_key(self.PAUSE_KEY, lambda _: self.toggle_pause())
            logger.info("안전장치 활성화 (F12: 일시정지)")
        except ImportError:
            logger.warning("keyboard 모듈 없음 - 일시정지 핫키 비활성화")

    def toggle_pause(self) -> None:
        self._paused = not self._paused
        status = "일시정지" if self._paused else "재개"
        logger.info("봇 %s", status)

    def notify_state_change(self) -> None:
        self._last_state_change = time.time()

    def check(self) -> bool:
        """계속 실행해도 되면 True. 일시정지 중이면 대기."""
        if not self._running:
            return False

        while self._paused:
            time.sleep(0.1)

        return True

    def is_stuck(self) -> bool:
        return (time.time() - self._last_state_change) > self._stuck_threshold

    def stop(self) -> None:
        self._running = False
