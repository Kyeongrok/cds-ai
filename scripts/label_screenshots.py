"""학습 데이터 라벨링 도구.

녹화된 스크린샷을 순서대로 보여주고 게임 상태를 라벨링한다.

사용법:
    python scripts/label_screenshots.py data/recordings/20250101_120000
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cds_ai.state.states import GameState

# 키 매핑: 키보드 -> GameState
_KEY_MAP = {
    ord("1"): GameState.PORT_MAIN_MENU,
    ord("2"): GameState.PORT_TRADE,
    ord("3"): GameState.SEA_NAVIGATION,
    ord("4"): GameState.SEA_WORLD_MAP,
    ord("5"): GameState.COMBAT_COMMAND,
    ord("6"): GameState.COMBAT_RESULT,
    ord("7"): GameState.DIALOG,
    ord("0"): GameState.UNKNOWN,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="스크린샷 라벨링 도구")
    parser.add_argument("session_dir", help="녹화 세션 디렉토리")
    args = parser.parse_args()

    session_dir = Path(args.session_dir)
    if not session_dir.exists():
        print(f"디렉토리 없음: {session_dir}")
        sys.exit(1)

    images = sorted(session_dir.glob("frame_*.png"))
    if not images:
        print("프레임 이미지 없음.")
        sys.exit(1)

    labels: list[dict] = []
    print("라벨링 키:")
    for key, state in _KEY_MAP.items():
        print(f"  {chr(key)}: {state.name}")
    print("  ESC: 종료")
    print(f"\n총 {len(images)}개 프레임")

    for i, img_path in enumerate(images):
        img = cv2.imread(str(img_path))
        cv2.imshow(f"Frame {i}/{len(images)} - 키를 눌러 라벨링", img)

        key = cv2.waitKey(0) & 0xFF
        if key == 27:  # ESC
            break

        state = _KEY_MAP.get(key, GameState.UNKNOWN)
        labels.append({
            "image": img_path.name,
            "state": state.name,
        })
        print(f"  [{i}] {img_path.name} -> {state.name}")

    cv2.destroyAllWindows()

    # 저장
    output_path = session_dir / "labels.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(labels, f, ensure_ascii=False, indent=2)
    print(f"\n라벨 저장: {output_path} ({len(labels)}개)")


if __name__ == "__main__":
    main()
