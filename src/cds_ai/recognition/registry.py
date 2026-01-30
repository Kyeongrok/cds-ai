"""템플릿/모델 레지스트리."""

from __future__ import annotations

import logging
from pathlib import Path

import numpy as np

from cds_ai.recognition.template import TemplateMatcher, load_template

logger = logging.getLogger(__name__)


class TemplateRegistry:
    """템플릿 이미지들을 로드하고 카테고리별로 관리한다."""

    def __init__(self, template_dir: str | Path, use_grayscale: bool = True) -> None:
        self._root = Path(template_dir)
        self._matcher = TemplateMatcher(use_grayscale=use_grayscale)
        # category -> list of (name, image)
        self._templates: dict[str, list[tuple[str, np.ndarray]]] = {}
        self._load_all()

    def _load_all(self) -> None:
        if not self._root.exists():
            logger.warning("템플릿 디렉토리 없음: %s", self._root)
            return

        count = 0
        for img_path in self._root.rglob("*.png"):
            category = str(img_path.parent.relative_to(self._root)).replace("\\", "/")
            name = img_path.stem
            img = load_template(img_path)
            self._templates.setdefault(category, []).append((name, img))
            count += 1

        logger.info("템플릿 %d개 로드 (%d 카테고리)", count, len(self._templates))

    def match_best(self, screen: np.ndarray, category: str) -> float | None:
        """카테고리 내 모든 템플릿 중 최고 스코어를 반환."""
        templates = self._templates.get(category, [])
        if not templates:
            return None

        best = 0.0
        for _, tmpl in templates:
            score = self._matcher.match_score(screen, tmpl)
            if score > best:
                best = score
        return best

    def find(
        self,
        screen: np.ndarray,
        category: str,
        threshold: float = 0.8,
    ) -> tuple[str, float, tuple[int, int]] | None:
        """카테고리에서 매칭되는 템플릿을 찾아 (이름, 스코어, 중심좌표)를 반환."""
        templates = self._templates.get(category, [])
        best_name = None
        best_score = 0.0
        best_center = (0, 0)

        for name, tmpl in templates:
            result = self._matcher.match(screen, tmpl, threshold)
            if result and result.score > best_score:
                best_name = name
                best_score = result.score
                best_center = result.center

        if best_name:
            return best_name, best_score, best_center
        return None

    def find_all(
        self,
        screen: np.ndarray,
        category: str,
        threshold: float = 0.8,
    ) -> list[tuple[str, float, tuple[int, int]]]:
        """카테고리에서 모든 매칭을 반환."""
        results = []
        templates = self._templates.get(category, [])

        for name, tmpl in templates:
            match = self._matcher.match(screen, tmpl, threshold)
            if match:
                results.append((name, match.score, match.center))
        return results

    @property
    def categories(self) -> list[str]:
        return list(self._templates.keys())
