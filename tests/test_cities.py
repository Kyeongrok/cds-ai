"""도시 데이터 테스트."""

import pytest

from cds_ai.data.cities import CityData


@pytest.fixture
def city_data():
    return CityData()


def test_load_cities(city_data):
    assert len(city_data.all_cities) > 0


def test_get_city_by_name(city_data):
    lisbon = city_data.get_city("리스본")
    assert lisbon is not None
    assert lisbon["id"] == 0
    assert lisbon["hasLibrary"] is True


def test_get_city_by_id(city_data):
    city = city_data.get_city_by_id(0)
    assert city is not None
    assert city["name"] == "리스본"


def test_find_cities_with_library(city_data):
    cities = city_data.cities_with_library()
    assert len(cities) > 0
    assert all(c["hasLibrary"] for c in cities)


def test_cities_by_sphere(city_data):
    iberian = city_data.cities_by_sphere("이베리아")
    assert len(iberian) > 0
    assert all(c["culturalSphere"] == "이베리아" for c in iberian)
