"""게임 상태 테스트."""

from cds_ai.state.states import GameState
from cds_ai.state.machine import StateMachine


def test_state_properties():
    assert GameState.PORT_MAIN_MENU.is_port
    assert not GameState.PORT_MAIN_MENU.is_sea
    assert GameState.SEA_NAVIGATION.is_sea
    assert GameState.COMBAT_COMMAND.is_combat


def test_state_machine_transition():
    sm = StateMachine()
    assert sm.current == GameState.UNKNOWN

    changed = sm.transition(GameState.PORT_MAIN_MENU)
    assert changed
    assert sm.current == GameState.PORT_MAIN_MENU
    assert sm.previous == GameState.UNKNOWN

    # 같은 상태로 전이하면 False
    changed = sm.transition(GameState.PORT_MAIN_MENU)
    assert not changed


def test_state_machine_history():
    sm = StateMachine()
    sm.transition(GameState.PORT_MAIN_MENU)
    sm.transition(GameState.SEA_NAVIGATION)
    sm.transition(GameState.COMBAT_START)

    assert len(sm.history) == 3
    assert sm.history[-1][1] == GameState.COMBAT_START
