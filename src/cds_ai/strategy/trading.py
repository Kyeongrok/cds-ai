"""교역 전략."""

from __future__ import annotations

import logging

import numpy as np

from cds_ai.action.input import GameInput
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.states import GameState
from cds_ai.strategy.base import Strategy

logger = logging.getLogger(__name__)


class TradingStrategy(Strategy):
    """교역품 매매 전략."""

    def __init__(self, registry: TemplateRegistry, config: dict) -> None:
        self._registry = registry
        self._min_gold = config.get("min_gold", 1000)
        self._profit_threshold = config.get("profit_threshold", 1.5)
        self._pending_action: str | None = None
        self._action_target: tuple[int, int] | None = None

    @property
    def name(self) -> str:
        return "trading"

    def can_handle(self, state: GameState) -> bool:
        return state in (
            GameState.PORT_TRADE,
            GameState.PORT_TRADE_BUY,
            GameState.PORT_TRADE_SELL,
        )

    def decide(self, state: GameState, screen: np.ndarray, context: dict) -> str | None:
        if state == GameState.PORT_TRADE:
            # 매입/매각 선택
            buy = self._registry.find(screen, "menus/trade_buy")
            if buy:
                self._pending_action = "enter_buy"
                self._action_target = buy[2]
                return "교역소: 매입 진입"

        elif state == GameState.PORT_TRADE_BUY:
            # Phase 2에서 구체적 매매 로직 구현
            self._pending_action = "buy_item"
            return "교역소: 매입 처리"

        elif state == GameState.PORT_TRADE_SELL:
            self._pending_action = "sell_item"
            return "교역소: 매각 처리"

        return None

    def execute(self, game_input: GameInput) -> None:
        if self._action_target:
            game_input.click(*self._action_target)
        self._pending_action = None
        self._action_target = None
