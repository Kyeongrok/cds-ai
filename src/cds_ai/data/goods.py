"""교역품 데이터."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TradeGood:
    name: str
    category: str        # 식료품, 공예품, 무기, 향료, 귀금속 등
    base_price: int


# 대항해시대3 주요 교역품 (Phase 2에서 확장)
TRADE_GOODS: list[TradeGood] = [
    # 식료품
    TradeGood("소맥", "식료품", 20),
    TradeGood("생선", "식료품", 30),
    TradeGood("포도주", "식료품", 80),
    # 향료
    TradeGood("후추", "향료", 200),
    TradeGood("정향", "향료", 300),
    TradeGood("육두구", "향료", 400),
    # 귀금속
    TradeGood("금", "귀금속", 800),
    TradeGood("은", "귀금속", 500),
]
