"""상태 전이 관리."""

from __future__ import annotations

import logging
import time

from cds_ai.state.states import GameState

logger = logging.getLogger(__name__)


class StateMachine:
    def __init__(self) -> None:
        self.current = GameState.UNKNOWN
        self.previous = GameState.UNKNOWN
        self._last_change_time = time.time()
        self._state_history: list[tuple[float, GameState]] = []

    def transition(self, new_state: GameState) -> bool:
        """상태 전이. 변경되었으면 True 반환."""
        if new_state == self.current:
            return False

        self.previous = self.current
        self.current = new_state
        self._last_change_time = time.time()
        self._state_history.append((self._last_change_time, new_state))

        # 히스토리 크기 제한
        if len(self._state_history) > 1000:
            self._state_history = self._state_history[-500:]

        logger.info("상태 전이: %s -> %s", self.previous.name, self.current.name)
        return True

    @property
    def time_in_current_state(self) -> float:
        return time.time() - self._last_change_time

    @property
    def history(self) -> list[tuple[float, GameState]]:
        return list(self._state_history)
