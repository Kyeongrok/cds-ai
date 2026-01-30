"""CLI 진입점."""

from __future__ import annotations

import argparse
import sys

from cds_ai.config import load_config
from cds_ai.debug.logger import setup_logging


def main() -> None:
    parser = argparse.ArgumentParser(description="대항해시대3 자동 플레이 AI")
    parser.add_argument(
        "--config", "-c",
        default=None,
        help="설정 파일 경로 (기본: config/default.yaml)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="드라이런 모드 (캡처+감지만, 입력 전송 안 함)",
    )
    parser.add_argument(
        "--log-level",
        default=None,
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="로그 레벨",
    )
    args = parser.parse_args()

    config = load_config(args.config)

    log_level = args.log_level or config.debug.log_level
    setup_logging(level=log_level)

    from cds_ai.loop import GameLoop
    loop = GameLoop(config, dry_run=args.dry_run)
    loop.run()


if __name__ == "__main__":
    main()
