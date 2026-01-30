"""게임에서 템플릿 이미지 캡처 도구.

사용법:
    python scripts/capture_templates.py --category states --name port_main_menu

게임 윈도우에서 영역을 선택하여 템플릿 이미지로 저장한다.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

# 프로젝트 루트를 path에 추가
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cds_ai.capture.window import find_window, bring_to_front
from cds_ai.capture.grabber import capture
from cds_ai.config import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="게임 화면에서 템플릿 이미지 캡처")
    parser.add_argument("--category", "-t", required=True,
                        help="템플릿 카테고리 (states, menus, numbers)")
    parser.add_argument("--name", "-n", required=True,
                        help="템플릿 이름 (확장자 제외)")
    parser.add_argument("--config", "-c", default=None,
                        help="설정 파일 경로")
    args = parser.parse_args()

    config = load_config(args.config)

    window = find_window(config.window.title, config.window.fallback_titles)
    if not window:
        print("게임 윈도우를 찾을 수 없습니다.")
        sys.exit(1)

    bring_to_front(window.hwnd)
    print(f"게임 윈도우 발견: {window.width}x{window.height}")

    screen = capture(window)

    # 전체 화면 표시
    display = screen.copy()
    window_name = "템플릿 캡처 - 영역을 드래그로 선택 (Enter: 저장, ESC: 취소)"

    roi = cv2.selectROI(window_name, display, fromCenter=False, showCrosshair=True)
    cv2.destroyAllWindows()

    if roi[2] == 0 or roi[3] == 0:
        print("선택 취소됨.")
        return

    x, y, w, h = roi
    template = screen[y:y + h, x:x + w]

    # 저장
    output_dir = Path(config.recognition.template_dir) / args.category
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{args.name}.png"

    cv2.imwrite(str(output_path), template)
    print(f"템플릿 저장: {output_path} ({w}x{h})")

    # 미리보기
    cv2.imshow("저장된 템플릿", template)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
