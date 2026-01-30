"""게임 상태 정의."""

from enum import Enum, auto


class GameState(Enum):
    UNKNOWN = auto()

    # 항구
    PORT_MAIN_MENU = auto()       # 항구 메인 메뉴
    PORT_TRADE = auto()           # 교역소
    PORT_TRADE_BUY = auto()       # 교역소 - 매입
    PORT_TRADE_SELL = auto()      # 교역소 - 매각
    PORT_INN = auto()             # 여관
    PORT_GUILD = auto()           # 길드
    PORT_SHIPYARD = auto()        # 조선소
    PORT_LIBRARY = auto()         # 도서관
    PORT_PALACE = auto()          # 왕궁
    PORT_SUPPLY = auto()          # 보급 (식량/물/선원)

    # 바다
    SEA_NAVIGATION = auto()       # 바다 항해 중
    SEA_WORLD_MAP = auto()        # 세계지도

    # 전투
    COMBAT_START = auto()         # 전투 시작
    COMBAT_COMMAND = auto()       # 전투 명령 선택
    COMBAT_ANIMATION = auto()     # 전투 애니메이션
    COMBAT_RESULT = auto()        # 전투 결과

    # 공통
    DIALOG = auto()               # 대화 상자
    LOADING = auto()              # 로딩

    @property
    def is_port(self) -> bool:
        return self.name.startswith("PORT_")

    @property
    def is_sea(self) -> bool:
        return self.name.startswith("SEA_")

    @property
    def is_combat(self) -> bool:
        return self.name.startswith("COMBAT_")
