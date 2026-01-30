"""YAML 설정 로딩."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


def load_yaml(path: Path) -> dict[str, Any]:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


@dataclass
class WindowConfig:
    title: str = "大航海時代"
    fallback_titles: list[str] = field(default_factory=lambda: ["cds_95", "대항해시대"])


@dataclass
class CaptureConfig:
    fps: int = 2
    resize_width: int | None = None
    resize_height: int | None = None


@dataclass
class RecognitionConfig:
    template_threshold: float = 0.8
    template_dir: str = "assets/templates"
    use_grayscale: bool = True


@dataclass
class StateConfig:
    unknown_timeout_sec: float = 10.0
    stuck_threshold_sec: float = 30.0


@dataclass
class ActionConfig:
    click_delay: float = 0.1
    type_delay: float = 0.05
    safety_pause: float = 0.5
    failsafe: bool = True


@dataclass
class DebugConfig:
    enabled: bool = True
    record_frames: bool = True
    record_dir: str = "data/recordings"
    log_level: str = "INFO"


@dataclass
class AppConfig:
    window: WindowConfig = field(default_factory=WindowConfig)
    capture: CaptureConfig = field(default_factory=CaptureConfig)
    recognition: RecognitionConfig = field(default_factory=RecognitionConfig)
    state: StateConfig = field(default_factory=StateConfig)
    action: ActionConfig = field(default_factory=ActionConfig)
    debug: DebugConfig = field(default_factory=DebugConfig)
    strategy: dict = field(default_factory=dict)


def _build_dataclass(cls, data: dict | None):
    if data is None:
        return cls()
    known = {f.name for f in cls.__dataclass_fields__.values()}
    return cls(**{k: v for k, v in data.items() if k in known})


def load_config(path: Path | str | None = None) -> AppConfig:
    if path is None:
        path = Path(__file__).parents[2] / "config" / "default.yaml"
    else:
        path = Path(path)

    raw = load_yaml(path)
    return AppConfig(
        window=_build_dataclass(WindowConfig, raw.get("window")),
        capture=_build_dataclass(CaptureConfig, raw.get("capture")),
        recognition=_build_dataclass(RecognitionConfig, raw.get("recognition")),
        state=_build_dataclass(StateConfig, raw.get("state")),
        action=_build_dataclass(ActionConfig, raw.get("action")),
        debug=_build_dataclass(DebugConfig, raw.get("debug")),
        strategy=raw.get("strategy", {}),
    )
