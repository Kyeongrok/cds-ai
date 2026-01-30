"""전투 전략."""

from __future__ import annotations

import logging

import numpy as np

from cds_ai.action.input import GameInput
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.states import GameState
from cds_ai.strategy.base import Strategy

logger = logging.getLogger(__name__)


class CombatStrategy(Strategy):
    """전투 상황 처리. 최우선 전략."""

    def __init__(self, registry: TemplateRegistry, config: dict) -> None:
        self._registry = registry
        self._flee_threshold = config.get("flee_hp_threshold", 0.3)
        self._pending_action: str | None = None
        self._action_target: tuple[int, int] | None = None

    @property
    def name(self) -> str:
        return "combat"

    def can_handle(self, state: GameState) -> bool:
        return state.is_combat

    def decide(self, state: GameState, screen: np.ndarray, context: dict) -> str | None:
        if state == GameState.COMBAT_COMMAND:
            # 공격 버튼 찾기
            result = self._registry.find(screen, "menus/combat_attack")
            if result:
                name, score, center = result
                self._pending_action = "attack"
                self._action_target = center
                return "전투: 공격"

            # 도주 버튼 찾기
            result = self._registry.find(screen, "menus/combat_flee")
            if result:
                name, score, center = result
                self._pending_action = "flee"
                self._action_target = center
                return "전투: 도주"

        elif state == GameState.COMBAT_RESULT:
            # 결과 화면 - 클릭해서 넘기기
            self._pending_action = "dismiss"
            self._action_target = (320, 240)  # 화면 중앙 클릭
            return "전투 결과 확인"

        return None

    def execute(self, game_input: GameInput) -> None:
        if self._action_target:
            game_input.click(*self._action_target)
            logger.info("전투 액션: %s at %s", self._pending_action, self._action_target)
        self._pending_action = None
        self._action_target = None
