"""OpenCV 템플릿 매칭 엔진."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np

logger = logging.getLogger(__name__)


@dataclass
class MatchResult:
    score: float
    location: tuple[int, int]  # (x, y) top-left
    size: tuple[int, int]      # (w, h)

    @property
    def center(self) -> tuple[int, int]:
        return (self.location[0] + self.size[0] // 2,
                self.location[1] + self.size[1] // 2)


class TemplateMatcher:
    def __init__(self, use_grayscale: bool = True) -> None:
        self._use_grayscale = use_grayscale

    def match(
        self,
        screen: np.ndarray,
        template: np.ndarray,
        threshold: float = 0.8,
    ) -> MatchResult | None:
        """단일 템플릿 매칭. 임계값 이상이면 최고 매치 반환."""
        s = self._prepare(screen)
        t = self._prepare(template)

        result = cv2.matchTemplate(s, t, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            h, w = t.shape[:2]
            return MatchResult(score=max_val, location=max_loc, size=(w, h))
        return None

    def match_all(
        self,
        screen: np.ndarray,
        template: np.ndarray,
        threshold: float = 0.8,
    ) -> list[MatchResult]:
        """모든 매치 위치를 반환."""
        s = self._prepare(screen)
        t = self._prepare(template)

        result = cv2.matchTemplate(s, t, cv2.TM_CCOEFF_NORMED)
        locations = np.where(result >= threshold)
        h, w = t.shape[:2]

        matches = []
        for pt in zip(*locations[::-1]):
            matches.append(MatchResult(
                score=float(result[pt[1], pt[0]]),
                location=(int(pt[0]), int(pt[1])),
                size=(w, h),
            ))
        return _non_max_suppression(matches)

    def match_score(self, screen: np.ndarray, template: np.ndarray) -> float:
        """최고 매칭 스코어만 반환."""
        s = self._prepare(screen)
        t = self._prepare(template)
        result = cv2.matchTemplate(s, t, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, _ = cv2.minMaxLoc(result)
        return float(max_val)

    def _prepare(self, img: np.ndarray) -> np.ndarray:
        if self._use_grayscale and len(img.shape) == 3:
            return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return img


def load_template(path: Path) -> np.ndarray:
    img = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise FileNotFoundError(f"템플릿 이미지를 찾을 수 없음: {path}")
    return img


def _non_max_suppression(matches: list[MatchResult], overlap_thresh: float = 0.5) -> list[MatchResult]:
    """겹치는 매치 결과를 제거."""
    if not matches:
        return []

    matches.sort(key=lambda m: m.score, reverse=True)
    keep = []

    for m in matches:
        if all(_iou(m, k) < overlap_thresh for k in keep):
            keep.append(m)
    return keep


def _iou(a: MatchResult, b: MatchResult) -> float:
    ax1, ay1 = a.location
    ax2, ay2 = ax1 + a.size[0], ay1 + a.size[1]
    bx1, by1 = b.location
    bx2, by2 = bx1 + b.size[0], by1 + b.size[1]

    ix1, iy1 = max(ax1, bx1), max(ay1, by1)
    ix2, iy2 = min(ax2, bx2), min(ay2, by2)

    inter = max(0, ix2 - ix1) * max(0, iy2 - iy1)
    union = a.size[0] * a.size[1] + b.size[0] * b.size[1] - inter
    return inter / union if union > 0 else 0.0
