"""교역 루트."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TradeRoute:
    name: str
    cities: list[str]         # 순환 경로 도시 이름
    buy_goods: dict[str, list[str]]   # 도시 -> 매입할 교역품
    sell_goods: dict[str, list[str]]  # 도시 -> 매각할 교역품


# Phase 3에서 실제 교역 루트 정의
ROUTES: list[TradeRoute] = []
