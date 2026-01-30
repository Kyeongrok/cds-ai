"""(Phase 2) 숫자/텍스트 읽기 - 템플릿 기반."""

from __future__ import annotations

import numpy as np

from cds_ai.recognition.template import TemplateMatcher, MatchResult


class NumberReader:
    """숫자 템플릿 매칭으로 화면의 숫자를 읽는다."""

    def __init__(self, digit_templates: dict[int, np.ndarray]) -> None:
        self._digits = digit_templates  # 0-9 -> template image
        self._matcher = TemplateMatcher(use_grayscale=True)

    def read_number(
        self,
        region: np.ndarray,
        threshold: float = 0.8,
    ) -> int | None:
        """이미지 영역에서 숫자를 읽어 정수로 반환."""
        all_matches: list[tuple[int, MatchResult]] = []

        for digit, tmpl in self._digits.items():
            matches = self._matcher.match_all(region, tmpl, threshold)
            for m in matches:
                all_matches.append((digit, m))

        if not all_matches:
            return None

        # x좌표 기준으로 정렬하여 왼→오 순서
        all_matches.sort(key=lambda x: x[1].location[0])

        number_str = "".join(str(d) for d, _ in all_matches)
        try:
            return int(number_str)
        except ValueError:
            return None
