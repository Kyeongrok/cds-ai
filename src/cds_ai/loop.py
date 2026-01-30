"""메인 게임 루프 (캡처→감지→결정→실행)."""

from __future__ import annotations

import logging
import time

from cds_ai.action.input import GameInput
from cds_ai.action.safety import SafetyMonitor
from cds_ai.capture.grabber import capture
from cds_ai.capture.window import WindowRect, find_window, bring_to_front
from cds_ai.config import AppConfig
from cds_ai.data.cities import CityData
from cds_ai.debug.recorder import FrameRecorder
from cds_ai.recognition.registry import TemplateRegistry
from cds_ai.state.detector import StateDetector
from cds_ai.state.machine import StateMachine
from cds_ai.state.states import GameState
from cds_ai.strategy.base import Strategy
from cds_ai.strategy.combat import CombatStrategy
from cds_ai.strategy.navigation import NavigationStrategy
from cds_ai.strategy.port import PortStrategy
from cds_ai.strategy.trading import TradingStrategy

logger = logging.getLogger(__name__)


class GameLoop:
    def __init__(self, config: AppConfig, dry_run: bool = False) -> None:
        self._config = config
        self._dry_run = dry_run
        self._state_machine = StateMachine()
        self._safety = SafetyMonitor(config.state.stuck_threshold_sec)
        self._recorder = FrameRecorder(
            config.debug.record_dir,
            enabled=config.debug.record_frames,
        )

        # 인식
        self._registry = TemplateRegistry(
            config.recognition.template_dir,
            use_grayscale=config.recognition.use_grayscale,
        )
        self._detector = StateDetector(self._registry, config.recognition)

        # 데이터
        self._city_data = CityData()

        # 전략 (우선순위 순서)
        strategy_cfg = config.strategy
        self._strategies: list[Strategy] = [
            CombatStrategy(self._registry, strategy_cfg.get("combat", {})),
            PortStrategy(self._registry, strategy_cfg.get("port", {})),
            TradingStrategy(self._registry, strategy_cfg.get("trading", {})),
            NavigationStrategy(self._registry, self._city_data, strategy_cfg.get("navigation", {})),
        ]

        self._window: WindowRect | None = None
        self._input: GameInput | None = None

    def run(self) -> None:
        logger.info("=== 대항해시대3 자동 플레이 시작 (dry_run=%s) ===", self._dry_run)

        self._window = find_window(
            self._config.window.title,
            self._config.window.fallback_titles,
        )
        if not self._window:
            logger.error("게임 윈도우를 찾을 수 없습니다.")
            return

        bring_to_front(self._window.hwnd)
        self._input = GameInput(self._window, self._config.action, dry_run=self._dry_run)
        self._safety.start()
        self._recorder.start_session()

        interval = 1.0 / self._config.capture.fps

        try:
            while True:
                if not self._safety.check():
                    break

                self._tick()
                time.sleep(interval)

        except KeyboardInterrupt:
            logger.info("사용자 중단")
        finally:
            self._recorder.stop_session()
            self._safety.stop()
            logger.info("=== 자동 플레이 종료 ===")

    def _tick(self) -> None:
        screen = capture(self._window)

        state = self._detector.detect(screen)
        changed = self._state_machine.transition(state)

        if changed:
            self._safety.notify_state_change()

        if self._safety.is_stuck():
            logger.warning(
                "멈춤 감지: %s 상태 %.0f초 지속",
                state.name,
                self._state_machine.time_in_current_state,
            )

        for strategy in self._strategies:
            if strategy.can_handle(state):
                action = strategy.decide(state, screen, {})
                if action:
                    strategy.execute(self._input)
                    self._recorder.record(screen, state, action)
                    logger.debug("[%s] %s", strategy.name, action)
                break
        else:
            self._recorder.record(screen, state, None)
