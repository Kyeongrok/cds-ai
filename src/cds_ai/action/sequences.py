"""사전 정의된 동작 시퀀스."""

from __future__ import annotations

import time
from dataclasses import dataclass

from cds_ai.action.input import GameInput


@dataclass
class Step:
    action: str           # "click", "key", "wait"
    args: tuple = ()
    kwargs: dict = None

    def __post_init__(self):
        if self.kwargs is None:
            self.kwargs = {}


class ActionSequence:
    """순차적으로 실행할 액션 목록."""

    def __init__(self, name: str, steps: list[Step] | None = None) -> None:
        self.name = name
        self._steps = steps or []

    def click(self, x: int, y: int) -> ActionSequence:
        self._steps.append(Step("click", (x, y)))
        return self

    def key(self, key: str) -> ActionSequence:
        self._steps.append(Step("key", (key,)))
        return self

    def wait(self, seconds: float) -> ActionSequence:
        self._steps.append(Step("wait", (seconds,)))
        return self

    def execute(self, game_input: GameInput) -> None:
        for step in self._steps:
            if step.action == "click":
                game_input.click(*step.args)
            elif step.action == "key":
                game_input.key(*step.args)
            elif step.action == "wait":
                time.sleep(step.args[0])

    def __repr__(self) -> str:
        return f"ActionSequence({self.name!r}, {len(self._steps)} steps)"
