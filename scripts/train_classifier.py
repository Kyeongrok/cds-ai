"""(Phase 3) CNN 화면 분류기 학습 스크립트 - 스텁."""

from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="CNN 화면 분류기 학습")
    parser.add_argument("--data-dir", default="data/training", help="학습 데이터 디렉토리")
    parser.add_argument("--epochs", type=int, default=50, help="학습 에폭 수")
    parser.add_argument("--output", default="models/classifier.pt", help="모델 저장 경로")
    args = parser.parse_args()

    print("Phase 3에서 구현 예정")
    print(f"  데이터: {args.data_dir}")
    print(f"  에폭: {args.epochs}")
    print(f"  출력: {args.output}")


if __name__ == "__main__":
    main()
