"""항구 메뉴 자동화."""

from __future__ import annotations

import logging

import numpy as np

from cds_ai.action.input import GameInput
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.states import GameState
from cds_ai.strategy.base import Strategy

logger = logging.getLogger(__name__)

# 항구 메뉴 버튼 템플릿 카테고리
_MENU_BUTTONS = {
    "trade": "menus/port_trade",
    "inn": "menus/port_inn",
    "guild": "menus/port_guild",
    "shipyard": "menus/port_shipyard",
    "library": "menus/port_library",
    "supply": "menus/port_supply",
    "palace": "menus/port_palace",
}


class PortStrategy(Strategy):
    """항구 메뉴 탐색 및 자동화."""

    def __init__(self, registry: TemplateRegistry, config: dict) -> None:
        self._registry = registry
        self._config = config
        self._pending_action: str | None = None
        self._action_target: tuple[int, int] | None = None
        self._task_queue: list[str] = []  # 항구에서 수행할 작업 목록

    @property
    def name(self) -> str:
        return "port"

    def can_handle(self, state: GameState) -> bool:
        return state.is_port and state != GameState.PORT_TRADE

    def set_tasks(self, tasks: list[str]) -> None:
        """항구에서 수행할 작업 목록 설정."""
        self._task_queue = list(tasks)
        logger.info("항구 작업 설정: %s", tasks)

    def decide(self, state: GameState, screen: np.ndarray, context: dict) -> str | None:
        if state == GameState.PORT_MAIN_MENU:
            if not self._task_queue:
                return None

            task = self._task_queue[0]
            tmpl_key = _MENU_BUTTONS.get(task)
            if tmpl_key:
                result = self._registry.find(screen, tmpl_key)
                if result:
                    name, score, center = result
                    self._pending_action = f"enter_{task}"
                    self._action_target = center
                    self._task_queue.pop(0)
                    return f"항구: {task} 진입"

        elif state == GameState.DIALOG:
            # 대화 상자 - 클릭해서 넘기기
            self._pending_action = "dismiss_dialog"
            self._action_target = (320, 240)
            return "대화 넘기기"

        return None

    def execute(self, game_input: GameInput) -> None:
        if self._action_target:
            game_input.click(*self._action_target)
        self._pending_action = None
        self._action_target = None
