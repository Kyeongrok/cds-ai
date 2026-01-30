"""설정 로딩 테스트."""

from pathlib import Path

from cds_ai.config import load_config


def test_load_default_config():
    config = load_config()
    assert config.window.title == "大航海時代"
    assert config.capture.fps == 2
    assert config.recognition.template_threshold == 0.8
    assert config.action.failsafe is True


def test_load_config_from_path():
    path = Path(__file__).parents[1] / "config" / "default.yaml"
    config = load_config(path)
    assert config.debug.log_level == "INFO"
