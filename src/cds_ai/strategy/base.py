"""Strategy 추상 인터페이스."""

from __future__ import annotations

from abc import ABC, abstractmethod

import numpy as np

from cds_ai.action.input import GameInput
from cds_ai.state.states import GameState


class Strategy(ABC):
    """게임 전략의 기본 인터페이스."""

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def can_handle(self, state: GameState) -> bool:
        """이 전략이 현재 상태를 처리할 수 있는지."""
        ...

    @abstractmethod
    def decide(self, state: GameState, screen: np.ndarray, context: dict) -> str | None:
        """상태와 화면을 보고 실행할 액션을 결정한다.

        Returns:
            실행한 액션 설명 문자열, 또는 None (아무것도 안 함).
        """
        ...

    @abstractmethod
    def execute(self, game_input: GameInput) -> None:
        """결정된 액션을 실행한다."""
        ...
