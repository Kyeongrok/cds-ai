"""프레임별 스크린샷+액션 기록."""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path

import cv2
import numpy as np

from cds_ai.state.states import GameState

logger = logging.getLogger(__name__)


class FrameRecorder:
    """디버깅/학습용으로 프레임과 액션을 기록한다."""

    def __init__(self, output_dir: str | Path, enabled: bool = True) -> None:
        self._output_dir = Path(output_dir)
        self._enabled = enabled
        self._session_dir: Path | None = None
        self._frame_count = 0
        self._log_entries: list[dict] = []

    def start_session(self) -> None:
        if not self._enabled:
            return

        timestamp = time.strftime("%Y%m%d_%H%M%S")
        self._session_dir = self._output_dir / timestamp
        self._session_dir.mkdir(parents=True, exist_ok=True)
        self._frame_count = 0
        self._log_entries = []
        logger.info("녹화 세션 시작: %s", self._session_dir)

    def record(
        self,
        screen: np.ndarray,
        state: GameState,
        action: str | None = None,
    ) -> None:
        if not self._enabled or not self._session_dir:
            return

        # 스크린샷 저장
        filename = f"frame_{self._frame_count:06d}.png"
        cv2.imwrite(str(self._session_dir / filename), screen)

        # 로그 기록
        entry = {
            "frame": self._frame_count,
            "timestamp": time.time(),
            "state": state.name,
            "action": action,
            "image": filename,
        }
        self._log_entries.append(entry)
        self._frame_count += 1

    def stop_session(self) -> None:
        if not self._enabled or not self._session_dir:
            return

        # 로그 저장
        log_path = self._session_dir / "log.json"
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(self._log_entries, f, ensure_ascii=False, indent=2)

        logger.info("녹화 세션 종료: %d 프레임 저장", self._frame_count)
