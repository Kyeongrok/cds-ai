"""항해/이동 전략."""

from __future__ import annotations

import logging

import numpy as np

from cds_ai.action.input import GameInput
from cds_ai.data.cities import CityData
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.states import GameState
from cds_ai.strategy.base import Strategy

logger = logging.getLogger(__name__)


class NavigationStrategy(Strategy):
    """항해 및 이동 전략."""

    def __init__(self, registry: TemplateRegistry, city_data: CityData, config: dict) -> None:
        self._registry = registry
        self._city_data = city_data
        self._config = config
        self._destination: str | None = None
        self._pending_action: str | None = None
        self._action_target: tuple[int, int] | None = None

    @property
    def name(self) -> str:
        return "navigation"

    def can_handle(self, state: GameState) -> bool:
        return state in (GameState.SEA_NAVIGATION, GameState.SEA_WORLD_MAP)

    def set_destination(self, city_name: str) -> None:
        self._destination = city_name
        logger.info("목적지 설정: %s", city_name)

    def decide(self, state: GameState, screen: np.ndarray, context: dict) -> str | None:
        if state == GameState.SEA_WORLD_MAP and self._destination:
            city = self._city_data.get_city(self._destination)
            if city:
                self._pending_action = "click_destination"
                self._action_target = (city["pixelX"], city["pixelY"])
                return f"세계지도: {self._destination}으로 이동"

        elif state == GameState.SEA_NAVIGATION:
            # 항해 중 - 대기
            self._pending_action = None
            return None

        return None

    def execute(self, game_input: GameInput) -> None:
        if self._action_target:
            game_input.click(*self._action_target)
        self._pending_action = None
        self._action_target = None
