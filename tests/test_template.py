"""템플릿 매칭 테스트."""

import numpy as np

from cds_ai.recognition.template import TemplateMatcher


def test_match_identical():
    """동일한 이미지는 스코어 1.0."""
    matcher = TemplateMatcher(use_grayscale=False)
    img = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    template = img[20:40, 30:50].copy()

    result = matcher.match(img, template, threshold=0.99)
    assert result is not None
    assert result.score >= 0.99
    assert result.location == (30, 20)


def test_match_no_match():
    """전혀 다른 이미지는 매칭 안 됨."""
    matcher = TemplateMatcher(use_grayscale=False)
    rng = np.random.RandomState(42)
    img = rng.randint(0, 128, (100, 100, 3), dtype=np.uint8)
    template = rng.randint(128, 256, (20, 20, 3), dtype=np.uint8)

    result = matcher.match(img, template, threshold=0.9)
    assert result is None


def test_match_score():
    matcher = TemplateMatcher(use_grayscale=False)
    img = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    template = img[10:30, 10:30].copy()

    score = matcher.match_score(img, template)
    assert score >= 0.99
