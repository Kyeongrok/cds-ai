"""cds-helper의 cities.json 활용."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

# cds-helper 프로젝트의 cities.json 경로
_DEFAULT_CITIES_PATH = Path(r"C:\Users\ocean\GIT\cds-helper\CdsHelper\cities.json")


class CityData:
    def __init__(self, path: Path | str | None = None) -> None:
        if path is None:
            path = _DEFAULT_CITIES_PATH
        self._path = Path(path)
        self._cities: list[dict[str, Any]] = []
        self._by_name: dict[str, dict[str, Any]] = {}
        self._by_id: dict[int, dict[str, Any]] = {}
        self._load()

    def _load(self) -> None:
        if not self._path.exists():
            # assets/game_data에서도 찾아본다
            alt = Path(__file__).parents[3] / "assets" / "game_data" / "cities.json"
            if alt.exists():
                self._path = alt
            else:
                logger.warning("cities.json 없음: %s", self._path)
                return

        with open(self._path, encoding="utf-8-sig") as f:
            self._cities = json.load(f)

        for city in self._cities:
            self._by_name[city["name"]] = city
            self._by_id[city["id"]] = city

        logger.info("도시 데이터 로드: %d개", len(self._cities))

    def get_city(self, name: str) -> dict[str, Any] | None:
        return self._by_name.get(name)

    def get_city_by_id(self, city_id: int) -> dict[str, Any] | None:
        return self._by_id.get(city_id)

    def find_cities(self, **kwargs) -> list[dict[str, Any]]:
        """조건에 맞는 도시 목록 반환. 예: find_cities(hasShipyard=True)"""
        results = []
        for city in self._cities:
            if all(city.get(k) == v for k, v in kwargs.items()):
                results.append(city)
        return results

    def cities_with_library(self) -> list[dict[str, Any]]:
        return self.find_cities(hasLibrary=True)

    def cities_with_guild(self) -> list[dict[str, Any]]:
        return self.find_cities(hasGuild=True)

    def cities_by_sphere(self, sphere: str) -> list[dict[str, Any]]:
        return self.find_cities(culturalSphere=sphere)

    @property
    def all_cities(self) -> list[dict[str, Any]]:
        return list(self._cities)
