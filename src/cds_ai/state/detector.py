"""스크린샷 → 게임 상태 판별."""

from __future__ import annotations

import logging

import numpy as np

from cds_ai.config import RecognitionConfig
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.states import GameState

logger = logging.getLogger(__name__)

# 상태별 매칭할 템플릿 카테고리 매핑
_STATE_TEMPLATES: dict[GameState, str] = {
    GameState.PORT_MAIN_MENU: "states/port_main_menu",
    GameState.PORT_TRADE: "states/port_trade",
    GameState.PORT_TRADE_BUY: "states/port_trade_buy",
    GameState.PORT_TRADE_SELL: "states/port_trade_sell",
    GameState.PORT_INN: "states/port_inn",
    GameState.PORT_GUILD: "states/port_guild",
    GameState.PORT_SHIPYARD: "states/port_shipyard",
    GameState.PORT_LIBRARY: "states/port_library",
    GameState.PORT_SUPPLY: "states/port_supply",
    GameState.SEA_NAVIGATION: "states/sea_navigation",
    GameState.SEA_WORLD_MAP: "states/sea_world_map",
    GameState.COMBAT_START: "states/combat_start",
    GameState.COMBAT_COMMAND: "states/combat_command",
    GameState.COMBAT_RESULT: "states/combat_result",
    GameState.DIALOG: "states/dialog",
}


class StateDetector:
    def __init__(self, registry: TemplateRegistry, config: RecognitionConfig) -> None:
        self._registry = registry
        self._threshold = config.template_threshold

    def detect(self, screen: np.ndarray) -> GameState:
        """스크린샷에서 현재 게임 상태를 판별한다."""
        best_state = GameState.UNKNOWN
        best_score = 0.0

        for state, template_key in _STATE_TEMPLATES.items():
            score = self._registry.match_best(screen, template_key)
            if score is not None and score > self._threshold and score > best_score:
                best_score = score
                best_state = state

        if best_state != GameState.UNKNOWN:
            logger.debug("상태 감지: %s (score=%.3f)", best_state.name, best_score)
        else:
            logger.debug("상태 불명 (최고 score < %.2f)", self._threshold)

        return best_state
