"""(Phase 3) CNN 화면 분류기 - 스텁."""

from __future__ import annotations

import numpy as np

from cds_ai.state.states import GameState


class ScreenClassifier:
    """CNN 기반 화면 상태 분류기. Phase 3에서 구현."""

    def __init__(self, model_path: str | None = None) -> None:
        self._model = None
        if model_path:
            self._load_model(model_path)

    def predict(self, screen: np.ndarray) -> tuple[GameState, float]:
        """화면 이미지를 분류하여 (상태, 확신도) 반환."""
        # Phase 3에서 구현
        return GameState.UNKNOWN, 0.0

    def _load_model(self, path: str) -> None:
        # Phase 3에서 torch 모델 로드
        pass
